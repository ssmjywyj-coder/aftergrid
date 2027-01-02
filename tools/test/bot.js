// 자동 이용자: 새로 시작해 탐색 → 상점·강화 → 탐색을 되풀이. 그리기는 건너뛰고 게임 시간만 빨리 돌림.
// 쓰는 법: OLD=바탕폴더 node tools/test/bot.js new|old 번호 [게임 속 분=32]
const{open}=require('./lib');const which=process.argv[2]||'new',seed=+process.argv[3]||1,MIN=+process.argv[4]||32;
const init=`{let a=${seed*7919};Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};const pn=performance.now.bind(performance);self.__sim=0;performance.now=()=>pn()+self.__sim*1000;self.open=()=>null}`;
(async()=>{const g=await open({which,seed:init});const{p,f,errs}=g;
await f.evaluate(()=>{self.__rr=ren.render;self.NOIN=1;/* 시험용 고른 수는 게임 난수와 따로 */let a=self.__sd=12345;self.R0=()=>{a=Math.imul(a,48271)%2147483647;return Math.abs(a)/2147483647}});
await f.evaluate(s=>{let a=s*104729%2147483647;self.R0=()=>(a=a*48271%2147483647)/2147483647},seed);
await f.evaluate(t=>find(t),['강남역','홍대입구','성수동','서면','해운대'][seed%5]);await p.waitForTimeout(2500);
const style={auto:seed%2,quick:seed%3>0?1:0,loot:.35+(seed%4)*.2,roll:seed%3*.03,strong:seed>6};
await f.evaluate(st=>{self.ST=st;sv.op.auto=st.auto;sv.op.quick=st.quick;sv.op.snd=0;sv.op.bgm=0;save();seen1();zoHide();$('lau').hidden=true;openUI('base');ren.render=()=>{};GLS.ok=1;
 self.nx=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]];
 self.way=(gx,gz)=>{/* 목표에서 나까지 거슬러 와서 다음 걸음을 정함 */let i=floor(gx+H),j=floor(gz+H);const F=(i,j)=>i<0||j<0||i>=FN||j>=FN?-1:flow[j*FN+i];if(F(i,j)<0){let b=1e9,bi=-1,bj=-1;for(let y=0;y<FN;y++)for(let x=0;x<FN;x++)if(flow[y*FN+x]>=0){const d=(x+.5-H-gx)**2+(y+.5-H-gz)**2;if(d<b){b=d;bi=x;bj=y}}if(bi<0)return null;i=bi;j=bj}let n=0;while(F(i,j)>3&&n++<99){let b=F(i,j),bi=i,bj=j;for(const[a,c]of nx.slice(0,4)){const v=F(i+a,j+c);if(v>=0&&v<b){b=v;bi=i+a;bj=j+c}}if(bi===i&&bj===j)break;i=bi;j=bj}return[i+.5-H,j+.5-H]};
 self.clickOne=(sel,bad)=>{const L=[...document.querySelectorAll(sel)].filter(b=>b.offsetWidth&&!b.disabled&&!(bad&&bad.test(b.textContent+(b.getAttribute('aria-label')||''))));if(!L.length)return null;const b=L[floor(R0()*L.length)];b.click();return b.textContent.slice(0,20)};
 /* n초 진행. 돌려주는 값: 상태 */
 self.go=sec=>{const dt=.04;let T=0;while(T<sec){if(G.mode==='play'){if(!(self.bt>G.t)){self.bt=G.t+.2;brain()}}else if(G.mode!=='play')return G.mode;frame(dt,G.t+T);self.__sim+=dt;T+=dt;if(!(P.hp===P.hp)||!(P.x===P.x))throw Error('숫자 깨짐');if(G.t>420){fireD=false;finish(false,true);return'quit'}}return G.mode};
 self.brain=()=>{/* 7번부터는 잘 안 쓰러지는 이용자: 보스·긴 진행까지 보려고 체력을 채워 줌 */if(ST.strong&&P.hp<P.mx*.6&&!P.fall)P.hp=P.mx;if(HV||P.fall)return void(fireD=!!HV);const e=ac.reduce((m,e)=>{const d=hypot(e.x-P.x,e.z-P.z);return d<m[1]?[e,d]:m},[null,1e9]);fireD=!ST.auto&&e[1]<7&&!P.act;if(P.hp<P.mx*.45&&P.heal<=0&&R0()<.5)heal();if(e[1]<2&&R0()<.12+ST.roll)roll();if(e[1]<6&&ac.length>6&&R0()<.05)throwIt();if(P.act)return;const l=nearL();if(l&&!l.st&&(e[1]>3||ST.strong||R0()<.05)&&R0()<.6){goTo=null;return interact()}if(l&&l.st&&R0()<ST.loot*.08){goTo=null;return interact()}if(R0()<.004)swap();
  let g=G.back?[home.position.x,home.position.z]:goalPos();if(G.t<(self.wan||0)&&self.wp)g=wp;else if(!G.back&&R0()<.006){wp=[P.x+(R0()-.5)*26,P.z+(R0()-.5)*26];wan=G.t+6}
  if(g){const q=way(g[0],g[1]);if(q)goTo={x:q[0],z:q[1],t:0,d:hypot(q[0]-P.x,q[1]-P.z)}}
  /* 제자리 확인 */const k=self.pos||(self.pos=[P.x,P.z,G.t,G.kills,W.M.ox]);if(hypot(P.x-k[0],P.z-k[1])>1.5||G.kills!==k[3]||W.M.ox!==k[4]||G.t<k[2])self.pos=[P.x,P.z,G.t,G.kills,W.M.ox];else if(G.t-k[2]>12){self.stuck=(self.stuck||0)+1;self.pos=null;wp=[P.x+(R0()-.5)*20,P.z+(R0()-.5)*20];wan=G.t+5;if(G.rin&&R0()<.5)roll()}};self.wp=null;self.wan=0},style);
