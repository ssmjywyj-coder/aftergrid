"""시안 3장 찍기. 게임 파일은 그대로 두고, 찍는 브라우저 안에서만 season/alien.js를 덧붙여요.
준비: 저장소 폴더에서 python3 -m http.server 8123 --bind 127.0.0.1
실행: python3 season/shot.py [battle] [boss] [title]  (title은 battle이 만든 season/spr_*.webp를 씀)"""
import asyncio,sys,os,base64
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))+'/';DSF=int(os.environ.get('DSF','2'))
ARGS=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
TAP="t=>{const e=[...document.querySelectorAll('button,[role=button],a')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&!e.disabled&&((e.id&&'#'+e.id===t)||(e.ariaLabel||e.innerText||'').replace(/\\s+/g,' ').includes(t))});if(!e.length)return false;e[e.length-1].click();return true}"
# 액자 안에서 열면 게임이 '이름만 같은 예시 동네'를 만들어요(바깥 지도 서버 없이도 됨)
FR='<!doctype html><meta name="viewport" content="width=device-width"><body style="margin:0;background:#000"><iframe src="/index.html" style="border:0;width:100vw;height:100vh"></iframe>'
async def enter(p):
  b=await p.chromium.launch(args=ARGS);c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=DSF,has_touch=True,is_mobile=True,locale='ko-KR')
  await c.add_init_script("localStorage.setItem('aftergrid',JSON.stringify({v:1,wp:{Pistol_Field:1,Rifle_Field:1},eq:{a:'Rifle_Field',b:null,m:'Melee_Pipe',t:'grenade'},st:{ammoR:200,medkit:2,grenade:3}}));Object.defineProperty(window,'devicePixelRatio',{get:()=>1.5})")
  g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
  async def h(r):await r.fulfill(body=FR,content_type='text/html')
  await g.route('**/f.html',h);await g.goto('http://127.0.0.1:8123/f.html',timeout=90000);await g.wait_for_timeout(8000)
  return b,g,[f for f in g.frames if 'index' in f.url][0]
async def play(g,f):
  for t,w in[('#l1',3),('지역 직접 선택',2),('성수동',9),('이 동네로 시작',6),('우리 동네로 출발',8)]:await f.evaluate(TAP,t);await asyncio.sleep(w)
  for _ in range(20):
    if await f.evaluate("!!(G&&G.mode==='play'&&!document.querySelector('#hud').classList.contains('in7h'))"):break
    await g.touchscreen.tap(195,760);await asyncio.sleep(1.5)
  await f.add_script_tag(path=H+'alien.js');print(await f.evaluate('ALIEN.seasonOn()'));await f.evaluate(COMMON)
COMMON="""()=>{window.clr=()=>{for(const e of ac){e.dead=1;freeR.push(e.row)}ac=[];corpse=[];G.boss=null};
 /* 앞이 트인 넓은 길을 골라 섬 */
 window.spot=(fw,sd)=>{let b=null,bs=-1;for(const r of W.roads)if(r.w>=6)for(let s=6;s<r.len-6;s+=3){const o=at(r,s),n=at(r,min(r.len-1,s+2)),a0=atan2(n.x-o.x,n.z-o.z);if(hypot(o.x,o.z)>RAD-34)continue;for(const a of[a0,a0+PI]){const f=[sin(a),cos(a)];let ok=0;for(let u=-5;u<fw;u+=1)for(let v=-sd;v<=sd;v+=1){const m=mk(o.x+f[0]*u-f[1]*v,o.z+f[1]*u+f[0]*v);if(!(m&(BLD|PROP)))ok+=2}for(let u=-2;u<fw-4;u+=1)for(const v of[-10,-9,-8,-7,7,8,9,10])if(mk(o.x+f[0]*u-f[1]*v,o.z+f[1]*u+f[0]*v)&BLD)ok+=1.2;if(ok>bs){bs=ok;b=[o.x,o.z,a]}}}
  P.x=b[0];P.z=b[1];yaw=wantYaw=b[2];P.yaw=b[2];tg.set(P.x,1,P.z);P.hp=P.mx=100;window.F=[sin(b[2]),cos(b[2])];window.at2=(u,v)=>[P.x+F[0]*u-F[1]*v,P.z+F[1]*u+F[0]*v];bfs();return[bs,b]};
 window.ADD=[];sv.tut=new Proxy({},{get:()=>1,set:()=>true});const T7=()=>document.querySelectorAll('button,div,span,p').forEach(e=>{if(/^(여기를 밀어서|누르고 있으면)/.test(e.innerText||'')&&e.id!=='hud')e.style.visibility='hidden'});setInterval(T7,50);window.hold=()=>setInterval(()=>{P.hp=Math.max(P.hp,84);P.inv=1},60);
 document.querySelectorAll('#ms0,#ban,#ts,#arL,#pn').forEach(e=>e.style.visibility='hidden');const st=document.createElement('style');st.textContent='.tp7,#dns,#ar,#gs,.tut,#tut,[class*=tip]{display:none!important}';document.head.append(st)}"""
