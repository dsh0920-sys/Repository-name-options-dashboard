import json

tickers = ["QQQ","NVDA","TSLA","AMZN","GOOGL","SOXX","PLTR","CRWV","IREN","IONQ","TEM","EWY"]
keys = ['date','price_date','spot','chg_pct','put_wall','call_wall','gamma_flip','gex_total_bn','max_pain','pcr_oi','atm_iv','opex_biggest','occ','volume_mix']

for t in tickers:
    print(f"=== {t} ===")
    try:
        d = json.load(open(f"{t}_latest.json"))
    except FileNotFoundError:
        print("MISSING")
        continue
    for k in keys:
        print(k, ":", d.get(k))
    print()
