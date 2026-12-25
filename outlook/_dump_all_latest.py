import json, os

SYMS = ["QQQ","NVDA","TSLA","AMZN","GOOGL","SOXX","PLTR","CRWV","IREN","IONQ","TEM","EWY"]
KEYS = ['date','price_date','spot','chg_pct','put_wall','call_wall','gamma_flip','gex_total_bn','max_pain','pcr_oi','atm_iv','opex_biggest','occ','volume_mix']

for sym in SYMS:
    path = f"data/analytics/{sym}_latest.json"
    print(f"=== {sym} ===")
    if not os.path.exists(path):
        print("MISSING")
        continue
    d = json.load(open(path))
    for k in KEYS:
        print(k, "=", d.get(k))
    print()