BATTLE="""()=>{clr();G.hl=null;if(HM)HM.visible=false;spot(13,4);hold();const A=ALIEN,S=A.shipMesh(),[sx,sz]=at2(6.1,.2);S.scale.setScalar(.8);S.position.set(sx,2.7,sz);S.rotation.y=.3;scene.add(S);ADD.push(S);
 const pool=A.poolM(5.2,A.AL.glow,.34);pool.position.set(sx,.2,sz);scene.add(pool);ADD.push(pool);
 /* 빛줄 세 개: 하나는 이미 끊김 */[[3.7,3.0],[4.6,-3.2],[1.2,-3.1]].forEach(([u,v],i)=>{const[x,z]=at2(u,v),y=gy(x,z),a=A.anchorM();a.position.set(x,y,z);a.scale.setScalar(1.15);scene.add(a);ADD.push(a);const g=A.poolM(1.5,A.AL.glow,.8);g.position.set(x,y+.05,z);scene.add(g);ADD.push(g);if(i<2){const r=A.ropeM([x,y+1,z],[sx+(x-sx)*.25,2.7,sz+(z-sz)*.25]);scene.add(r);ADD.push(r)}});
 for(const[k,u,v]of[['walk',2.9,-2.4],['walk',4.9,1.5],['walk',5.6,-1.2],['run',3.4,1.5],['run',5.4,-2.2],['crawl',2.7,-1.7],['crawl',5.2,.5],['brute',3.5,1.9],['walk',-3,2.2],['run',-2.6,-2.3]]){const[x,z]=at2(u,v),e=spawnZ(k,x,z);e.yaw=atan2(P.x-x,P.z-z);e.hp=4e3}
 const o=document.createElement('div');o.id='bs';o.style.cssText='top:112px;z-index:2';o.innerHTML='<span>등불배 · 빛줄을 끊으세요 <small>1 / 3</small></span><i><b style="width:67%;background:#3dffc4"></b></i>';document.querySelector('#ob').style.visibility='hidden';o.style.top='';document.querySelector('#hud').append(o);fireD=true;}"""
BOSS="""()=>{clr();for(const o of ADD)scene.remove(o);document.querySelectorAll('#bs')[1]?.remove();spot(11,3);hold();const A=ALIEN,[x,z]=at2(4.9,.1);BOSS.Colossus.n='달지기';BOSS.Colossus.sc=2.45;const e=spawnBoss('Colossus',x,z);e.yaw=atan2(P.x-x,P.z-z);e.hp=e.mx*.62;e.sp=0;
 for(const[k,u,v]of[['walk',4.2,-3],['run',3.2,2.6],['crawl',4.1,3.2],['run',8.5,-3.2],['walk',9.5,3.1]]){const[X,Z]=at2(u,v),w=spawnZ(k,X,Z);w.yaw=atan2(P.x-X,P.z-Z);w.hp=4e3}fireD=true}"""
