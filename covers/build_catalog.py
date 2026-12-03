# 알라딘 베스트·스테디셀러(연도별·월별·분야별) 목록으로 한국어 책 목록을 만든다 → covers/catalog.json
# 항목: [제목, 저자, 출간연도, 출판사]
import re, json, time, urllib.request, html, sys
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36","Accept-Language":"ko-KR,ko;q=0.9"}
def get(u):
    for t in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: return r.read().decode("utf-8","ignore")
        except Exception: time.sleep(2+t*3)
    return ""
ITEM=re.compile(r'<a href="[^"]*wproduct\.aspx\?ItemId=(\d+)" class="bo3">(?:<b>)?(.*?)(?:</b>)?</a>(.*?)</li>\s*<li>(.*?)</li>',re.S)
def clean(s): return html.unescape(re.sub(r"<.*?>","",s)).strip()
def parse(h):
    out=[]
    for m in ITEM.finditer(h):
        iid,title,sub,info=m.groups()
        auth=re.findall(r'AuthorSearch=[^"]*">(.*?)</a>',info)
        pub=re.findall(r'PublisherSearch=[^"]*"\s*>(.*?)</a>',info,re.I)
        y=re.search(r'(\d{4})년',info)
        out.append([clean(title),clean(auth[0]) if auth else "",y.group(1) if y else "",clean(pub[0]) if pub else ""])
    return out
mode=sys.argv[1] if len(sys.argv)>1 else "big"
B="https://www.aladin.co.kr/shop/common/wbest.aspx?BranchType=1&cnt=1000&SortOrder=1"
CATS=[1,170,336,656,55889,798,74,987,1237,517,55890,1230,1196,1108,1137,2551,1322,351,2030,2105,13789]
urls=[]
for p in range(1,21): urls.append(f"{B}&BestType=SteadySeller&CID=0&page={p}")
for y in range(2026,1999,-1):
    for p in range(1,21): urls.append(f"{B}&BestType=YearlyBest&CID=0&Year={y}&page={p}")
# 분야별 전체 목록(판매지수순)을 깊게: 베스트셀러에 오르지 않은 책까지
BR="https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=2&Stockstatus=1&PublishDay=0"
DEPTH={1:260,170:260,336:150,656:220,55889:150,798:220,74:150,987:110,1237:90,517:90,55890:90,1230:50,1196:40,1108:120,1137:60,2551:50,1322:40,351:60,2030:40,2105:60,13789:40}
for c,n in DEPTH.items():
    for p in range(1,n+1): urls.append(f"{BR}&CID={c}&page={p}")
# 최근 출간(84일) 분야별 신간
for c in DEPTH:
    for p in range(1,11): urls.append(f"{BR.replace('SortOrder=2','SortOrder=6').replace('PublishDay=0','PublishDay=84')}&CID={c}&page={p}")
if mode.startswith("probe"): urls=[urls[0],f"{B}&BestType=MonthlyBest&CID=0&Year=2025&Month=3&page=2",f"{B}&BestType=YearlyBest&CID=170&Year=2024&page=15"]
seen=set();order=[]
def add(items):
    for t,a,y,pub in items:
        k=re.sub(r"\s","",t)+"|"+a
        if t and k not in seen: seen.add(k);order.append([t,a,y,pub])
def job(u):
    h=get(u);time.sleep(0.15);return u,parse(h)
done=0;empty=0
with ThreadPoolExecutor(6) as ex:
    for u,items in ex.map(job,urls):
        done+=1
        if not items: empty+=1
        if mode.startswith("probe"):
            print(u,len(items),items[:3])
            m=ITEM.search(get(u)) 
            if m: print("RAW",m.group(4)[:1200])
        add(items)
        if done%200==0: print(done,len(urls),len(order),"empty",empty,flush=True)
if not mode.startswith("probe"):
    clean2=lambda x:re.sub(r"[\t\n]"," ",x)
    open("covers/catalog.tsv","w",encoding="utf-8").write("\n".join("\t".join(clean2(f) for f in r) for r in order))
print("total",len(order),"requests",len(urls),"empty",empty)
