import argparse
import csv
import itertools
import json
import re
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np

INK = "#f4f3ef"
ACCENT = "#fa6b55"
GREEN = "#72beaa"
SLATE = "#a9afbc"
GOLD = "#e9c074"
PAPER = "#141416"
GRID = "#343438"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.labelcolor": INK, "axes.edgecolor": GRID, "axes.spines.top": False,
    "axes.spines.right": False, "axes.facecolor": PAPER, "figure.facecolor": PAPER,
    "grid.color": GRID, "xtick.color": SLATE, "ytick.color": SLATE,
    "axes.titleweight": "bold", "axes.titlecolor": INK, "legend.frameon": False,
    "legend.labelcolor": INK, "savefig.facecolor": PAPER
})

def save(fig, path):
    fig.savefig(path, dpi=165, bbox_inches="tight", pad_inches=.18)
    plt.close(fig)

def time_axis(ax, dates, n=5):
    locator = mdates.AutoDateLocator(minticks=3, maxticks=n)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))
    ax.set_xlim(dates[0], dates[-1])
    ax.grid(axis="y")

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))

def factor(repos, output):
    root = repos / "factor-rotation-model/02_input_data"
    rows = read_csv(root / "style_ind_incl.csv")
    params = read_csv(root / "best_parameters_grid_search.csv")[0]
    dates = [datetime.fromisoformat(r["date"]) for r in rows]
    indicator = np.array([float(r["macro_indicator"]) for r in rows])
    trend = np.array([float(r["macro_trend"]) for r in rows])
    cutoff = datetime(2015, 12, 31)
    subset = np.array([i for i, d in enumerate(dates) if d > cutoff])
    dates_test = [dates[i] for i in subset]
    idx = np.array([[float(r[c]) for c in ("msci_usa_value", "msci_usa_quality", "msci_usa_minvol", "msci_usa")] for r in rows])[subset]
    high = np.array([float(params["hi_"+c]) for c in ("Value","Quality","MinVol")])
    low = np.array([float(params["lo_"+c]) for c in ("Value","Quality","MinVol")])
    signal = trend if params["macro_type"] == "trend" else indicator
    weights = np.where((signal[subset] >= float(params["high_risk_th"]))[:, None], high, low)
    assert float(params["nudge_val"]) == float(params["nudge_mom"]) == 0
    returns = idx[1:] / idx[:-1] - 1
    turnover = .5 * np.abs(np.diff(weights, axis=0)).sum(axis=1)
    # Replicates compute_portfolio's lagged weights and contemporaneous cost.
    results = {
        "Regime allocation": (returns[:, :3] * weights[:-1]).sum(axis=1) - .0005 * turnover,
        "Equal-weight styles": returns[:, :3].mean(axis=1),
        "MSCI USA": returns[:, 3]
    }
    fig, ax = plt.subplots(figsize=(8.8, 3.4), layout="constrained")
    summary = {}
    for (name, r), color in zip(results.items(), [ACCENT,GREEN,SLATE]):
        wealth = np.r_[1, np.cumprod(1+r)]
        ax.plot(dates_test, wealth, color=color, label=name, lw=2 if color==ACCENT else 1.7)
        summary[name] = {
            "total_return": float(wealth[-1]-1),
            "cagr": float(wealth[-1]**(12/len(r))-1),
            "volatility": float(np.std(r,ddof=1)*np.sqrt(12)),
            "max_drawdown": float((wealth/np.maximum.accumulate(wealth)-1).min())
        }
    ax.set_ylabel("Growth of 1")
    time_axis(ax, dates_test)
    ax.legend(loc="upper left", ncol=1)
    save(fig, output/"factor-backtest.png")
    fig, (a,b) = plt.subplots(2, 1, figsize=(8.8,4.7), sharex=True, layout="constrained", height_ratios=[1,1])
    a.plot(dates_test, indicator[subset], color=SLATE, alpha=.58, lw=1, label="PC1 risk indicator")
    a.plot(dates_test, signal[subset], color=ACCENT, lw=1.8, label="Smoothed macro trend")
    a.axhline(float(params["high_risk_th"]), color=INK, ls="--", lw=.9, label="Regime threshold")
    a.legend(loc="upper left", ncol=2, fontsize=9)
    a.set_ylabel("Macro score")
    a.grid(axis="y")
    b.stackplot(dates_test, weights.T, labels=["Value","Quality","Minimum volatility"], colors=[GOLD,GREEN,SLATE], step="post")
    b.set_ylim(0,1)
    b.set_yticks([0,.5,1], ["0%","50%","100%"])
    b.set_ylabel("Allocation")
    b.legend(loc="upper right", ncol=3, fontsize=8)
    time_axis(b,dates_test)
    save(fig,output/"factor-regimes.png")
    return {"start": dates_test[0].date().isoformat(), "end": dates_test[-1].date().isoformat(),
            "observations": len(rows), "months": len(returns), "average_turnover": float(turnover.mean()),
            "regime_params": params, "results": summary}

