// 새 이용자 자동 시험: node tools/test/play.js <폴더> [횟수=12] [포트]
// 3D 그리기만 건너뛰고 게임 계산·화면·저장은 그대로 빠르게 돌림. 시험마다 언어·화면 크기·고르는 것이 다름
const h=require('./h.js');const dir=process.argv[2]||require('path').join(__dirname,'../..'),N=+(process.argv[3]||12),port=+(process.argv[4]||8300);
const LG=['ko','en','ja','zh','tw'],VP=[{width:390,height:844},{width:360,height:640},{width:430,height:932}];
const BOT=()=>{let s=self.__seed>>>0;Math.random=()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const SIM=async(min)=>{const d=__d,R=d.ren;self.__hold=1;GLS.ok=1;if(!R.__s){R.__s=R.render;R.render=()=>{}}const st=self.__st||(self.__st={run:0,win:0,min:0,kill:0,pick:0,rev:0,stuck:0,slow:0});
 const click=e=>{e&&e.click()};const sl=ms=>new Promise(r=>setTimeout(r,ms));
 try{closeM()}catch(e){}selM=Math.floor(Math.random()*missions().length);if(missions()[selM].lk)selM=0;sv.op.auto=Math.random()<.8;start();for(let i=0;i<12&&!(G&&G.mode==='play');i++){await sl(250);const o=document.elementFromPoint(innerWidth/2,innerHeight*.9);o&&o.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))&&o.click()}
 if(!G)return'시작 안 됨';const t0=G.t,limit=min*60;let T=performance.now()/1000,lx=P.x,lz=P.z,lt=0,wx=0,wz=0,wt=0,guard=0,ia=0;const g0=G,ms={};
 while(G===g0&&G.mode!=='over'&&guard++<limit*20/40+1500){const w0=performance.now();for(let k=0;k<40;k++){if(!G||G.mode!=='play')break;const g=G;
   if(k%8===0){let n=null,nd=1e9;for(const e of ac){if(e.dead)continue;const q=Math.hypot(e.x-P.x,e.z-P.z);if(q<nd){nd=q;n=e}}fireD=!sv.op.auto&&nd<9;if(nd<2&&P.st>30&&Math.random()<.25)roll();if(nd<7&&Math.random()<.02)throwIt();if(P.hp<55)heal();/* 오래 진행된 상태를 보려고 가끔 체력을 채워 줌 */if(P.hp<22&&Math.random()<.93){P.hp=70;P.inf=0}
     if(!document.getElementById('ia').hidden&&!P.act&&G.t>ia){ia=G.t+1.2;/* 같은 작업대를 끝없이 여닫지 않게 잠깐 쉼 */interact()}if(G.gas&&!maskOn())putMask();let o=goalPos();if(G.back||!o)o=[home.position.x,home.position.z];
     if(G.t-lt>9){if(Math.hypot(P.x-lx,P.z-lz)<1.5&&!HV){st.stuck++;wt=G.t+2.5;wx=Math.random()*2-1;wz=Math.random()*2-1;if(Math.random()<.5){for(let a=0;a<14;a++){const x=o[0]+(Math.random()-.5)*a*.5,z=o[1]+(Math.random()-.5)*a*.5;if(flowAt(x,z)>=0){P.x=x;P.z=z;break}}}}lx=P.x;lz=P.z;lt=G.t}
     let vx=o[0]-P.x,vz=o[1]-P.z;if(G.t<wt){vx=wx;vz=wz}const q=Math.hypot(vx,vz)||1;vx/=q;vz/=q;const f=[Math.sin(yaw),Math.cos(yaw)];inp.y=vx*f[0]+vz*f[1];inp.x=-vx*f[1]+vz*f[0];if(G.t-t0>limit){finish(Math.random()<.5,false);break}}
   T+=.05;frame(.05,T);pump()}
  const dt=performance.now()-w0;if(dt>4000)st.slow++;if(G&&G.mode==='pick'){st.pick++;await sl(720);const b=[...document.querySelectorAll('#pk button')].filter(x=>x.offsetParent);click(b[Math.floor(Math.random()*b.length)]);await sl(20)}
  if(G&&G.mode==='ask'){const b=[...document.querySelectorAll('#md button,#mb button')].filter(x=>x.offsetParent);click(b[Math.floor(Math.random()*b.length)]);st.rev++;await sl(20)}
  if(G&&(G.mode!=='play'&&G.mode!=='pick'&&G.mode!=='ask'&&G.mode!=='over')){const b=[...document.querySelectorAll('#md button,#mb button')].filter(x=>x.offsetParent&&!/가방|기지|base|gear/i.test(x.textContent));click(b[b.length-1]);const u=document.getElementById('gue');u&&u.offsetParent&&u.click();await sl(20);try{closeM()}catch(e){}if(G.mode!=='play')G.mode='play'}
  await sl(0)}
 st.run++;st.min+=(g0.t-t0)/60;st.kill+=g0.kills;if(G===g0&&G.mode!=='over')return'끝나지 않음 '+JSON.stringify({ms,m:G.mode,t:+(G.t-t0).toFixed(1),hs:G.hs,safe:!!G.safe,HV:!!HV,fall:P.fall,guard,act:!!P.act,hd:!!G.hd,hl:G.hl,x:P.x,hp:P.hp,ui:UIfull});inp.x=inp.y=0;fireD=false;await sl(900);
 // 결과창과 메뉴에서 아무 단추나 눌러 봄 (새 창·언어·새로고침은 빼고)
 self.open=()=>null;for(let i=0;i<45;i++){const b=[...document.querySelectorAll('button')].filter(x=>{const r=x.getBoundingClientRect();return x.offsetParent&&r.top<innerHeight&&r.bottom>0&&!/다시 확인|위치 점검/.test(x.textContent)&&x.id!=='l4'});if(!b.length)break;const e=b[Math.floor(Math.random()*b.length)];click(e);await sl(15);if(G&&G.mode==='play'&&!UIfull){finish(false,true);await sl(500)}}
 try{closeM()}catch(e){}if(G&&G.mode!=='over')finish(false,true);await sl(300);try{closeM()}catch(e){}G=null;hubLeave();openUI('base');
 // 살 수 있으면 사고 튜닝
 return''};
