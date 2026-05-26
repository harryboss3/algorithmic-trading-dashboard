import time
import sys
import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import concurrent.futures
import yfinance as yf

sys.path.append('c:/Users/sawat/git repo/local-llm-port-monitor/backend')
import backtest_service
from backtest_service import SYMBOLS, SUPPORTED_RMS, ASSET_REGISTRY

def optimize_single(i, training_returns, rm):
    import riskfolio as rp
    try:
        port = rp.Portfolio(returns=training_returns)
        port.assets_stats(method_mu='hist', method_cov='hist')
        valid_rm = rm if rm in SUPPORTED_RMS else 'SLPM'
        w = port.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
        weights = {}
        for ui_sym, yf_sym in SYMBOLS.items():
            if w is not None and yf_sym in w.index:
                weights[ui_sym] = float(w.loc[yf_sym, 'weights'])
            else:
                weights[ui_sym] = 0.0
        return i, weights
    except Exception as e:
        weights = {ui_sym: 1.0 / len(SYMBOLS) for ui_sym in SYMBOLS.keys()}
        return i, weights

def run_test():
    # Setup test range: 5 years
    end_dt = datetime.today()
    start_dt = end_dt - relativedelta(years=5)
    fetch_start_dt = start_dt - relativedelta(years=2)
    
    print("Downloading data...")
    tickers_str = " ".join(list(SYMBOLS.values()) + ["THB=X"])
    closes = yf.download(tickers_str, start=fetch_start_dt.strftime("%Y-%m-%d"), end=end_dt.strftime("%Y-%m-%d"), progress=False)
    if isinstance(closes.columns, pd.MultiIndex):
        closes = closes['Close']
    closes = closes.bfill().ffill()
    
    # Convert SET stocks
    for symbol_id, meta in ASSET_REGISTRY.items():
        ticker = meta['ticker']
        if ticker.endswith('.BK') and ticker in closes.columns and 'THB=X' in closes.columns:
            closes[ticker] = closes[ticker] / closes['THB=X']
            
    returns_df = closes.pct_change()
    if 'THB=X' in returns_df.columns:
        returns_df = returns_df.drop(columns=['THB=X'])
        
    backtest_closes = closes.loc[start_dt.strftime("%Y-%m-%d"):end_dt.strftime("%Y-%m-%d")]
    total_backtest_days = len(backtest_closes)
    total_months = max(1, (end_dt.year - start_dt.year) * 12 + (end_dt.month - start_dt.month))
    num_periods = total_months
    step = total_backtest_days / num_periods
    
    tasks = []
    for i in range(num_periods):
        start_idx = int(i * step)
        if start_idx >= total_backtest_days: start_idx = total_backtest_days - 1
        bt_row_start = backtest_closes.iloc[start_idx]
        actual_date = bt_row_start.name
        full_idx = closes.index.get_loc(actual_date)
        start_train_idx = max(1, full_idx - 504)
        training_returns = returns_df.iloc[start_train_idx:full_idx].dropna(axis=1)
        tasks.append((i, training_returns))
        
    print(f"Total periods to optimize: {len(tasks)}")
    
    # Test 1: Single Threaded
    t0 = time.time()
    results_single = []
    for i, training_returns in tasks[:15]:  # test first 15 for speed
        results_single.append(optimize_single(i, training_returns, 'SLPM'))
    t1 = time.time()
    single_time = t1 - t0
    print(f"Single-threaded (15 periods) took: {single_time:.2f}s")
    
    # Test 2: ThreadPoolExecutor
    t0 = time.time()
    results_thread = []
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [executor.submit(optimize_single, i, r, 'SLPM') for i, r in tasks[:15]]
        for fut in concurrent.futures.as_completed(futures):
            results_thread.append(fut.result())
    t2 = time.time()
    thread_time = t2 - t0
    print(f"ThreadPoolExecutor (15 periods) took: {thread_time:.2f}s")

    # Test 3: ProcessPoolExecutor
    t0 = time.time()
    results_process = []
    with concurrent.futures.ProcessPoolExecutor() as executor:
        futures = [executor.submit(optimize_single, i, r, 'SLPM') for i, r in tasks[:15]]
        for fut in concurrent.futures.as_completed(futures):
            results_process.append(fut.result())
    t3 = time.time()
    process_time = t3 - t0
    print(f"ProcessPoolExecutor (15 periods) took: {process_time:.2f}s")

if __name__ == "__main__":
    run_test()
