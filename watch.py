import urllib.request, json, datetime
sites=["https://weeny.cloud","https://me.solare.cc","https://wispbyte.com","https://www.serv00.com","https://kmerhosting.com"]
out=[f"# 免费羊毛站点巡检 {datetime.datetime.utcnow().isoformat()}Z"]
for s in sites:
    try:
        req=urllib.request.Request(s,headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req,timeout=15) as r: out.append(f"- {s} -> {r.status}")
    except Exception as e: out.append(f"- {s} -> {e}")
open("report.md","w").write("\n".join(out))
print("\n".join(out))