DECO="""()=>{const A=ALIEN,[x,z]=[G.boss.x,G.boss.z];const g=A.poolM(5,A.AL.glow,.38);g.position.set(x,.2,z);scene.add(g);/* 위험한 자리는 지금 게임처럼 붉은 원 */const r=A.ringP(2.5,'#ff4a36',1.25);const q=at2(.9,1.5);r.position.set(q[0],gy(q[0],q[1])+.06,q[1]);scene.add(r);return[scene.children.includes(r),r.position.toArray(),P.x,P.y,P.z]}"""
SPR="""([n,cp,look,fov,w,h,turn])=>{const A=ALIEN,sc=new T.Scene,c=new T.PerspectiveCamera(fov,w/h,.1,200);c.position.set(...cp);c.lookAt(...look);sc.add(new T.HemisphereLight('#8f93c8','#2f8f7c',.75));const l=new T.DirectionalLight('#ffc59a',1.5);l.position.set(6,3,-2);sc.add(l);
 let o,par=null;if(n==='ship'){o=A.shipMesh();o.rotation.y=turn;sc.add(o)}else{clr();const[x,z]=[0,0];const e=n==='AL_Boss'?spawnBoss('Colossus',x,z):spawnZ({AL_Walk:'walk',AL_Run:'run',AL_Crawl:'crawl',AL_Brute:'brute'}[n],x,z);ac=[];e.y=0;e.yaw=turn;e.sc=1;e.an.play(n==='AL_Boss'?'ZombieIdle':e.an.a);e.an.w=1;e.an.pose();fk(hdOf(e.m));e.hit=0;writeRow(e);BT.needsUpdate=true;o=CM[n+'#0'];o.userData.r.array[0]=e.row;o.userData.r.needsUpdate=true;o.geometry.instanceCount=1;o.visible=true;par=o.parent;sc.add(o);freeR.push(e.row);G.boss=null}
 const rt=new T.WebGLRenderTarget(w,h,{type:T.FloatType,samples:4}),ca=ren.getClearAlpha(),cc=ren.getClearColor(new T.Color);ren.setClearColor(0,0);ren.setRenderTarget(rt);ren.clear();ren.render(sc,c);const d=new Float32Array(w*h*4);ren.readRenderTargetPixels(rt,0,0,w,h,d);ren.setRenderTarget(null);ren.setClearColor(cc,ca);if(par)par.add(o);
 const k=document.createElement('canvas');k.width=w;k.height=h;const x=k.getContext('2d'),I=x.createImageData(w,h),f=v=>{v*=.86;v=min(1,max(0,(v*(2.51*v+.03))/(v*(2.43*v+.59)+.14)));return Math.pow(v,1/2.2)*255};for(let y=0;y<h;y++)for(let X=0;X<w;X++){const i=((h-1-y)*w+X)*4,j=(y*w+X)*4,a=min(1,d[i+3]);for(let q=0;q<3;q++)I.data[j+q]=f(a>.01?d[i+q]/a:0);I.data[j+3]=a*255}x.putImageData(I,0,0);return k.toDataURL('image/webp',.9)}"""