def crnn(repos, output):
    root = repos / "wutis-rnn-vol/analysis"
    html = (root/"plots/pred_vs_test.html").read_text(encoding="utf-8")
    widget = json.loads(re.search(r'<script type="application/json"[^>]*>(.*?)</script>',html,re.S)[1])["x"]
    assert widget["attrs"]["labels"] == ["minute","pred","test"]
    raw_dates,predicted,observed = widget["data"]
    dates = np.array([datetime.fromisoformat(d.replace("Z","+00:00")).replace(tzinfo=None) for d in raw_dates])
    pred = np.array(predicted,dtype=float); actual = np.array(observed,dtype=float)
    valid = np.isfinite(pred)&np.isfinite(actual)
    assert valid.any()
    # Deterministic first full day of the saved series with >=300 valid observations.
    days = np.array([d.date() for d in dates])
    day = next(d for d in sorted(set(days)) if np.count_nonzero((days==d)&valid)>=300)
    # Do not bridge gaps outside recorded minutes.
    select = np.flatnonzero((days==day)&valid)
    gaps = [i for i in range(1,len(select)) if (dates[select[i]]-dates[select[i-1]]).total_seconds()>120]
    chunks = np.split(select,gaps)
    segment = max(chunks,key=len)
    selected_dates = dates[segment]
    fig,ax=plt.subplots(figsize=(8.8,3.55),layout="constrained")
    ax.plot(selected_dates,actual[segment],color=INK,lw=1.6,label="Observed")
    ax.plot(selected_dates,pred[segment],color=ACCENT,lw=1.4,label="CRNN")
    ax.set_ylabel("Volatility (archived units)")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_title(day.isoformat()+"  ·  UTC",loc="left",fontsize=10,color=SLATE)
    ax.set_xlim(selected_dates[0],selected_dates[-1])
    ax.grid(axis="y")
    ax.legend(loc="upper right")
    save(fig,output/"crnn-forecast.png")
    contiguous = np.r_[False,np.array([(dates[i]-dates[i-1]).total_seconds()==60 for i in range(1,len(dates))])]
    comparison = valid & contiguous & np.r_[False,np.isfinite(actual[:-1])]
    persistence=np.r_[np.nan,actual[:-1]]
    metrics={
        "n_archived":int(valid.sum()), "n_contiguous":int(comparison.sum()),
        "model_mae_contiguous":float(np.mean(np.abs(pred[comparison]-actual[comparison]))),
        "persistence_mae_contiguous":float(np.mean(np.abs(persistence[comparison]-actual[comparison]))),
        "correlation":float(np.corrcoef(pred[valid],actual[valid])[0,1]),
        "forecast_excerpt_date":str(day)
    }
    rows=read_csv(root/"results/trades.csv")
    daily={}
    for row in rows:
        day=datetime.fromisoformat(row["exit_datetime"]).date()
        daily[day]=daily.get(day,0.)+float(row["pnl"])
    days=sorted(daily)
    cum=np.cumsum([daily[d] for d in days])
    fig,ax=plt.subplots(figsize=(8.8,3.4),layout="constrained")
    ax.plot(days,cum,color=ACCENT,lw=2)
    ax.fill_between(days,cum,0,color=ACCENT,alpha=.07)
    ax.axhline(0,color=SLATE,lw=.8)
    ax.set_ylabel("Realized P&L (USD, gross)")
    ax.yaxis.set_major_formatter(lambda x,pos: f"${x/1000:,.0f}k")
    time_axis(ax,days)
    save(fig,output/"crnn-pnl.png")
    metrics.update({"matched_fills":len(rows),"pnl_gross":float(cum[-1]),"trade_log_days":len(days)})
    return metrics

def rebuild_covariances(forecasts, n_assets):
    matrices = np.zeros((len(forecasts), n_assets, n_assets))
    row, col = np.triu_indices(n_assets)
    matrices[:, row, col] = forecasts
    matrices[:, col, row] = forecasts
    eigenvalues, eigenvectors = np.linalg.eigh(matrices)
    regularized = np.maximum(eigenvalues, 1e-6)
    return (eigenvectors * regularized[:, None, :]) @ eigenvectors.swapaxes(1, 2)


def long_only_minimum_variance(covariances):
    """Solve the small convex simplex problem by enumerating active sets."""
    periods, n_assets, _ = covariances.shape
    best_variance = np.full(periods, np.inf)
    best_weights = np.zeros((periods, n_assets))
    for size in range(1, n_assets + 1):
        for support in itertools.combinations(range(n_assets), size):
            submatrix = covariances[:, support, :][:, :, support]
            unnormalized = np.linalg.solve(submatrix, np.ones((periods, size, 1)))[..., 0]
            denominator = unnormalized.sum(axis=1)
            candidates = unnormalized / denominator[:, None]
            variance = 1 / denominator
            feasible = np.all(candidates >= -1e-10, axis=1)
            better = feasible & (variance < best_variance)
            best_variance[better] = variance[better]
            best_weights[better] = 0
            best_weights[np.ix_(np.flatnonzero(better), support)] = candidates[better]
    best_weights = np.maximum(best_weights, 0)
    best_weights /= best_weights.sum(axis=1, keepdims=True)
    attained = np.einsum("ti,tij,tj->t", best_weights, covariances, best_weights)
    assert np.allclose(attained, best_variance, rtol=1e-7, atol=1e-10)
    return best_weights

