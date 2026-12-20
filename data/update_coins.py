"""Busca monedas conmemorativas nuevas y las añade a data/coins.json (solo ids nuevos).
Mejor esfuerzo: revisa la salida en la primera ejecución manual (workflow_dispatch)."""
import json,re,urllib.request,html
URL="https://www.ecb.europa.eu/euro/coins/comm/html/index.en.html"
P="data/coins.json";d=json.load(open(P,encoding="utf-8"))
names={v:k for k,v in {"AT":"Austria","BE":"Belgium","BG":"Bulgaria","HR":"Croatia","CY":"Cyprus","EE":"Estonia","FI":"Finland","FR":"France","DE":"Germany","GR":"Greece","IE":"Ireland","IT":"Italy","LV":"Latvia","LT":"Lithuania","LU":"Luxembourg","MT":"Malta","NL":"Netherlands","PT":"Portugal","SK":"Slovakia","SI":"Slovenia","ES":"Spain","AD":"Andorra","MC":"Monaco","SM":"San Marino","VA":"Vatican"}.items()}
t=urllib.request.urlopen(urllib.request.Request(URL,headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode("utf-8","ignore")
have={c["id"] for c in d["coins"]};new=0
for row in re.findall(r"<tr.*?</tr>",t,re.S):
    cells=[html.unescape(re.sub(r"<.*?>","",x)).strip() for x in re.findall(r"<t[dh].*?</t[dh]>",row,re.S)]
    txt=" ".join(cells);y=re.search(r"\b(20\d\d)\b",txt);c=next((v for k,v in names.items() if k in txt),None)
    if y and c and len(cells)>=2:
        desc=max(cells,key=len)[:120];i=f"{c}-{y.group(1)}-"+re.sub(r"\W+","-",desc.lower())[:40]
        if not any(x["c"]==c and str(x["y"])==y.group(1) and x["t"]!="comun" and desc[:25].lower() in x["n"].lower() for x in d["coins"]) and i not in have:
            d["coins"].append({"id":i,"c":c,"y":int(y.group(1)),"t":"conmemorativa","n":desc});have.add(i);new+=1
if new:d["version"]+=1;json.dump(d,open(P,"w",encoding="utf-8"),ensure_ascii=False,indent=0)
print("nuevas:",new)