(async()=>{const s=await h.serve(dir,port);let bad=0;const all=[];for(let n=+(process.env.FROM||1);n<=N;n++){const lang=LG[n%5],vp=VP[n%3],long=n%3===0;const{b,p,f,err,c}=await h.open(port,{q:'?lang='+lang,vp});/* 위치 점검 쪽으로 넘어가지 않게, 바탕을 돌릴 때 순위 서버로 아무것도 안 나가게 */await c.route(/check\.html/,r=>r.fulfill({status:204}));await c.route(/supabase\.co/,r=>r.fulfill({json:[],headers:{'access-control-allow-origin':'*'}}));const ev=(g,a)=>f.evaluate(g,a);const t=Date.now();let note='';
 await f.waitForFunction(()=>window.__t3,null,{timeout:120000});await ev(s=>{self.__seed=s},n*7919);await ev(BOT);await ev(()=>{document.getElementById('l1').click()});await ev(()=>__d.find('시험동'));await ev(()=>{const z=document.getElementById('z1');zoneDraw();z&&z.click();document.getElementById('z1')&&document.getElementById('z1').click()});await p.waitForTimeout(400);
 const runs=long?9:3,each=long?4.5:3;for(let r=0;r<runs;r++){const e=await ev(SIM,each).catch(e=>'예외 '+e.message.slice(0,300));if(e){note+=e+'; ';bad++}}
 const st=await ev(()=>({...self.__st,scrap:sv.res.scrap,runs:sv.prog.runs,kills:sv.prog.kills,save:localStorage.getItem(Object.keys(localStorage).find(k=>/"prog"/.test(localStorage.getItem(k)||'')))?.length}));
 // 저장 뒤 다시 열기
 const a=await ev(()=>{save();return JSON.stringify([sv.res,sv.prog,sv.gear,sv.wp])});await p.reload();const g=await(await p.waitForSelector('#f')).contentFrame();await g.waitForFunction(()=>window.__t3,null,{timeout:120000});const a2=await g.evaluate(()=>JSON.stringify([sv.res,sv.prog,sv.gear,sv.wp]));if(a!==a2){bad++;note+='다시 열었더니 기록이 다름; '}
 const er=err.filter(x=>!/fonts\.googleapis|ERR_TUNNEL|RF http:\/\/127/.test(x));if(er.length){bad+=er.length;note+=er.slice(0,3).join(' | ')}all.push(st);console.log(`${n}번 ${lang} ${vp.width}x${vp.height} 출동 ${st.run}회 ${st.min.toFixed(1)}분 정지 ${st.kill} 능력 ${st.pick} 부활창 ${st.rev} 나사 ${st.scrap} ${((Date.now()-t)/1000).toFixed(0)}초 ${note||'오류 0'}`);await b.close()}
 const S=k=>all.reduce((q,x)=>q+x[k],0);console.log(`합계 ${N}번, 출동 ${S('run')}회, 게임 시간 ${S('min').toFixed(0)}분, 1분당 정지 ${(S('kill')/S('min')).toFixed(1)}, 출동당 나사 ${(S('scrap')/S('run')).toFixed(0)}, 문제 ${bad}건`);s.close()})().catch(e=>{console.error(e);process.exit(1)});