def quantum(repos,output):
    root=repos/"wutis_quantum_to_quantum"
    data=np.load(root/"Optimizer/prediction data/qnn_cov_pca_hybrid_rxrz_predictions.npz")
    forecasts=data["Y_pred_test"]
    names=sorted(row["ticker"] for row in read_csv(root/"source/assets.csv"))
    n=len(names); k=4
    covariances = rebuild_covariances(forecasts, n)
    covariance = covariances[0]
    # Fixed cardinality, equal weights. Enumerate feasible selections for this new illustration.
    choices=list(itertools.combinations(range(n),k))
    risks=np.array([covariance[np.ix_(c,c)].sum()/k**2 for c in choices])
    ordered=risks.argsort()
    best=[names[i] for i in choices[ordered[0]]]
    fig,ax=plt.subplots(figsize=(8.8,3.5),layout="constrained")
    ax.plot(np.arange(1,len(risks)+1),risks[ordered]/risks[ordered[0]],color=GREEN,lw=2)
    ax.scatter([1],[1],color=ACCENT,zorder=3)
    ax.axhline(1,color=SLATE,ls="--",lw=.8)
    ax.set_xlabel("Feasible four-asset selections, ranked by variance")
    ax.set_ylabel("Variance / minimum variance")
    ax.grid(axis="y")
    save(fig,output/"quantum-choices.png")
    # Reconstruct the original long-only minimum-variance allocation from the saved forecasts.
    weights = long_only_minimum_variance(covariances)
    top_indices = weights.mean(axis=0).argsort()[::-1][:5]
    fig, ax = plt.subplots(figsize=(8.8, 3.8), layout="constrained")
    forecast_index = np.arange(1, len(forecasts) + 1)
    for index, color in zip(top_indices, [ACCENT, GREEN, GOLD, SLATE, "#b8a2e8"]):
        ax.plot(forecast_index, 100 * weights[:, index], color=color, lw=1.5, label=names[index])
    ax.set_xlabel("Weekly forecast index")
    ax.set_ylabel("Allocation weight")
    ax.yaxis.set_major_formatter(lambda value, _: f"{value:.0f}%")
    ax.set_xlim(1, len(forecasts))
    ax.set_ylim(bottom=0)
    ax.grid(axis="y")
    ax.legend(loc="upper center", ncol=5, fontsize=9)
    save(fig, output / "quantum-weights.png")
    return {"forecast_count":len(forecasts),"assets":names,"selection_size":k,"feasible_count":len(choices),
            "best_example":best,"top_continuous_assets":[names[i] for i in top_indices],"min_variance":float(risks.min()),"max_multiple":float(risks.max()/risks.min())}

def thesis(output):
    fig,(a,b)=plt.subplots(1,2,figsize=(8.8,3.55),layout="constrained",width_ratios=[1,1])
    labels=["Gini","All except recall","Gini + MDL"]
    auc=[.8673,.8650,.8790]
    a.barh(labels,auc,left=0,color=[SLATE,SLATE,ACCENT],height=.52)
    a.invert_yaxis();a.set_xlim(0,1);a.set_xlabel("Area under ROC curve")
    for row,value in enumerate(auc): a.text(value+.018,row,f"{value:.4f}",va="center",fontsize=9)
    a.set_title("Split criteria",loc="left",fontsize=11)
    labels=["Basic","Rebuild forest","Add trees"]
    counts=[500,141,147]
    b.barh(labels,counts,color=[SLATE,GREEN,GREEN],height=.52)
    b.invert_yaxis();b.set_xlim(0,560);b.set_xlabel("Number of trees")
    for row,value in enumerate(counts):b.text(value+10,row,str(value),va="center",fontsize=9)
    b.set_title("Ensemble size",loc="left",fontsize=11)
    save(fig,output/"thesis-results.png")
    oversampling=[0,1,2,5,10,15,20]
    precision=[.6108,.5647,.5427,.4676,.4247,.3900,.3712]
    recall=[.0608,.0979,.1172,.1465,.1783,.1914,.2107]
    fig,ax=plt.subplots(figsize=(8.8,3.3),layout="constrained")
    ax.plot(oversampling,precision,"o-",color=GREEN,label="Precision",lw=2)
    ax.plot(oversampling,recall,"o-",color=ACCENT,label="Recall",lw=2)
    ax.set_xlabel("Oversampling factor")
    ax.set_ylabel("Out-of-bag metric")
    ax.set_xticks(oversampling);ax.set_ylim(0,.7);ax.grid(axis="y");ax.legend()
    save(fig,output/"thesis-smote.png")

def main():
    parser=argparse.ArgumentParser(description="Rebuild the portfolio figures from archived project materials.")
    parser.add_argument("--repos",type=Path,required=True,help="Directory containing the sibling research repositories.")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    summary={"factor":factor(args.repos,args.output),"crnn":crnn(args.repos,args.output),"quantum":quantum(args.repos,args.output)}
    thesis(args.output)
    (args.output/"figure-summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":
    main()