let self_last='';let sim=0,runs=[],err=null,clicks=0;try{while(sim<MIN*60){
 const r0=await f.evaluate(()=>{fireD=false;self.bt=self.wan=0;self.pos=null;self.stuck=0;const M=missions(),o=M.map((m,i)=>i).filter(i=>!M[i].lk);selM=o[floor(R0()*o.length)];/* 보스가 열리면 그쪽을 먼저 */const b=o.find(i=>M[i].k==='boss');if(b!==undefined&&R0()<.8)selM=b;self.__b=JSON.parse(JSON.stringify(sv.res));openUI('base');start();closeM&&0;return{k:missions()[selM]&&missions()[selM].k}});
 if(!await f.evaluate(()=>!!G&&G.mode!=='over'))await p.waitForTimeout(900);let m,n=0,last='';
 while(n++<400){m=await f.evaluate(()=>go(15));if(m==='play')continue;if(m==='over'||m==='quit')break;await f.evaluate(()=>{self.__sim+=1});
  const c=await f.evaluate(md=>{if(md==='pick')return clickOne('#pk button');const s='#md button,#mo button,.mo button,[role=dialog] button';let t=clickOne(s,/포기|기지로|거점으로|지도|광고/);if(!t&&G.mode!=='play'){t=clickOne('button',/포기|기지로|거점으로|지도|광고/)}return t},m);clicks++;last=self_last=m+'>'+c;await p.waitForTimeout(25)}
 if(n>=400)throw Error('끝나지 않음: '+m+' / '+last);
 await p.waitForTimeout(650);const r=await f.evaluate(()=>{const d={};for(const k in sv.res)d[k]=sv.res[k]-(__b[k]||0);const x={t:Math.round(G?G.t:0),kills:G?G.kills:0,win:!!(G&&G.back),d,stuck:self.stuck,neg:Object.values(sv.res).concat(Object.values(sv.st)).some(v=>v<0||v!==v),prog:{...sv.prog}};return x});r.k=r0.k;sim+=r.t;runs.push(r);if(r.neg)throw Error('재화가 음수');
 /* 기지 화면에서 아무 단추나 누름: 상점, 강화, 제작, 장비, 수첩 */
 for(const t of['shop','gear','base','map'])for(let i=0;i<6;i++){const c=await f.evaluate(([t,i])=>{if(!i)openUI(t);const bad=/위치|약관|개인정보|문의|광고|Language|출발|지키러|검색|동네|지역|다시 도전|타이틀/;return clickOne('#md button,#mo button,.mo button',bad)||clickOne('#ui button',bad)},[t,i]);clicks++;self_last=t+'>'+c;await p.waitForTimeout(15);if(await f.evaluate(()=>!!G&&G.mode==='play'))break}
 await f.evaluate(()=>{try{closeM()}catch(e){}});
}}catch(e){err=e.message.slice(0,400)+' 마지막 누름: '+self_last}
const fin=await f.evaluate(()=>({res:sv.res,prog:sv.prog,pass:sv.pass.xp,saved:!!localStorage.length})).catch(()=>null);
const sum=k=>runs.reduce((a,r)=>a+(r.d[k]||0),0);
console.log(JSON.stringify({which,seed,min:+(sim/60).toFixed(1),runs:runs.length,win:runs.filter(r=>r.win).length,kills:runs.reduce((a,r)=>a+r.kills,0),scrap:sum('scrap'),parts:sum('parts'),fabric:sum('fabric'),token:sum('token'),boss:fin&&fin.prog.boss,pass:fin&&fin.pass,stuck:runs.reduce((a,r)=>a+r.stuck,0),clicks,err,errs}));await g.close()})().catch(e=>{console.log(JSON.stringify({which,seed,err:'시험 실패 '+e.message.slice(0,500)}));process.exit(1)});
