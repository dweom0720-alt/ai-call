import re,sys,urllib.request,html
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36","Accept-Language":"ko-KR,ko;q=0.9"}
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: return r.read().decode("utf-8","ignore")
    except Exception as e: return "ERR "+str(e)
U=["https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=2&page=1&Stockstatus=1&PublishDay=0&CID=2172",
"https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=2&page=40&Stockstatus=1&PublishDay=0&CID=2172",
"https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=2&page=200&Stockstatus=1&PublishDay=0&CID=170",
"https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=2&page=1000&Stockstatus=1&PublishDay=0&CID=170"]
for u in U:
    h=get(u);t=[html.unescape(re.sub("<.*?>","",x)) for x in re.findall(r'class="bo3">(.*?)</a>',h,re.S)]
    print("URL",u,"len",len(h),"bo3",len(t),t[:6])
    print("HAS_PIVOT","피벗 오어 다이" in h, re.findall(r"(\d[\d,]*)\s*(?:개|건)의? ?상품",h)[:3])
