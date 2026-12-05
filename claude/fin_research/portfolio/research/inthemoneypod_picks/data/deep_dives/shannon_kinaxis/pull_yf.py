"""Pull live price + yfinance statement data (SECONDARY; cross-checked vs issuer filings in shannon_kinaxis.md).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python pull_yf.py
"""
import json, os, datetime as dt
import pandas as pd
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
TICKERS = ["KXS.TO", "DSG.TO", "MANH", "AQN.TO", "AQN", "FTS.TO", "EMA.TO", "H.TO", "AWK", "BNS.TO", "TD.TO", "RY.TO", "BMO.TO", "CM.TO", "RCI-B.TO", "QBR-B.TO", "BCE.TO", "T.TO", "MFC.TO", "SLF.TO", "GWO.TO", "BRK-B", "ABX.TO", "GIB-A.TO", "FFH.TO", "AEM.TO", "CVE.TO", "WSP.TO", "STN.TO", "CNQ.TO", "MAL.TO", "EFX.TO", "BDGI.TO", "CGY.TO", "CF.TO", "BDT.TO", "XIC.TO"]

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
    info = tk.info
    h = tk.history(period="6y", auto_adjust=True).dropna(subset=["Close"])
    last = h["Close"].iloc[-1]
    d = {
        "asof": str(h.index[-1].date()), "close": float(last),
        "hi52": float(h["Close"].iloc[-252:].max()), "lo52": float(h["Close"].iloc[-252:].min()),
        "ret_1y": float(last / h["Close"].iloc[-252] - 1), "ret_5y": (float(last / h["Close"].iloc[-1260] - 1) if len(h) > 1260 else float(last / h["Close"].iloc[0] - 1)),
        "info": {k: info.get(k) for k in ["currency", "financialCurrency", "sharesOutstanding", "impliedSharesOutstanding",
                                          "marketCap", "enterpriseValue", "trailingPE", "forwardPE", "trailingEps",
                                          "forwardEps", "priceToBook", "bookValue", "returnOnEquity", "dividendYield",
                                          "numberOfAnalystOpinions", "targetMeanPrice", "recommendationKey",
                                          "heldPercentInsiders", "longName", "enterpriseToEbitda", "totalDebt", "totalCash", "ebitda", "freeCashflow", "operatingCashflow"]},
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
