import yfinance as yf
import pandas as pd
import random
import riskfolio as rp
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


ASSET_REGISTRY = {
    #### STORE OF VALUES
    'GLD': {'ticker': 'GLD', 'name': 'Gold Trust ETF (GLD)', 'sector': 'Commodities', 'color': '#F59E0B'},
    'BTC': {'ticker': 'BTC-USD', 'name': 'Bitcoin (BTC)', 'sector': 'Crypto', 'color': '#F7931A'},

    ######  GOOD PERFORMERS
    # 'ETH': {'ticker': 'ETH-USD', 'name': 'Ethereum (ETH)', 'sector': 'Crypto', 'color': '#627EEA'},
    # 'SOL': {'ticker': 'SOL-USD', 'name': 'Solana (SOL)', 'sector': 'Crypto', 'color': '#14F195'},
    # 'BNB': {'ticker': 'BNB-USD', 'name': 'Binance Coin (BNB)', 'sector': 'Crypto', 'color': '#F3BA2F'},
    # 'BND': {'ticker': 'BND', 'name': 'Vanguard Total Bond ETF (BND)', 'sector': 'Bonds', 'color': '#4F46E5'},
    # 'TLT': {'ticker': 'TLT', 'name': 'Treasury Bond ETF (TLT)', 'sector': 'Bonds', 'color': '#06B6D4'},
    # 'IEF': {'ticker': 'IEF', 'name': 'Treasury Bond 7-10 Yr ETF (IEF)', 'sector': 'Bonds', 'color': '#0D9488'},
    # 'LQD': {'ticker': 'LQD', 'name': 'Corporate Bond ETF (LQD)', 'sector': 'Bonds', 'color': '#2563EB'},
    'HYG': {'ticker': 'HYG', 'name': 'High Yield Corporate Bond ETF (HYG)', 'sector': 'Bonds', 'color': '#4338CA'},
    'BNDX': {'ticker': 'BNDX', 'name': 'Total Intl Bond ETF (BNDX)', 'sector': 'Bonds', 'color': '#3B82F6'},
    'SPY': {'ticker': 'SPY', 'name': 'S&P 500 ETF (SPY)', 'sector': 'Index', 'color': '#10B981'},
    'QQQ': {'ticker': 'QQQ', 'name': 'Nasdaq 100 ETF (QQQ)', 'sector': 'Index', 'color': '#059669'},
    'VNQ': {'ticker': 'VNQ', 'name': 'Vanguard Real Estate ETF (VNQ)', 'sector': 'Real Estate', 'color': '#8B5CF6'},
    'AAPL': {'ticker': 'AAPL', 'name': 'Apple Inc. (AAPL)', 'sector': 'Technology', 'color': '#6B7280'},
    'MSFT': {'ticker': 'MSFT', 'name': 'Microsoft Corp. (MSFT)', 'sector': 'Technology', 'color': '#3B82F6'},
    'NVDA': {'ticker': 'NVDA', 'name': 'Nvidia Corp. (NVDA)', 'sector': 'Technology', 'color': '#10B981'},
    'GOOGL': {'ticker': 'GOOGL', 'name': 'Alphabet Inc. (GOOGL)', 'sector': 'Communications', 'color': '#EF4444'},
    'META': {'ticker': 'META', 'name': 'Meta Platforms (META)', 'sector': 'Communications', 'color': '#1D4ED8'},
    'AMZN': {'ticker': 'AMZN', 'name': 'Amazon.com Inc. (AMZN)', 'sector': 'Consumer Discretionary', 'color': '#F97316'},
    'WMT': {'ticker': 'WMT', 'name': 'Walmart Inc. (WMT)', 'sector': 'Consumer Staples', 'color': '#FACC15'},
    'PG': {'ticker': 'PG', 'name': 'Procter & Gamble (PG)', 'sector': 'Consumer Staples', 'color': '#EC4899'},
    'KO': {'ticker': 'KO', 'name': 'Coca-Cola Co. (KO)', 'sector': 'Consumer Staples', 'color': '#DC2626'},
    'JPM': {'ticker': 'JPM', 'name': 'JPMorgan Chase (JPM)', 'sector': 'Financials', 'color': '#9F1239'},
    'BAC': {'ticker': 'BAC', 'name': 'Bank of America (BAC)', 'sector': 'Financials', 'color': '#1E3A8A'},
    'JNJ': {'ticker': 'JNJ', 'name': 'Johnson & Johnson (JNJ)', 'sector': 'Healthcare', 'color': '#BE185D'},
    'UNH': {'ticker': 'UNH', 'name': 'UnitedHealth Group (UNH)', 'sector': 'Healthcare', 'color': '#9D174D'},
    'LLY': {'ticker': 'LLY', 'name': 'Eli Lilly & Co. (LLY)', 'sector': 'Healthcare', 'color': '#DB2777'},
    'XOM': {'ticker': 'XOM', 'name': 'ExxonMobil Corp. (XOM)', 'sector': 'Energy', 'color': '#701A75'},
    'SHW': {'ticker': 'SHW', 'name': 'Sherwin-Williams (SHW)', 'sector': 'Basic Materials', 'color': '#14B8A6'},
    'CAT': {'ticker': 'CAT', 'name': 'Caterpillar Inc. (CAT)', 'sector': 'Industrials', 'color': '#D97706'},
    'GE': {'ticker': 'GE', 'name': 'General Electric (GE)', 'sector': 'Industrials', 'color': '#0284C7'},
    'NEE': {'ticker': 'NEE', 'name': 'NextEra Energy (NEE)', 'sector': 'Utilities', 'color': '#84CC16'},
    'DUK': {'ticker': 'DUK', 'name': 'Duke Energy (DUK)', 'sector': 'Utilities', 'color': '#047857'},
    'PTT': {'ticker': 'PTT.BK', 'name': 'PTT Public Company (PTT)', 'sector': 'Energy', 'color': '#3B82F6'},
    'PTTEP': {'ticker': 'PTTEP.BK', 'name': 'PTT Exploration & Production (PTTEP)', 'sector': 'Energy', 'color': '#1E40AF'},
    'CPALL': {'ticker': 'CPALL.BK', 'name': 'CP ALL Public Company (CPALL)', 'sector': 'Consumer Staples', 'color': '#16A34A'},
    # 'AOT': {'ticker': 'AOT.BK', 'name': 'Airports of Thailand (AOT)', 'sector': 'Industrials', 'color': '#4F46E5'},
    # 'ADVANC': {'ticker': 'ADVANC.BK', 'name': 'Advanced Info Service (ADVANC)', 'sector': 'Communications', 'color': '#84CC16'},
    # 'BDMS': {'ticker': 'BDMS.BK', 'name': 'Bangkok Dusit Medical (BDMS)', 'sector': 'Healthcare', 'color': '#EC4899'},
    # 'KBANK': {'ticker': 'KBANK.BK', 'name': 'Kasikornbank Public (KBANK)', 'sector': 'Financials', 'color': '#047857'},
    # 'SCB': {'ticker': 'SCB.BK', 'name': 'SCB X Public Company (SCB)', 'sector': 'Financials', 'color': '#6D28D9'},
    # 'GULF': {'ticker': 'GULF.BK', 'name': 'Gulf Energy Development (GULF)', 'sector': 'Utilities', 'color': '#06B6D4'},
    # 'SCC': {'ticker': 'SCC.BK', 'name': 'Siam Cement Group (SCC)', 'sector': 'Basic Materials', 'color': '#DC2626'},

    # BENCHMARKER
    # 'BIL': {'ticker': 'BIL', 'name': 'SPDR Bloomberg 1-3 Month T-Bill ETF', 'sector': 'Treasury Bills', 'color': '#BDC3C7'},
    # ## SIDEWAYS
    # 'SHY': {'ticker': 'SHY', 'name': 'iShares 1-3 Year Treasury Bond ETF', 'sector': 'Short-Term Treasury', 'color': '#AAB7B8'},
    # 'VGSH': {'ticker': 'VGSH', 'name': 'Vanguard Short-Term Treasury ETF', 'sector': 'Short-Term Treasury', 'color': '#95A5A6'},
    #'SGOV': {'ticker': 'SGOV', 'name': 'iShares 0-3 Month Treasury Bond ETF', 'sector': 'Treasury Bills', 'color': '#D5D8DC'},
    # 'SHV': {'ticker': 'SHV', 'name': 'iShares Short Treasury Bond ETF', 'sector': 'Treasury Bills', 'color': '#CACFD2'},

    'JPST': {'ticker': 'JPST', 'name': 'JPMorgan Ultra-Short Income ETF', 'sector': 'Ultra Short Bonds', 'color': '#7F8C8D'},
    'MINT': {'ticker': 'MINT', 'name': 'PIMCO Enhanced Short Maturity ETF', 'sector': 'Ultra Short Bonds', 'color': '#85929E'},
    'NEAR': {'ticker': 'NEAR', 'name': 'iShares Short Maturity Bond ETF', 'sector': 'Ultra Short Bonds', 'color': '#99A3A4'},

    'TIP': {'ticker': 'TIP', 'name': 'iShares TIPS Bond ETF', 'sector': 'Inflation-Protected Bonds', 'color': '#45B39D'},
    'VTIP': {'ticker': 'VTIP', 'name': 'Vanguard Short-Term Inflation-Protected Securities ETF', 'sector': 'Inflation-Protected Bonds', 'color': '#48C9B0'},

    'FXF': {'ticker': 'FXF', 'name': 'Invesco CurrencyShares Swiss Franc Trust', 'sector': 'Currency ETF', 'color': '#5D6D7E'},
    'FXY': {'ticker': 'FXY', 'name': 'Invesco CurrencyShares Japanese Yen Trust', 'sector': 'Currency ETF', 'color': '#6C7A89'},
    'UUP': {'ticker': 'UUP', 'name': 'Invesco DB US Dollar Index Bullish Fund', 'sector': 'Dollar Index', 'color': '#566573'},

    'GLDM': {'ticker': 'GLDM', 'name': 'SPDR Gold MiniShares Trust', 'sector': 'Gold ETF', 'color': '#D4AC0D'},
    'IAU': {'ticker': 'IAU', 'name': 'iShares Gold Trust', 'sector': 'Gold ETF', 'color': '#B7950B'},

    'USO': {'ticker': 'USO', 'name': 'United States Oil Fund', 'sector': 'Oil ETF', 'color': '#CA6F1E'},
    'UNG': {'ticker': 'UNG', 'name': 'United States Natural Gas Fund', 'sector': 'Natural Gas ETF', 'color': '#DC7633'},

    'XLU': {'ticker': 'XLU', 'name': 'Utilities Select Sector SPDR Fund', 'sector': 'Utilities', 'color': '#3498DB'},
    'XLP': {'ticker': 'XLP', 'name': 'Consumer Staples Select Sector SPDR Fund', 'sector': 'Consumer Staples', 'color': '#2E86C1'},
    'VPU': {'ticker': 'VPU', 'name': 'Vanguard Utilities ETF', 'sector': 'Utilities', 'color': '#5DADE2'},

    'ARKA': {'ticker': 'ARKA', 'name': 'ARK 21Shares Active Bitcoin Futures Strategy ETF', 'sector': 'Managed Futures', 'color': '#7D3C98'},
    'DBMF': {'ticker': 'DBMF', 'name': 'iMGP DBi Managed Futures Strategy ETF', 'sector': 'Managed Futures', 'color': '#884EA0'},
    'KMLM': {'ticker': 'KMLM', 'name': 'KFA Mount Lucas Managed Futures Index Strategy ETF', 'sector': 'Managed Futures', 'color': '#9B59B6'},

    'NOK': {'ticker': 'NOK', 'name': 'Nokia', 'sector': 'Telecommunications', 'color': '#2471A3'},
    'BB': {'ticker': 'BB', 'name': 'BlackBerry', 'sector': 'Technology', 'color': '#2C3E50'},
    'INTC': {'ticker': 'INTC', 'name': 'Intel Corporation', 'sector': 'Semiconductors', 'color': '#2980B9'},
    'IBM': {'ticker': 'IBM', 'name': 'IBM', 'sector': 'Enterprise Technology', 'color': '#1F618D'},
    'VZ': {'ticker': 'VZ', 'name': 'Verizon Communications', 'sector': 'Telecom', 'color': '#922B21'},
    'T': {'ticker': 'T', 'name': 'AT&T', 'sector': 'Telecom', 'color': '#5DADE2'},
    'CSCO': {'ticker': 'CSCO', 'name': 'Cisco Systems', 'sector': 'Networking', 'color': '#2874A6'},
    'BMY': {'ticker': 'BMY', 'name': 'Bristol-Myers Squibb', 'sector': 'Pharmaceuticals', 'color': '#7D3C98'},
    'PFE': {'ticker': 'PFE', 'name': 'Pfizer', 'sector': 'Pharmaceuticals', 'color': '#884EA0'},

    'VFC': {'ticker': 'VFC', 'name': 'VF Corporation', 'sector': 'Apparel', 'color': '#566573'},
    'KHC': {'ticker': 'KHC', 'name': 'Kraft Heinz', 'sector': 'Consumer Staples', 'color': '#AF601A'},
    # 'MMM': {'ticker': 'MMM', 'name': '3M Company', 'sector': 'Industrial', 'color': '#7F8C8D'},
    # 'BIDU': {'ticker': 'BIDU', 'name': 'Baidu', 'sector': 'Internet / China Tech', 'color': '#A93226'},
    # 'BABA': {'ticker': 'BABA', 'name': 'Alibaba Group', 'sector': 'E-Commerce', 'color': '#E67E22'},
    # 'JD': {'ticker': 'JD', 'name': 'JD.com', 'sector': 'E-Commerce', 'color': '#C0392B'},
    # 'BILI': {'ticker': 'BILI', 'name': 'Bilibili', 'sector': 'Streaming / China Tech', 'color': '#EC7063'},
    # 'UBI': {'ticker': 'UBI.PA', 'name': 'Ubisoft Entertainment', 'sector': 'Gaming', 'color': '#6C7A89'},
    # 'CDR': {'ticker': 'CDR.WA', 'name': 'CD Projekt', 'sector': 'Gaming', 'color': '#884EA0'},





    # #### BAD PERFORMERS
    # 'UBI': {'ticker': 'UBI.PA', 'name': 'Ubisoft Entertainment', 'sector': 'Gaming', 'color': '#6C7A89', 'worst_period': '2021-2024'},
    # 'WISH': {'ticker': 'WISH', 'name': 'ContextLogic (Wish)', 'sector': 'E-Commerce', 'color': '#5DADE2', 'worst_period': '2021-2023'},
    # 'NKLA': {'ticker': 'NKLA', 'name': 'Nikola Corporation', 'sector': 'EV / Hydrogen', 'color': '#85C1E9', 'worst_period': '2020-2024'},
    # 'BBBY': {'ticker': 'BBBYQ', 'name': 'Bed Bath & Beyond', 'sector': 'Retail', 'color': '#2E86C1', 'worst_period': '2021-2023'},
    # 'PYPL': {'ticker': 'PYPL', 'name': 'PayPal Holdings', 'sector': 'Fintech', 'color': '#1F618D', 'worst_period': '2021-2024'},
    # 'ZM': {'ticker': 'ZM', 'name': 'Zoom Video Communications', 'sector': 'Software', 'color': '#3498DB', 'worst_period': '2021-2024'},
    # 'DOCU': {'ticker': 'DOCU', 'name': 'DocuSign', 'sector': 'Software', 'color': '#5DADE2', 'worst_period': '2021-2023'},
    # 'RKT': {'ticker': 'RKT', 'name': 'Rocket Companies', 'sector': 'Fintech / Mortgage', 'color': '#A93226', 'worst_period': '2021-2024'},
    # 'ARKK': {'ticker': 'ARKK', 'name': 'ARK Innovation ETF', 'sector': 'Growth ETF', 'color': '#7D3C98', 'worst_period': '2021-2024'},
    # 'LCID': {'ticker': 'LCID', 'name': 'Lucid Group', 'sector': 'EV', 'color': '#48C9B0', 'worst_period': '2021-2025'},
    # 'PLTR': {'ticker': 'PLTR', 'name': 'Palantir Technologies', 'sector': 'Software / AI', 'color': '#F4D03F', 'worst_period': '2021-2022'},
    # 'SNAP': {'ticker': 'SNAP', 'name': 'Snap Inc.', 'sector': 'Social Media', 'color': '#F1C40F', 'worst_period': '2021-2024'},
    # 'BABA': {'ticker': 'BABA', 'name': 'Alibaba Group', 'sector': 'E-Commerce', 'color': '#E67E22', 'worst_period': '2020-2024'},
    # 'JD': {'ticker': 'JD', 'name': 'JD.com', 'sector': 'E-Commerce', 'color': '#C0392B', 'worst_period': '2021-2024'},
    # 'PTON': {'ticker': 'PTON', 'name': 'Peloton Interactive', 'sector': 'Fitness Tech', 'color': '#E74C3C', 'worst_period': '2021-2024'},
    # 'HOOD': {'ticker': 'HOOD', 'name': 'Robinhood Markets', 'sector': 'Fintech', 'color': '#27AE60', 'worst_period': '2021-2022'},
    # 'FVRR': {'ticker': 'FVRR', 'name': 'Fiverr International', 'sector': 'Gig Economy', 'color': '#58D68D', 'worst_period': '2021-2024'},
    # 'CDPR': {'ticker': 'CDR.WA', 'name': 'CD Projekt', 'sector': 'Gaming', 'color': '#884EA0', 'worst_period': '2020-2022'},
    # 'VOW3': {'ticker': 'VOW3.DE', 'name': 'Volkswagen AG', 'sector': 'Automotive', 'color': '#5D6D7E', 'worst_period': '2021-2024'},
    # 'ADSGN': {'ticker': 'ADSGN.SW', 'name': 'Adidas AG', 'sector': 'Consumer Goods', 'color': '#17202A', 'worst_period': '2021-2023'},
    # 'SAP': {'ticker': 'SAP', 'name': 'SAP SE', 'sector': 'Enterprise Software', 'color': '#2980B9', 'worst_period': '2000-2003'},
    # 'CS': {'ticker': 'CS', 'name': 'Credit Suisse', 'sector': 'Banking', 'color': '#34495E', 'worst_period': '2007-2023'},
    # 'NOK': {'ticker': 'NOK', 'name': 'Nokia', 'sector': 'Telecommunications', 'color': '#2471A3', 'worst_period': '2008-2013'},
    # 'BB': {'ticker': 'BB', 'name': 'BlackBerry', 'sector': 'Technology', 'color': '#2C3E50', 'worst_period': '2009-2022'},


    # 'WISH': {'ticker': 'WISH', 'name': 'ContextLogic (Wish)', 'sector': 'E-Commerce', 'color': '#5DADE2', 'worst_period': '2019-2026'},
    # 'NKLA': {'ticker': 'NKLA', 'name': 'Nikola Corporation', 'sector': 'EV / Hydrogen', 'color': '#85C1E9', 'worst_period': '2020-2026'},
    # 'SPCE': {'ticker': 'SPCE', 'name': 'Virgin Galactic', 'sector': 'Space / Aerospace', 'color': '#7D3C98', 'worst_period': '2021-2026'},
    # 'PTON': {'ticker': 'PTON', 'name': 'Peloton Interactive', 'sector': 'Fitness Tech', 'color': '#E74C3C', 'worst_period': '2021-2026'},
    'BYND': {'ticker': 'BYND', 'name': 'Beyond Meat', 'sector': 'Food Tech', 'color': '#D35400', 'worst_period': '2019-2026'},
    'OPEN': {'ticker': 'OPEN', 'name': 'Opendoor Technologies', 'sector': 'Real Estate Tech', 'color': '#A04000', 'worst_period': '2021-2026'},
    'CHPT': {'ticker': 'CHPT', 'name': 'ChargePoint Holdings', 'sector': 'EV Infrastructure', 'color': '#117864', 'worst_period': '2021-2026'},
    'PLUG': {'ticker': 'PLUG', 'name': 'Plug Power', 'sector': 'Hydrogen Energy', 'color': '#5DADE2', 'worst_period': '2020-2026'},
    'QS': {'ticker': 'QS', 'name': 'QuantumScape', 'sector': 'Battery Tech', 'color': '#6C3483', 'worst_period': '2021-2026'},
    'CGC': {'ticker': 'CGC', 'name': 'Canopy Growth', 'sector': 'Cannabis', 'color': '#9B59B6', 'worst_period': '2019-2026'},
    'TLRY': {'ticker': 'TLRY', 'name': 'Tilray Brands', 'sector': 'Cannabis', 'color': '#8E44AD', 'worst_period': '2019-2026'},
    'BB': {'ticker': 'BB', 'name': 'BlackBerry', 'sector': 'Technology', 'color': '#2C3E50', 'worst_period': '2019-2026'},
    'NOK': {'ticker': 'NOK', 'name': 'Nokia', 'sector': 'Telecommunications', 'color': '#2471A3', 'worst_period': '2019-2026'},
    'UBI': {'ticker': 'UBI.PA', 'name': 'Ubisoft Entertainment', 'sector': 'Gaming', 'color': '#6C7A89', 'worst_period': '2021-2026'},
    'PARA': {'ticker': 'PARA', 'name': 'Paramount Global', 'sector': 'Media', 'color': '#1F618D', 'worst_period': '2019-2026'},
    'VFC': {'ticker': 'VFC', 'name': 'VF Corporation', 'sector': 'Apparel', 'color': '#566573', 'worst_period': '2019-2026'},
    'FUBO': {'ticker': 'FUBO', 'name': 'fuboTV', 'sector': 'Streaming', 'color': '#AF601A', 'worst_period': '2021-2026'},
    'LCID': {'ticker': 'LCID', 'name': 'Lucid Group', 'sector': 'EV', 'color': '#16A085', 'worst_period': '2021-2026'},
    'RIVN': {'ticker': 'RIVN', 'name': 'Rivian Automotive', 'sector': 'EV', 'color': '#F39C12', 'worst_period': '2021-2026'},
    'PTON': {'ticker': 'PTON', 'name': 'Peloton Interactive', 'sector': 'Connected Fitness', 'color': '#C0392B', 'worst_period': '2021-2026'},


    # # DEAD ASSETS
    'ENRNQ': {'ticker': 'ENRNQ', 'name': 'Enron Corporation', 'sector': 'Energy / Fraud', 'died_year': 2001, 'color': '#A93226'},
    'LEHMQ': {'ticker': 'LEHMQ', 'name': 'Lehman Brothers Holdings', 'sector': 'Investment Banking', 'died_year': 2008, 'color': '#5D6D7E'},
    'WCOM': {'ticker': 'WCOM', 'name': 'WorldCom', 'sector': 'Telecommunications', 'died_year': 2002, 'color': '#2471A3'},
    'MOTORS': {'ticker': 'MOTORS', 'name': 'General Motors (pre-bankruptcy)', 'sector': 'Automotive', 'died_year': 2009, 'color': '#566573'},
    'SHLDQ': {'ticker': 'SHLDQ', 'name': 'Sears Holdings', 'sector': 'Retail', 'died_year': 2018, 'color': '#7F8C8D'},
    'TOYRF': {'ticker': 'TOYRF', 'name': 'Toys "R" Us', 'sector': 'Retail', 'died_year': 2017, 'color': '#AF601A'},
    'BBBYQ': {'ticker': 'BBBYQ', 'name': 'Bed Bath & Beyond', 'sector': 'Retail', 'died_year': 2023, 'color': '#2E86C1'},
    'SIVBQ': {'ticker': 'SIVBQ', 'name': 'Silicon Valley Bank', 'sector': 'Banking', 'died_year': 2023, 'color': '#1F618D'},
    'FRCB': {'ticker': 'FRCB', 'name': 'First Republic Bank', 'sector': 'Banking', 'died_year': 2023, 'color': '#2874A6'},
    'SUNEQ': {'ticker': 'SUNEQ', 'name': 'SunEdison', 'sector': 'Solar Energy', 'died_year': 2016, 'color': '#F39C12'},
    'RSHCQ': {'ticker': 'RSHCQ', 'name': 'RadioShack', 'sector': 'Electronics Retail', 'died_year': 2015, 'color': '#C0392B'},
    'JCPNQ': {'ticker': 'JCPNQ', 'name': 'J.C. Penney', 'sector': 'Retail', 'died_year': 2020, 'color': '#922B21'},
    'HMNY': {'ticker': 'HMNY', 'name': 'Helios and Matheson Analytics', 'sector': 'Technology', 'died_year': 2019, 'color': '#8E44AD'},
    'RIDEQ': {'ticker': 'RIDEQ', 'name': 'Lordstown Motors', 'sector': 'EV', 'died_year': 2023, 'color': '#16A085'},
    'SVU': {'ticker': 'SVU', 'name': 'Supervalu', 'sector': 'Grocery Retail', 'died_year': 2018, 'color': '#52BE80'},
    'DCIX': {'ticker': 'DCIX', 'name': 'Diana Containerships', 'sector': 'Shipping', 'died_year': 2020, 'color': '#5DADE2'},
    'DRYS': {'ticker': 'DRYS', 'name': 'DryShips', 'sector': 'Shipping', 'died_year': 2019, 'color': '#3498DB'},
    'HTZ': {'ticker': 'HTZGQ', 'name': 'Hertz Global Holdings (old)', 'sector': 'Car Rental', 'died_year': 2020, 'color': '#F4D03F'},
    'CHK': {'ticker': 'CHK', 'name': 'Chesapeake Energy (old)', 'sector': 'Energy', 'died_year': 2020, 'color': '#D35400'},
    'LFIN': {'ticker': 'LFIN', 'name': 'Longfin Corp', 'sector': 'Fintech / Crypto', 'died_year': 2019, 'color': '#9B59B6'},
}


