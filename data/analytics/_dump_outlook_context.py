import json, os, csv

tickers = ['QQQ','NVDA','TSLA','AMZN','GOOGL','SOXX','PLTR','CRWV','IREN','IONQ','TEM','EWY']
keys = ['date','price_date','spot','chg_pct','put_wall','call_wall','gamma_flip','gex_total_bn','max_pain','pcr_oi','atm_iv','opex_biggest','occ','volume_mix']

abase = os.path.join(os.path.dirname(os.path.abspath(__file__)))
hbase = os.path.join(abase, '..', 'history')

for t in tickers:
    print(f'===== {t} =====')
    path = os.path.join(abase, f'{t}_latest.json')
    if not os.path.exists(path):
        print('NO ANALYTICS FILE')
    else:
        with open(path) as f:
            d = json.load(f)
        for k in keys:
            print(k, ':', d.get(k))
    fpath = os.path.join(hbase, f'{t}_flows.csv')
    if os.path.exists(fpath):
        with open(fpath) as f:
            rows = list(csv.reader(f))
        header = rows[0]
        print('flows header:', header)
        for r in rows[-3:]:
            print('flows row:', r)
    else:
        print('NO FLOWS FILE')
    print()
