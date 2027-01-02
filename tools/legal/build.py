"""개인정보처리방침·이용약관·도움말 세 파일을 5개 언어로 만듦. 쓰는 법: python3 tools/legal/build.py (opencc 필요)
출처: 한승수 대표님의 비공개 저장소 ops-hub 의 docs/skins/legal/build.py 를 복사해 이 게임 하나만 만들도록 줄임."""
import os,re,sys,opencc
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from text import T
OP='락스타개러지'; MAIL='<a href="mailto:ssmjywyj@gmail.com">ssmjywyj@gmail.com</a>'; EFF='2027-01-15'
LN={'ko':'한국어','en':'English','ja':'日本語','zh-Hans':'简体中文','zh-Hant':'繁體中文'}
cc=opencc.OpenCC('s2twp')
def conv(o):
  if isinstance(o,str):
    s=cc.convert(o)
    for a,b in [('個人資訊','個人資料'),('隱私政策','隱私權政策'),('使用條款','服務條款'),('登出帳號','刪除帳號'),('登出整個帳號','刪除整個帳號'),('登出後','刪除後'),('登出','刪除帳號'),('應用商店','應用程式商店'),('監護人','法定代理人'),('賬號','帳號'),('購買專案','購買項目'),('為物件','為對象'),('型別','類型'),('無響應','無回應'),('識別符號','識別碼'),('個性化','個人化'),('刪除帳號帳號','刪除帳號'),('刪除帳號整個帳號','刪除整個帳號'),('訪問日誌','存取紀錄'),('記錄','紀錄'),('小區','社區'),('臺灣','台灣'),('運營者','營運者'),('郵箱','電子信箱'),('並通過加密','並透過加密'),('可通過下方','可透過下方'),('“','「'),('”','」'),('存取紀錄(如IP地址)，營運者不會收到這些日誌','存取紀錄(如IP位址)，營運者不會收到這些紀錄'),('IP地址','IP位址')]: s=s.replace(a,b)
    return s
  if isinstance(o,dict): return {k:conv(v) for k,v in o.items()}
  return type(o)(conv(v) for v in o)
T['zh-Hant']=conv(T['zh-Hans']);T['zh-Hant']['name']='SAUCER STREET 街區外星警報'
CSS='body{margin:0;background:#11132b;color:#e3e6f7;font:16px/1.75 "IBM Plex Sans KR",system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Hiragino Sans","PingFang TC","Microsoft YaHei",sans-serif}html[lang=ko] main{word-break:keep-all}main{max-width:680px;margin:auto;padding:22px 20px 70px}h1{font-size:24px;line-height:1.35;color:#7df6e3}h2{font-size:18px;margin:28px 0 4px;color:#c5b2ff}h3{font-size:16px;margin:14px 0 0}p{margin:6px 0}a{color:#9ec4ff}nav{display:flex;flex-wrap:wrap;gap:6px 16px}nav a{padding:8px 0}nav.l{border-bottom:1px solid #3a4088;padding-bottom:8px;margin-bottom:8px}a[aria-current]{color:#7df6e3;font-weight:700;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:14.5px;margin:10px 0}td,th{border:1px solid #3a4088;padding:8px 9px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#1c1e47}section[hidden]{display:none}'
JS='(()=>{const L=["ko","en","ja","zh-Hans","zh-Hant"],q=new URLSearchParams(location.search).get("lang")||location.hash.slice(1),n=(navigator.language||"").toLowerCase();let c=L.find(l=>l===q)||(q==="zh"?"zh-Hans":"")||(/^zh/.test(n)?(/tw|hk|mo|hant/.test(n)?"zh-Hant":"zh-Hans"):L.find(l=>n.startsWith(l)))||"en";const s=l=>{c=l;document.documentElement.lang=l;for(const e of document.querySelectorAll("section[data-l]"))e.hidden=e.dataset.l!==l;for(const a of document.querySelectorAll("nav.l a"))a.hash==="#"+l?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current");document.title=document.querySelector("section[data-l=\\""+l+"\\"] h1").textContent};s(c);addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(L.includes(h)){s(h);scrollTo(0,0)}})})()'
def tab(h,r): return '<table><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
def page(kind):
  out=[]
  p=lambda s:f'<p>{s}</p>'
  for l in LN:
    d=T[l];P=d['p'];ks=('privacy','terms','support')
    b=['<nav>'+''.join(f'<a href="{f}.html#{l}"'+(' aria-current="page"' if f==kind else '')+f'>{t}</a>' for f,t in zip(ks,d['nav']))+'</nav>',f'<h1>{{N}} {d["nav"][ks.index(kind)]}</h1>'+('' if kind=='support' else p(f'{d["eff"]}: {EFF}'))]
    if kind=='privacy':
      S=[p(P['sum']),tab(P['th'],P['rows']),tab(P['th2'],P['out'])+p(P['note'])+p(P['web']),p(P['noad']),p(P['noiap']),p(P['keep']),p(P['kid']),p(P['right']),p(P['safe']),''.join(f'<h3>{a}</h3>'+p(c) for a,c in P['reg'])+p(P['other']),p(P['contact']),p(P['chg'])]
      b+=[f'<h2>{h}</h2>{s}' for h,s in zip(P['h'],S,strict=True)]
    elif kind=='terms': b+=[f'<h2>{i}. {h}</h2>'+p(d['x'].get(s,s)) for i,(h,s) in enumerate(d['t'],1)]
    else: b+=[f'<h2>{q}</h2>'+p(a) for q,a in d['s']['q']]+[f'<h2>{d["t"][-1][0]}</h2><p>{d["s"]["m"]}: {{MAIL}}</p>'+p(d['s']['note'])]
    out.append(f'<section data-l="{l}" lang="{l}">'+''.join(b).replace('{N}',d['name']).replace('{OP}',OP).replace('{MAIL}',MAIL)+'</section>')
  return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T["ko"]["name"]}</title><style>{CSS}</style></head><body><main><nav class="l">'+''.join(f'<a href="#{l}" lang="{l}">{t}</a>' for l,t in LN.items())+'</nav>'+'\n'.join(out)+f'</main><script>{JS}</script></body></html>\n'
if __name__=='__main__':
  root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
  for k in('privacy','terms','support'):
    h=page(k);assert not re.search(r'\{[A-Z]+\}|\*(free|items|iap|ad|save)\b',h);open(os.path.join(root,k+'.html'),'w',encoding='utf8').write(h);print(k,len(h))
