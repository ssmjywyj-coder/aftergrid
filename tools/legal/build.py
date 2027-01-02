"""privacy.html, terms.html, support.html 만들기: python3 tools/legal/build.py
필요: pip install opencc-python-reimplemented. 방식은 대표님의 원본 게임 약관 도구를 옮겨 이 게임 것만 남김."""
import os,re,sys,opencc
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from text import T
OP='락스타개러지';MAIL='<a href="mailto:ssmjywyj@gmail.com">ssmjywyj@gmail.com</a>';EFF='2027-01-15'
LN={'ko':'한국어','en':'English','ja':'日本語','zh-Hans':'简体中文','zh-Hant':'繁體中文'}
cc=opencc.OpenCC('s2twp')
FIX=[('個人資訊','個人資料'),('隱私政策','隱私權政策'),('使用條款','服務條款'),('應用商店','應用程式商店'),('監護人','法定代理人'),('賬號','帳號'),('購買專案','購買項目'),('為物件','為對象'),('型別','類型'),('無響應','無回應'),('識別符號','識別碼'),('訪問日誌','存取紀錄'),('記錄','紀錄'),('小區','社區'),('臺灣','台灣'),('安全紀錄存取','安全保留存取'),('郵箱','電子郵件'),('運營者','營運者'),('當前位置','目前位置'),('“','「'),('”','」')]
def conv(o):
    if isinstance(o,str):
        s=cc.convert(o)
        for a,b in FIX: s=s.replace(a,b)
        return re.sub('應用(?!程式)','應用程式',s)
    if isinstance(o,dict): return {k:conv(v) for k,v in o.items()}
    return [conv(v) for v in o]
T['zh-Hant']=conv(T['zh-Hans'])
CSS='body{margin:0;background:#0d1628;color:#e9eff9;font:16px/1.75 system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Hiragino Sans","PingFang TC","Microsoft YaHei",sans-serif}html[lang=ko] main{word-break:keep-all}main{max-width:680px;margin:auto;padding:22px 20px 70px}h1{font-size:24px;line-height:1.35;color:#fff;border-left:6px solid #ff8a3c;padding-left:12px}h2{font-size:18px;margin:28px 0 4px;color:#ffb27a}h3{font-size:16px;margin:14px 0 0}p{margin:6px 0}a{color:#7fdcff;overflow-wrap:anywhere}nav{display:flex;flex-wrap:wrap;gap:6px 16px}nav a{padding:8px 0}nav.l{border-bottom:1px solid #2f4470;padding-bottom:8px;margin-bottom:8px}a[aria-current]{color:#ffb27a;font-weight:700;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:14.5px;margin:10px 0}td,th{border:1px solid #2f4470;padding:8px 9px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#1a2947}section[hidden]{display:none}'
JS='(()=>{const L=["ko","en","ja","zh-Hans","zh-Hant"],q=new URLSearchParams(location.search).get("lang")||location.hash.slice(1),n=(navigator.language||"").toLowerCase();let c=L.find(l=>l===q)||(q==="zh"?"zh-Hans":"")||(/^zh/.test(n)?(/tw|hk|mo|hant/.test(n)?"zh-Hant":"zh-Hans"):L.find(l=>n.startsWith(l)))||"en";const s=l=>{c=l;document.documentElement.lang=l;for(const e of document.querySelectorAll("section[data-l]"))e.hidden=e.dataset.l!==l;for(const a of document.querySelectorAll("nav.l a"))a.hash==="#"+l?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current");document.title=document.querySelector("section[data-l=\\""+l+"\\"] h1").textContent};s(c);addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(L.includes(h)){s(h);scrollTo(0,0)}})})()'
KIND=('privacy','terms','support');p=lambda s:f'<p>{s}</p>'
def tab(h,r): return '<table><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
def page(kind):
    out=[]
    for l in LN:
        d=T[l];P=d['privacy'];i=KIND.index(kind)
        b=['<nav>'+''.join(f'<a href="{f}.html#{l}"'+(' aria-current="page"' if f==kind else '')+f'>{t}</a>' for f,t in zip(KIND,d['nav']))+'</nav>',f'<h1>{d["name"]} {d["nav"][i]}</h1>'+('' if kind=='support' else p(f'{d["eff"]}: {EFF}'))]
        if kind=='privacy':
            S=[p(P['sum']),tab(P['th'],P['rows']),tab(P['th2'],P['out'])+p(P['outnote'])+p(P['web'])+p(P['none']),p(P['ads']),p(P['iap']),p(P['keep']),p(P['kid']),p(P['right']),p(P['safe']),''.join(f'<h3>{a}</h3>'+p(c) for a,c in P['reg'])+p(P['other']),p(P['contact']),p(P['chg'])]
            assert len(S)==len(P['h']);b+=[f'<h2>{h}</h2>{s}' for h,s in zip(P['h'],S)]
        elif kind=='terms': b+=[f'<h2>{n}. {h}</h2>'+p(s) for n,(h,s) in enumerate(d['terms'],1)]
        else:
            z=d['support'];b+=[f'<h2>{q}</h2>'+p(a) for q,a in z['qa']]+[f'<h2>{d["terms"][-1][0]}</h2>'+p(z['mail']+': {MAIL}')+p(z['note'])]
        s=''.join(b).replace('{N}',d['name']).replace('{OP}',OP).replace('{MAIL}',MAIL);assert not re.search(r'\{[A-Z]+\}|\*(free|items|iap|ad|save)',s)
        out.append(f'<section data-l="{l}" lang="{l}">{s}</section>')
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T["ko"]["name"]}</title><style>{CSS}</style></head><body><main><nav class="l">'+''.join(f'<a href="#{l}" lang="{l}">{t}</a>' for l,t in LN.items())+'</nav>'+'\n'.join(out)+f'</main><script>{JS}</script></body></html>\n'
if __name__=='__main__':
    root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
    for k in KIND: open(f'{root}/{k}.html','w',encoding='utf8').write(page(k));print(k,os.path.getsize(f'{root}/{k}.html'))