import stress_test_assets as sta
ASSET_REGISTRY = sta.realistic_thai_assets
ASSET_REGISTRY['GLD'] = {'ticker': 'GLD', 'name': 'Gold Trust ETF (GLD)', 'sector': 'Commodities', 'color': '#F59E0B'}
# ASSET_REGISTRY['SPY'] = {'ticker': 'SPY', 'name': 'S&P 500 ETF (SPY)', 'sector': 'Index', 'color': '#10B981'}


SYMBOLS = {k: v['ticker'] for k, v in ASSET_REGISTRY.items()}

SUPPORTED_RMS = {
    'MV', 'MAD', 'MSV', 'FLPM', 'SLPM', 'CVaR', 'EVaR', 'WR', 'MDD', 'ADD', 'CDaR', 'EDaR', 'UCI'
}

VERDICTS = ['STRONG +', 'MODERATE +', 'LOW +', 'NEUTRAL', 'LOW -', 'MODERATE -', 'STRONG -']

def generate_mock_verdict():
    # Bias slightly towards positive to make the backtest interesting
    weights = [0.2, 0.2, 0.15, 0.1, 0.15, 0.1, 0.1]
    return random.choices(VERDICTS, weights=weights)[0]

_HISTORICAL_DATA_CACHE = {
    'df': None,
    'last_fetched': None,
    'tickers_str': ''
}

