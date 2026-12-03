import re,sys,urllib.request,html
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36","Accept-Language":"ko-KR,ko;q=0.9"}
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: return r.read().decode("utf-8","ignore")
    except Exception as e: return "ERR "+str(e)
U=["https://www.aladin.co.kr/shop/common/wnew.aspx?NewType=New&BranchType=1&CID=170&page=1",
"https://www.aladin.co.kr/shop/common/wnew.aspx?ViewRowsCount=50&ViewType=Detail&SortOrder=5&page=1&BranchType=1&PublishDay=84&NewType=New&CID=170",
"https://www.aladin.co.kr/shop/common/wnew.aspx?NewType=SpecialNew&BranchType=1&CID=170",
"https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=6&page=1&Stockstatus=1&PublishDay=84&CID=170",
"https://www.aladin.co.kr/shop/wbrowse.aspx?BrowseTarget=List&ViewRowsCount=50&ViewType=Detail&PublishMonth=0&SortOrder=6&page=3&Stockstatus=1&PublishDay=84&CID=2172",
"https://www.aladin.co.kr/search/wsearchresult.aspx?SearchTarget=Book&SearchWord=%ED%94%BC%EB%B2%97+%EC%98%A4%EC%96%B4+%EB%8B%A4%EC%9D%B4"]
for u in U:
    h=get(u);t=[html.unescape(re.sub("<.*?>","",x)) for x in re.findall(r'class="bo3">(.*?)</a>',h,re.S)]
    print("URL",u,"len",len(h),"bo3",len(t),t[:6])
    i=h.find('class="bo3"')
    if i>0: print("CTX",re.sub(r"\s+"," ",h[i-300:i+900]))
