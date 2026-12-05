"""Pull live price + yfinance statement data (SECONDARY; stein deep dive).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python pull_yf.py
"""
import json, os, datetime as dt
import pandas as pd
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
TICKERS = ["MU","AEM.TO","AEM","PEY.TO","VET.TO","ENB.TO","SOBO.TO","GEI.TO","ALA.TO","TRI.TO","TRI","CCO.TO","CCJ","XOM","WDC","SNDK","000660.KS","005930.KS","ARX.TO","TOU.TO","TRP.TO","PPL.TO","KEY.TO","WKL.AS","RELX","NXE","CNQ.TO","FR.TO","SII.TO","XIC.TO","SPY","XLE","XEG.TO","SOXX"]

ROWS_IS = ["Total Revenue", "EBITDA", "Normalized EBITDA", "EBIT", "Operating Income", "Net Income",
           "Net Income Common Stockholders", "Diluted EPS", "Basic EPS", "Diluted Average Shares",
           "Interest Expense", "Reconciled Depreciation"]
ROWS_CF = ["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Repurchase Of Capital Stock",
           "Cash Dividends Paid"]
ROWS_BS = ["Total Debt", "Cash And Cash Equivalents", "Cash Cash Equivalents And Short Term Investments",
           "Capital Lease Obligations", "Stockholders Equity", "Common Stock Equity", "Tangible Book Value",
           "Ordinary Shares Number", "Share Issued", "Minority Interest", "Total Assets", "Goodwill And Other Intangible Assets"]


def pick(df, rows, n):
    if df is None or df.empty:
        return {}
    out = {}
    for r in rows:
        if r in df.index:
            s = df.loc[r].iloc[:n]
            out[r] = {str(k.date()): (None if pd.isna(v) else float(v)) for k, v in s.items()}
    return out


res = {}
for t in TICKERS:
    tk = yf.Ticker(t)
    try:
        _h = tk.history(period="6y", auto_adjust=True)
        if _h.empty: print("EMPTY", t); continue
    except Exception as e: print("ERR", t, e); continue
    info = tk.info
    h = tk.history(period="6y", auto_adjust=True)
    last = h["Close"].iloc[-1]
    d = {
        "asof": str(h.index[-1].date()), "close": float(last),
        "hi52": float(h["Close"].iloc[-252:].max()), "lo52": float(h["Close"].iloc[-252:].min()),
        "ret_1y": float(last / h["Close"].iloc[-min(252,len(h))] - 1), "ret_5y": (float(last / h["Close"].iloc[-1260] - 1) if len(h) > 1260 else float(last / h["Close"].iloc[0] - 1)),
        "info": {k: info.get(k) for k in ["currency", "financialCurrency", "sharesOutstanding", "impliedSharesOutstanding",
                                          "marketCap", "enterpriseValue", "trailingPE", "forwardPE", "trailingEps",
                                          "forwardEps", "priceToBook", "bookValue", "returnOnEquity", "dividendYield",
                                          "numberOfAnalystOpinions", "targetMeanPrice", "recommendationKey",
                                          "heldPercentInsiders", "longName"]},
        "q_is": pick(tk.quarterly_income_stmt, ROWS_IS, 5),
        "q_cf": pick(tk.quarterly_cashflow, ROWS_CF, 5),
        "q_bs": pick(tk.quarterly_balance_sheet, ROWS_BS, 2),
        "a_is": pick(tk.income_stmt, ROWS_IS, 5),
        "a_cf": pick(tk.cashflow, ROWS_CF, 5),
        "a_bs": pick(tk.balance_sheet, ROWS_BS, 5),
    }
    # year-end closes for history of multiples
    ye = h["Close"].resample("YE").last()
    d["ye_close"] = {str(k.year): float(v) for k, v in ye.items()}
    res[t] = d

stamp = dt.datetime.utcnow().strftime("%Y%m%dT%H%MZ")
with open(os.path.join(OUT, f"yf_raw_{stamp}.json"), "w") as f:
    json.dump(res, f, indent=1)
with open(os.path.join(OUT, "yf_raw_latest.json"), "w") as f:
    json.dump(res, f, indent=1)

for t, d in res.items():
    i = d["info"]
    print(f"{t} {d['asof']} close={d['close']:.2f} {i['currency']}/{i['financialCurrency']} sh={i['sharesOutstanding']} "
          f"mcap={i['marketCap']} tPE={i['trailingPE']} fPE={i['forwardPE']} PB={i['priceToBook']} "
          f"52w {d['lo52']:.2f}-{d['hi52']:.2f} 1y={d['ret_1y']:+.1%} 5y={d['ret_5y']:+.1%} n_an={i['numberOfAnalystOpinions']} tgt={i['targetMeanPrice']}")