def get_backtest_data(start_date: str = None, end_date: str = None, rm: str = 'SLPM'):
    # Parse dates
    if end_date:
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")
    else:
        end_dt = datetime.today()
        
    if start_date:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
    else:
        start_dt = end_dt - relativedelta(years=1)
        
    fetch_start_dt = start_dt - relativedelta(years=2)
    
    global _HISTORICAL_DATA_CACHE
    tickers_str = " ".join(list(SYMBOLS.values()) + ["THB=X", "BIL"])
    
    # We want to cache a wide range: e.g. from 2018-01-01 to today.
    # If the requested fetch_start_dt is >= 2018-01-01 and end_dt <= today,
    # we can use the cached dataframe.
    cache_start_limit = datetime(2018, 1, 1)
    
    # Check if cache is valid and covers the request range
    use_cache = (
        _HISTORICAL_DATA_CACHE['df'] is not None and
        _HISTORICAL_DATA_CACHE['tickers_str'] == tickers_str and
        _HISTORICAL_DATA_CACHE['last_fetched'] and 
        (datetime.now() - _HISTORICAL_DATA_CACHE['last_fetched']) < timedelta(hours=6) and
        fetch_start_dt >= cache_start_limit and
        end_dt <= datetime.today() + timedelta(days=1)
    )
    
    if use_cache:
        # Slice from cache
        closes = _HISTORICAL_DATA_CACHE['df'].loc[fetch_start_dt.strftime("%Y-%m-%d"):(end_dt + timedelta(days=1)).strftime("%Y-%m-%d")].copy()
    else:
        # Download a wide range: from min(cache_start_limit, fetch_start_dt) to today + 1 day
        actual_start_limit = min(cache_start_limit, fetch_start_dt)
        download_start = actual_start_limit.strftime("%Y-%m-%d")
        download_end = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")
        
        df = yf.download(
            tickers_str, 
            start=download_start, 
            end=download_end, 
            interval="1d", 
            progress=False
        )
        
        if isinstance(df.columns, pd.MultiIndex):
            if 'Close' in df.columns.levels[0]:
                closes_full = df['Close']
            else:
                closes_full = df
        else:
            closes_full = df
            
        closes_full = closes_full.bfill().ffill()
        closes_full.index = pd.to_datetime(closes_full.index).tz_localize(None)
        
        _HISTORICAL_DATA_CACHE['df'] = closes_full
        _HISTORICAL_DATA_CACHE['tickers_str'] = tickers_str
        _HISTORICAL_DATA_CACHE['last_fetched'] = datetime.now()
        
        closes = closes_full.loc[fetch_start_dt.strftime("%Y-%m-%d"):(end_dt + timedelta(days=1)).strftime("%Y-%m-%d")].copy()
    
    # Convert SET stocks from THB to USD dynamically
    for symbol_id, meta in ASSET_REGISTRY.items():
        ticker = meta['ticker']
        if ticker.endswith('.BK') and ticker in closes.columns and 'THB=X' in closes.columns:
            closes[ticker] = closes[ticker] / closes['THB=X']
        
    # Calculate daily returns for Riskfolio, dropping exchange rate column
    returns_df = closes.pct_change()
    if 'THB=X' in returns_df.columns:
        returns_df = returns_df.drop(columns=['THB=X'])
    
    periods = []
    
    # Filter the closes to get only the backtest window
    # We add 1 day to end_dt to ensure we include the end date if it's a trading day
    backtest_closes = closes.loc[start_dt.strftime("%Y-%m-%d"):(end_dt + timedelta(days=1)).strftime("%Y-%m-%d")]
    
    if len(backtest_closes) == 0:
        return []
        
    total_backtest_days = len(backtest_closes)
    
    # Calculate exact number of months in the selected range
    total_months = max(1, (end_dt.year - start_dt.year) * 12 + (end_dt.month - start_dt.month))
    num_periods = total_months
    
    # Because crypto trades 365 days a year, we calculate step as a float
    step = total_backtest_days / num_periods
    
    previous_top10_mom = set()
    previous_top10_sort = set()
    
    for i in range(num_periods):
        start_idx = int(i * step)
        end_idx = int(min((i + 1) * step, total_backtest_days))
        mid_idx = start_idx + (end_idx - start_idx) // 2
        
        if start_idx >= total_backtest_days: start_idx = total_backtest_days - 1
        if mid_idx >= total_backtest_days: mid_idx = total_backtest_days - 1
        
        # Get actual date for this period start
        bt_row_start = backtest_closes.iloc[start_idx]
        actual_date = bt_row_start.name
        
        # Find index of this date in the FULL closes array
        full_idx = closes.index.get_loc(actual_date)
        
        row_start = closes.iloc[full_idx]
        row_mid = backtest_closes.iloc[mid_idx]
        
        rate_start = row_start.get('THB=X')
        if pd.isna(rate_start):
            rate_start = 35.0
        elif isinstance(rate_start, pd.Series):
            rate_start = rate_start.iloc[0]
            
        rate_mid = row_mid.get('THB=X')
        if pd.isna(rate_mid):
            rate_mid = 35.0
        elif isinstance(rate_mid, pd.Series):
            rate_mid = rate_mid.iloc[0]
            
        period_data = {
            'period': i + 1,
            'date': actual_date.strftime('%Y-%m-%d'),
            'assets': {},
            'mid_month_assets': {},
            'target_weights': {},
                        'target_weights_trading': {},
            'target_weights_p1': {},
            'target_weights_p2': {},
            'target_weights_p1_p2': {},
            'target_weights_p1_hyst_mom': {},
            'target_weights_p1_hyst_sort': {},
            'usd_thb_rate_start': float(rate_start),
            'usd_thb_rate_mid': float(rate_mid)
        }
        
        # Extract training data up to the start of this month (trailing 2 years approx = 504 trading days)
        # Drop assets with NaNs in this window so optimization doesn't fail.
        start_train_idx = max(1, full_idx - 504)
        training_returns = returns_df.iloc[start_train_idx:full_idx].dropna(axis=1)
        
        # Run Riskfolio optimization
        try:
            port = rp.Portfolio(returns=training_returns)
            port.assets_stats(method_mu='hist', method_cov='ledoit')
            # Maximize Sharpe/Sortino using selected risk measure with daily 2.5% risk-free rate
            valid_rm = rm if rm in SUPPORTED_RMS else 'SLPM'
            w = port.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
            
            for ui_sym, yf_sym in SYMBOLS.items():
                if w is not None and yf_sym in w.index:
                    period_data['target_weights'][ui_sym] = float(w.loc[yf_sym, 'weights'])
                else:
                    period_data['target_weights'][ui_sym] = 0.0
        except Exception as e:
            # Fallback to equal weight if optimization fails
            print(f"Optimization failed for period {i+1}: {e}")
            for ui_sym in SYMBOLS.keys():
                period_data['target_weights'][ui_sym] = 1.0 / len(SYMBOLS)
                
        # Calculate 200-day SMA for trend filter (using up to the start of the month)
        start_sma_idx = max(0, full_idx - 200)
        sma_200 = closes.iloc[start_sma_idx:full_idx+1].mean()
        
        for ui_sym, yf_sym in SYMBOLS.items():
            base_weight = period_data['target_weights'][ui_sym]
            price_current = row_start.get(yf_sym)
            avg_200 = sma_200.get(yf_sym)
            
            if pd.isna(price_current) or pd.isna(avg_200):
                period_data['target_weights_trading'][ui_sym] = 0.0
            elif price_current > avg_200:
                period_data['target_weights_trading'][ui_sym] = base_weight
            else:
                period_data['target_weights_trading'][ui_sym] = 0.0

        # Protocol 1 & 2 Logic: Top 10 Relative Momentum & Canary
        TOP_N = 10
        momentum_window = 126 # ~6 months of trading days
        
        # Calculate 6-month momentum for all assets
        start_mom_idx = max(0, full_idx - momentum_window)
        current_prices = closes.iloc[full_idx]
        past_prices = closes.iloc[start_mom_idx]
        
        momentums = {}
        for ui_sym, yf_sym in SYMBOLS.items():
            try:
                curr_p = float(current_prices.get(yf_sym, 0))
                past_p = float(past_prices.get(yf_sym, 0))
                if past_p > 0 and curr_p > 0:
                    momentums[ui_sym] = (curr_p / past_p) - 1
                else:
                    momentums[ui_sym] = -999.0
            except:
                momentums[ui_sym] = -999.0
                
        # Calculate 6-month Sortino for all assets
        sortinos = {}
        mom_returns = returns_df.iloc[start_mom_idx:full_idx]
        for ui_sym, yf_sym in SYMBOLS.items():
            try:
                if yf_sym in mom_returns.columns:
                    asset_ret = mom_returns[yf_sym].dropna()
                    if len(asset_ret) > 30:
                        mean_ret = asset_ret.mean() * 252
                        downside_ret = asset_ret[asset_ret < 0]
                        if len(downside_ret) > 0:
                            downside_std = downside_ret.std() * (252 ** 0.5)
                            sortinos[ui_sym] = mean_ret / downside_std if downside_std > 0 else 999.0
                        else:
                            sortinos[ui_sym] = 999.0
                    else:
                        sortinos[ui_sym] = -999.0
                else:
                    sortinos[ui_sym] = -999.0
            except:
                sortinos[ui_sym] = -999.0
                
        # Calculate BIL (Risk Free) momentum
        try:
            curr_bil = float(current_prices.get('BIL', 0))
            past_bil = float(past_prices.get('BIL', 0))
            if past_bil > 0 and curr_bil > 0:
                bil_mom = (curr_bil / past_bil) - 1
            else:
                bil_mom = 0.02 # Fallback 2% per 6 months
        except:
            bil_mom = 0.02
            
        # 1. Base Approved (Price > 200 SMA)
        base_approved = [sym for sym in SYMBOLS.keys() if period_data['target_weights_trading'][sym] > 0]
        
        approved_momentums = {sym: momentums[sym] for sym in base_approved}
        sorted_approved = sorted(approved_momentums.keys(), key=lambda k: approved_momentums[k], reverse=True)
        top_n_approved = sorted_approved[:TOP_N]
        
        # 2b. Hysteresis Momentum
        approved_momentums_hyst = {}
        for sym in base_approved:
            score = momentums[sym]
            if sym in previous_top10_mom:
                score = score * 1.15 if score > 0 else score * 0.85
            approved_momentums_hyst[sym] = score
        sorted_approved_hyst_mom = sorted(approved_momentums_hyst.keys(), key=lambda k: approved_momentums_hyst[k], reverse=True)
        top_n_approved_hyst_mom = sorted_approved_hyst_mom[:TOP_N]
        previous_top10_mom = set(top_n_approved_hyst_mom)

        # 2c. Hysteresis Sortino
        approved_sortinos_hyst = {}
        for sym in base_approved:
            score = sortinos.get(sym, -999.0)
            if sym in previous_top10_sort:
                score = score * 1.15 if score > 0 else score * 0.85
            approved_sortinos_hyst[sym] = score
        sorted_approved_hyst_sort = sorted(approved_sortinos_hyst.keys(), key=lambda k: approved_sortinos_hyst[k], reverse=True)
        top_n_approved_hyst_sort = sorted_approved_hyst_sort[:TOP_N]
        previous_top10_sort = set(top_n_approved_hyst_sort)

        
        # 3. Canary Condition: Does the BEST performing approved asset beat BIL?
        canary_dead = False
        if len(sorted_approved) == 0:
            canary_dead = True
        else:
            best_mom = approved_momentums[sorted_approved[0]]
            if best_mom < bil_mom:
                canary_dead = True

        # 4. Secondary Riskfolio Optimization for Top N
        period_data['target_weights_p1'] = {sym: 0.0 for sym in SYMBOLS.keys()}
        if len(top_n_approved) > 0:
            top_n_yf = [SYMBOLS[sym] for sym in top_n_approved]
            try:
                # Filter returns for just the Top N
                top_returns = training_returns[top_n_yf].dropna(axis=1)
                if len(top_returns.columns) > 0:
                    port_top = rp.Portfolio(returns=top_returns)
                    port_top.assets_stats(method_mu='hist', method_cov='ledoit')
                    w_top = port_top.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
                    
                    for ui_sym in top_n_approved:
                        yf_sym = SYMBOLS[ui_sym]
                        if w_top is not None and yf_sym in w_top.index:
                            period_data['target_weights_p1'][ui_sym] = float(w_top.loc[yf_sym, 'weights'])
                else:
                    raise Exception("No valid returns for top N")
            except Exception as e:
                print(f"Top N Optimization failed for period {i+1}: {e}")
                for ui_sym in top_n_approved:
                    period_data['target_weights_p1'][ui_sym] = 1.0 / len(top_n_approved)

        # 4b. Optimization for Hysteresis Momentum
        period_data['target_weights_p1_hyst_mom'] = {sym: 0.0 for sym in SYMBOLS.keys()}
        if len(top_n_approved_hyst_mom) > 0:
            top_n_yf = [SYMBOLS[sym] for sym in top_n_approved_hyst_mom]
            try:
                top_returns = training_returns[top_n_yf].dropna(axis=1)
                if len(top_returns.columns) > 0:
                    port_top = rp.Portfolio(returns=top_returns)
                    port_top.assets_stats(method_mu='hist', method_cov='ledoit')
                    w_top = port_top.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
                    for ui_sym in top_n_approved_hyst_mom:
                        yf_sym = SYMBOLS[ui_sym]
                        if w_top is not None and yf_sym in w_top.index:
                            period_data['target_weights_p1_hyst_mom'][ui_sym] = float(w_top.loc[yf_sym, 'weights'])
                else:
                    raise Exception("No valid returns")
            except Exception:
                for ui_sym in top_n_approved_hyst_mom:
                    period_data['target_weights_p1_hyst_mom'][ui_sym] = 1.0 / len(top_n_approved_hyst_mom)

        # 4c. Optimization for Hysteresis Sortino
        period_data['target_weights_p1_hyst_sort'] = {sym: 0.0 for sym in SYMBOLS.keys()}
        if len(top_n_approved_hyst_sort) > 0:
            top_n_yf = [SYMBOLS[sym] for sym in top_n_approved_hyst_sort]
            try:
                top_returns = training_returns[top_n_yf].dropna(axis=1)
                if len(top_returns.columns) > 0:
                    port_top = rp.Portfolio(returns=top_returns)
                    port_top.assets_stats(method_mu='hist', method_cov='ledoit')
                    w_top = port_top.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
                    for ui_sym in top_n_approved_hyst_sort:
                        yf_sym = SYMBOLS[ui_sym]
                        if w_top is not None and yf_sym in w_top.index:
                            period_data['target_weights_p1_hyst_sort'][ui_sym] = float(w_top.loc[yf_sym, 'weights'])
                else:
                    raise Exception("No valid returns")
            except Exception:
                for ui_sym in top_n_approved_hyst_sort:
                    period_data['target_weights_p1_hyst_sort'][ui_sym] = 1.0 / len(top_n_approved_hyst_sort)
                    
        # 5. Generate P2 and P1_P2 Weights
        period_data['target_weights_p2'] = {sym: 0.0 for sym in SYMBOLS.keys()}
        period_data['target_weights_p1_p2'] = {sym: 0.0 for sym in SYMBOLS.keys()}
        
        if canary_dead:
            # Canary is dead: Fall back entirely to Gold (GLD)
            period_data['target_weights_p2']['GLD'] = 1.0
            period_data['target_weights_p1_p2']['GLD'] = 1.0
        else:
            # Canary is alive: Proceed normally
            period_data['target_weights_p2'] = dict(period_data['target_weights_trading'])
            period_data['target_weights_p1_p2'] = dict(period_data['target_weights_p1'])

        
        for ui_sym, yf_sym in SYMBOLS.items():
            # Start of month price
            price_start = row_start.get(yf_sym)
            if pd.isna(price_start): price_start = None
            elif isinstance(price_start, pd.Series): price_start = price_start.iloc[0]
            
            # Mid month price
            price_mid = row_mid.get(yf_sym)
            if pd.isna(price_mid): price_mid = None
            elif isinstance(price_mid, pd.Series): price_mid = price_mid.iloc[0]
                
            if price_start is not None:
                period_data['assets'][ui_sym] = {
                    'price': float(price_start),
                    'verdict': generate_mock_verdict()
                }
            if price_mid is not None:
                period_data['mid_month_assets'][ui_sym] = {
                    'price': float(price_mid)
                }
            
        periods.append(period_data)
        
    return periods

