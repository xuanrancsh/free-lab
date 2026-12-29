import urllib.request, urllib.parse, json, datetime
since=(datetime.date.today()-datetime.timedelta(days=30)).isoformat()
queries=[f"topic:ai created:>{since} stars:>300", f"topic:llm created:>{since} stars:>300", f"topic:agent created:>{since} stars:>300"]
seen={}; out=[f"# 近30天高星AI新项目 {datetime.date.today()}"]
for q in queries:
    url="https://api.github.com/search/repositories?q="+urllib.parse.quote(q)+"&sort=stars&order=desc&per_page=20"
    req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"free-lab"})
    d=json.load(urllib.request.urlopen(req,timeout=30))
    for i in d["items"]: seen[i["full_name"]]=i
for i in sorted(seen.values(),key=lambda x:-x["stargazers_count"])[:30]:
    out.append(f"- [{i['full_name']}]({i['html_url']}) star{i['stargazers_count']} {i.get('description') or ''}")
open("ai-trending.md","w").write("\n".join(out))