TITLE="""([ship,walk,run,boss])=>{const L=document.querySelector('#lau'),d=document.createElement('div');d.style.cssText='position:absolute;inset:0;overflow:hidden;pointer-events:none';
 d.innerHTML=`<style>#lau .lg,#lau .lb{z-index:2}#lau .lc7{margin-top:6px}.q{position:absolute}</style>
 <i class="q" style="inset:0;background:linear-gradient(#2b2560 0,#3a3a7a 34%,#3c6f7a 52%,#0000 70%);mix-blend-mode:color;opacity:.85"></i>
 <i class="q" style="inset:0;background:radial-gradient(75% 24% at 56% 39%,#3dffc455,#0000 70%);mix-blend-mode:screen"></i>
 <i class="q" style="left:53%;top:352px;width:190px;height:290px;transform:translateX(-50%);clip-path:polygon(38% 0,62% 0,100% 100%,0 100%);background:linear-gradient(#7dffdc99,#3dffc42e 55%,#3dffc400);filter:blur(7px);mix-blend-mode:screen"></i>
 <img class="q" src="${ship}" style="width:372px;left:22px;top:206px;filter:drop-shadow(0 0 16px #3dffc466)">
 <i class="q" style="left:190px;right:0;top:556px;height:110px;background:radial-gradient(60% 50% at 62% 52%,#5d6d78ee,#4a586499 55%,#0000);"></i>
 <img class="q" src="${boss}" style="height:120px;left:257px;top:528px;filter:brightness(.62) saturate(.9);opacity:.93"><img class="q" src="${walk}" style="height:62px;left:236px;top:592px;filter:brightness(.55)"><img class="q" src="${run}" style="height:60px;left:330px;top:592px;filter:brightness(.55)">
 <i class="q" style="left:200px;right:0;top:618px;height:52px;background:linear-gradient(#0000,#46535dbb,#0000)"></i>
 <i class="q" style="inset:0;background:url(a/v6_launch.webp?v=as8b00f78a) 44% 100%/cover;clip-path:polygon(0 100%,0 590px,45px 560px,70px 540px,100px 512px,118px 505px,132px 492px,133px 455px,142px 440px,168px 434px,195px 440px,205px 458px,202px 478px,193px 494px,214px 508px,221px 524px,238px 543px,246px 580px,258px 630px,257px 700px,257px 100%)"></i></div>`;L.prepend(d);
 const t=document.querySelector('#lau .lc7');t.innerHTML='<span style="display:inline-block;background:#3dffc4;color:#10231d;font-weight:800;font-size:14px;letter-spacing:0;padding:3px 9px;border-radius:3px;margin-right:8px;text-shadow:none">시즌 1</span>하늘이 내려온 날'}"""
async def main():
  do=sys.argv[1:] or['battle','boss','title']
  async with async_playwright() as p:
    if 'battle' in do or 'boss' in do:
      b,g,f=await enter(p);await play(g,f)
      if 'battle' in do:
        await f.evaluate(BATTLE);await asyncio.sleep(3)
        for i in range(7):await g.screenshot(path=f'{H}_b{i}.png',timeout=90000);await asyncio.sleep(.4)
        print('면 수 [가까이,멀리]',await f.evaluate("JSON.stringify(Object.fromEntries(Object.entries(A.enemy.meta).filter(([k,v])=>v.l).map(([k,v])=>[k,v.l.map(q=>q.t)])))"))
      if 'boss' in do:
        await f.evaluate(BOSS);await asyncio.sleep(2);print(await f.evaluate(DECO));await asyncio.sleep(1)
        for i in range(7):await g.screenshot(path=f'{H}_s{i}.png',timeout=90000);await asyncio.sleep(.4)
      await f.evaluate("G.mode='ask'")
      for n,a in{'ship':['ship',[0,-4.4,9.5],[0,.55,0],32,900,620,.25],'walk':['AL_Walk',[0,1.1,5],[0,1,0],26,300,360,-.5],'run':['AL_Run',[0,1.1,5],[0,1,0],28,300,360,.5],'crawl':['AL_Crawl',[0,1.1,5],[0,.6,0],26,360,360,.5],'brute':['AL_Brute',[0,1.1,5],[0,1,0],28,360,360,.35],'boss':['AL_Boss',[0,1.1,6],[0,1.15,0],26,420,460,-.2]}.items():
        d=await f.evaluate(SPR,a);open(f'{H}spr_{n}.webp','wb').write(base64.b64decode(d.split(',')[1]))
      await b.close()
    if 'title' in do:
      b,g,f=await enter(p);u=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'{H}spr_{n}.webp','rb').read()).decode()
      await f.evaluate("localStorage.removeItem('aftergrid')");await f.evaluate(TITLE,[u(n) for n in('ship','walk','run','boss')]);await asyncio.sleep(1.5);await g.screenshot(path=H+'_t.png',timeout=90000);await b.close()
if __name__=='__main__':asyncio.run(main())