def get_live_weights(rm: str = 'SLPM', strat: str = 'Base'):
    # Fetch exact trailing 2 years to today for training
    end_dt = datetime.today()
    start_dt = end_dt - relativedelta(years=2)
    
    tickers_str = " ".join(list(SYMBOLS.values()) + ["THB=X", "BIL"])
    df = yf.download(
        tickers_str, 
        start=start_dt.strftime("%Y-%m-%d"), 
        end=(end_dt + timedelta(days=1)).strftime("%Y-%m-%d"), 
        interval="1d", 
        progress=False
    )
    
    if isinstance(df.columns, pd.MultiIndex):
        closes = df['Close'] if 'Close' in df.columns.levels[0] else df
    else:
        closes = df
        
    closes = closes.bfill().ffill()
    
    # Convert SET stocks from THB to USD dynamically
    for symbol_id, meta in ASSET_REGISTRY.items():
        ticker = meta['ticker']
        if ticker.endswith('.BK') and ticker in closes.columns and 'THB=X' in closes.columns:
            closes[ticker] = closes[ticker] / closes['THB=X']
        
    returns_df = closes.pct_change()
    if 'THB=X' in returns_df.columns:
        returns_df = returns_df.drop(columns=['THB=X'])
    
    # Drop NaNs but skip the first row (which is NaN for all due to pct_change)
    training_returns = returns_df.iloc[1:].dropna(axis=1)
    
    # Get the latest price for each symbol
    latest_prices = {}
    for ui_sym, yf_sym in SYMBOLS.items():
        price = closes.iloc[-1].get(yf_sym)
        if pd.isna(price):
            price = 100.0
        elif isinstance(price, pd.Series):
            price = price.iloc[0]
        latest_prices[ui_sym] = float(price)
        
    # Get the latest exchange rate
    rate = closes.iloc[-1].get('THB=X')
    if pd.isna(rate):
        usd_thb_rate = 35.0
    elif isinstance(rate, pd.Series):
        usd_thb_rate = float(rate.iloc[0])
    else:
        usd_thb_rate = float(rate)
        
    # 1. Base Target Weights
    base_target_weights = {}
    valid_rm = rm if rm in SUPPORTED_RMS else 'SLPM'
    try:
        port = rp.Portfolio(returns=training_returns)
        port.assets_stats(method_mu='hist', method_cov='ledoit')
        w = port.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
        
        for ui_sym, yf_sym in SYMBOLS.items():
            if w is not None and yf_sym in w.index:
                base_target_weights[ui_sym] = float(w.loc[yf_sym, 'weights'])
            else:
                base_target_weights[ui_sym] = 0.0
    except Exception as e:
        print(f"Live Optimization failed: {e}")
        for ui_sym in SYMBOLS.keys():
            base_target_weights[ui_sym] = 1.0 / len(SYMBOLS)
            
    # Calculate 200 SMA
    sma_200 = closes.iloc[-200:].mean() if len(closes) >= 200 else closes.mean()
    
    # Calculate 6-month Momentum
    momentum_window = 126
    start_mom_idx = max(0, len(closes) - momentum_window - 1)
    current_prices = closes.iloc[-1]
    past_prices = closes.iloc[start_mom_idx]
    
    momentums = {}
    for ui_sym, yf_sym in SYMBOLS.items():
        try:
            curr_p = float(current_prices.get(yf_sym, 0))
            past_p = float(past_prices.get(yf_sym, 0))
            if past_p > 0 and curr_p > 0:
                momentums[ui_sym] = (curr_p / past_p) - 1
            else:
                momentums[ui_sym] = -999.0
        except:
            momentums[ui_sym] = -999.0
            
    # Calculate BIL Mom
    try:
        curr_bil = float(current_prices.get('BIL', 0))
        past_bil = float(past_prices.get('BIL', 0))
        bil_mom = (curr_bil / past_bil) - 1 if (past_bil > 0 and curr_bil > 0) else 0.02
    except:
        bil_mom = 0.02

    # Calculate 6-month Sortino
    sortinos = {}
    mom_returns = returns_df.iloc[start_mom_idx:]
    for ui_sym, yf_sym in SYMBOLS.items():
        try:
            if yf_sym in mom_returns.columns:
                asset_ret = mom_returns[yf_sym].dropna()
                if len(asset_ret) > 30:
                    mean_ret = asset_ret.mean() * 252
                    downside_ret = asset_ret[asset_ret < 0]
                    if len(downside_ret) > 0:
                        downside_std = downside_ret.std() * (252 ** 0.5)
                        sortinos[ui_sym] = mean_ret / downside_std if downside_std > 0 else 999.0
                    else:
                        sortinos[ui_sym] = 999.0
                else:
                    sortinos[ui_sym] = -999.0
            else:
                sortinos[ui_sym] = -999.0
        except:
            sortinos[ui_sym] = -999.0

    target_weights_trading = {}
    for ui_sym, yf_sym in SYMBOLS.items():
        base_w = base_target_weights[ui_sym]
        curr_p = closes.iloc[-1].get(yf_sym)
        avg_200 = sma_200.get(yf_sym)
        if pd.isna(curr_p) or pd.isna(avg_200):
            target_weights_trading[ui_sym] = 0.0
        elif curr_p > avg_200:
            target_weights_trading[ui_sym] = base_w
        else:
            target_weights_trading[ui_sym] = 0.0
            
    base_approved = [sym for sym in SYMBOLS.keys() if target_weights_trading[sym] > 0]
    approved_momentums = {sym: momentums[sym] for sym in base_approved}
    sorted_approved = sorted(approved_momentums.keys(), key=lambda k: approved_momentums[k], reverse=True)
    top_n_approved = sorted_approved[:10]
    
    canary_dead = len(sorted_approved) == 0 or approved_momentums[sorted_approved[0]] < bil_mom
    
    target_weights_p1 = {sym: 0.0 for sym in SYMBOLS.keys()}
    if len(top_n_approved) > 0:
        top_n_yf = [SYMBOLS[sym] for sym in top_n_approved]
        try:
            top_returns = training_returns[top_n_yf].dropna(axis=1)
            port_top = rp.Portfolio(returns=top_returns)
            port_top.assets_stats(method_mu='hist', method_cov='ledoit')
            w_top = port_top.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
            for ui_sym in top_n_approved:
                yf_sym = SYMBOLS[ui_sym]
                if w_top is not None and yf_sym in w_top.index:
                    target_weights_p1[ui_sym] = float(w_top.loc[yf_sym, 'weights'])
        except:
            for ui_sym in top_n_approved:
                target_weights_p1[ui_sym] = 1.0 / len(top_n_approved)
                
    # For Hysteresis we just use normal momentum/sortino for the live spot calculation as we lack true history
    target_weights_p1_hyst_mom = dict(target_weights_p1)
    
    # Hysteresis Sortino equivalent
    approved_sortinos = {sym: sortinos.get(sym, -999.0) for sym in base_approved}
    sorted_approved_sort = sorted(approved_sortinos.keys(), key=lambda k: approved_sortinos[k], reverse=True)
    top_n_approved_sort = sorted_approved_sort[:10]
    
    target_weights_p1_hyst_sort = {sym: 0.0 for sym in SYMBOLS.keys()}
    if len(top_n_approved_sort) > 0:
        top_n_yf = [SYMBOLS[sym] for sym in top_n_approved_sort]
        try:
            top_returns = training_returns[top_n_yf].dropna(axis=1)
            port_top = rp.Portfolio(returns=top_returns)
            port_top.assets_stats(method_mu='hist', method_cov='ledoit')
            w_top = port_top.optimization(model='Classic', rm=valid_rm, obj='Sharpe', rf=0.025/252, l=0)
            for ui_sym in top_n_approved_sort:
                yf_sym = SYMBOLS[ui_sym]
                if w_top is not None and yf_sym in w_top.index:
                    target_weights_p1_hyst_sort[ui_sym] = float(w_top.loc[yf_sym, 'weights'])
        except:
            for ui_sym in top_n_approved_sort:
                target_weights_p1_hyst_sort[ui_sym] = 1.0 / len(top_n_approved_sort)

    target_weights_p2 = {sym: 0.0 for sym in SYMBOLS.keys()}
    target_weights_p1_p2 = {sym: 0.0 for sym in SYMBOLS.keys()}
    
    if canary_dead:
        target_weights_p2['GLD'] = 1.0
        target_weights_p1_p2['GLD'] = 1.0
    else:
        target_weights_p2 = dict(target_weights_trading)
        target_weights_p1_p2 = dict(target_weights_p1)

    def apply_gold_fallback(weights):
        gold_w = dict(weights)
        s = sum(gold_w.values())
        if s < 1.0:
            gold_w['GLD'] = gold_w.get('GLD', 0.0) + (1.0 - s)
        return gold_w

    target_weights_p1_gold = apply_gold_fallback(target_weights_p1)
    target_weights_p1_gold_hyst_mom = apply_gold_fallback(target_weights_p1_hyst_mom)
    target_weights_p1_gold_hyst_sort = apply_gold_fallback(target_weights_p1_hyst_sort)

    # Select final weights based on strat
    if strat == 'Trading':
        final_weights = target_weights_trading
    elif strat == 'P1':
        final_weights = target_weights_p1
    elif strat in ('P1Gold', 'P1GoldPR'):
        final_weights = target_weights_p1_gold
    elif strat == 'P1_Hyst_Mom':
        final_weights = target_weights_p1_hyst_mom
    elif strat in ('P1Gold_Hyst_Mom', 'P1GoldPR_Hyst_Mom'):
        final_weights = target_weights_p1_gold_hyst_mom
    elif strat == 'P1_Hyst_Sort':
        final_weights = target_weights_p1_hyst_sort
    elif strat in ('P1Gold_Hyst_Sort', 'P1GoldPR_Hyst_Sort'):
        final_weights = target_weights_p1_gold_hyst_sort
    elif strat == 'P2':
        final_weights = target_weights_p2
    elif strat == 'P1_P2':
        final_weights = target_weights_p1_p2
    else:
        final_weights = base_target_weights
            
    return {
        "prices": latest_prices,
        "target_weights": final_weights,
        "date": closes.index[-1].strftime("%Y-%m-%d"),
        "usd_thb_rate": usd_thb_rate
    }
