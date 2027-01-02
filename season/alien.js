'use strict';
/* LAST HOOD 시즌 1 시안 코드: 외계인 4종 + 보스 + 등불배.
   게임(index.html)에는 아직 연결하지 않았어요. season/shot.py가 시안을 찍을 때만 게임 뒤에 덧붙여요.
   방식: 도형을 뼈(22본)에 하나씩 묶어서 지금 게임의 동작과 그리기(종류마다 한 번)를 그대로 써요. */
const ALIEN=(()=>{/* 게임 안 이름과 겹치지 않게 안에 가둠 */
const AL={shell:'#a9b8ab',shade:'#58766f',ink:'#15161f',dusk:'#3b3a5c',glow:'#3dffc4',gold:'#9a7434'};
const AP=2.7305833,eu=new T.Euler,qt=new T.Quaternion;
/* 도형 모으기: add(뼈, 도형, 색, [x,y,z], [회전], [크기], 빛) — 좌표는 서 있는 자세 기준(m) */
class Kit{constructor(){this.p=[];this.n=[];this.c=[];this.b=[]}
  add(bn,g0,col,pos=[0,0,0],rot=[0,0,0],scl=[1,1,1],glow=0){const g=g0.index?g0.toNonIndexed():g0.clone();g.applyMatrix4(new T.Matrix4().compose(new T.Vector3(...pos),qt.setFromEuler(eu.set(...rot)),new T.Vector3(...scl)));const P=g.attributes.position.array,N=g.attributes.normal.array,k=kc(col),b=BI[bn];
    for(let i=0;i<P.length;i+=3){this.p.push(P[i]/AP,P[i+1]/AP,P[i+2]/AP);this.n.push(N[i],N[i+1],N[i+2]);this.c.push(k[0],k[1],k[2],255);this.b.push(b,b,0,glow?6:3)}return this}
  both(f){f('L',1);f('R',-1);return this}}
const sph=(a=14,b=10)=>new T.SphereGeometry(1,a,b),con=(r0,r1,h,n=10)=>new T.CylinderGeometry(r0,r1,h,n),tor=(r,t,a=6.2832,n=22)=>new T.TorusGeometry(r,t,6,n,a),lat=(L,n=14)=>new T.LatheGeometry([...L].reverse().map(q=>new T.Vector2(...q)),n);
/* 두 점을 잇는 막대 */
const limb=(K,bn,a,b,r0,r1,col,n=9)=>{const A0=new T.Vector3(...a),B0=new T.Vector3(...b),d=B0.clone().sub(A0),l=d.length(),e=new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,-1,0),d.normalize()));K.add(bn,con(r0,r1,l,n),col,A0.add(B0).multiplyScalar(.5).toArray(),[e.x,e.y,e.z])};
const hdMod=f=>{const h=HD.map(v=>[...v]);f(h,n=>BI[n]);return h};
const shift=(h,ns,dx,dy,dz=0)=>{for(const n of ns){const v=h[BI[n]];v[0]+=dx;v[1]+=dy;v[2]+=dz}};

/* 1 조약이(걷기): 매끈한 조약돌 머리, 세로로 난 빛 한 줄, 종 모양 팔 */
function aWalk(h){const K=new Kit,J=n=>h[BI[n]];
  K.add('Head',sph(18,14),AL.shell,[0,1.73,.07],[.3,0,0],[.135,.215,.15]).add('Head',new T.BoxGeometry(.02,.2,.03),AL.glow,[0,1.715,.215],[.3,0,0],[1,1,1],1).add('Neck',tor(.075,.014),AL.glow,[0,1.5,0],[PI/2,0,0],[1,1,1],1);
  K.add('Chest',lat([[.0,.27],[.10,.255],[.21,.20],[.235,.10],[.17,-.02],[.10,-.10]],16),AL.shell,[0,1.2,0],[0,0,0],[1,1,.68]).add('Chest',sph(10,8),AL.glow,[0,1.3,.135],[0,0,0],[.035,.05,.03],1);
  K.add('Spine',con(.085,.07,.2),AL.ink,[0,1.06,0]).add('Hips',lat([[.09,.1],[.17,.04],[.19,-.06],[.13,-.17]],14),AL.shade,[0,.93,0],[0,0,0],[1,1,.8]);
  K.both((s,k)=>{const U0=J('UpperArm_'+s),F=J('Forearm_'+s),H0=J('Hand_'+s),T0=J('Thigh_'+s),S0=J('Shin_'+s),O=J('Foot_'+s);
    K.add('UpperArm_'+s,sph(10,8),AL.shell,U0,[0,0,k*.4],[.085,.1,.09]);limb(K,'UpperArm_'+s,U0,F,.045,.035,AL.ink);limb(K,'Forearm_'+s,F,H0,.045,.1,AL.shell,12);K.add('Forearm_'+s,tor(.088,.012),AL.glow,H0,[PI/2,k*.3,0],[1,1,1],1);
    for(const a of[-.045,0,.045])limb(K,'Hand_'+s,[H0[0]+a*.7,H0[1],H0[2]+.01],[H0[0]+a*1.3+k*.02,H0[1]-.17,H0[2]+.05],.02,.004,AL.ink,6);
    limb(K,'Thigh_'+s,T0,S0,.085,.05,AL.ink);K.add('Shin_'+s,sph(10,8),AL.shell,[S0[0],S0[1]+.01,.03],[0,0,0],[.062,.085,.062]);limb(K,'Shin_'+s,S0,O,.05,.075,AL.shell,10);K.add('Foot_'+s,sph(10,6),AL.shade,[O[0],.06,.06],[0,0,0],[.075,.055,.14])});return K}
/* 2 바늘이(달리기): 뒤로 길게 누운 초승달 머리, 팔에 달린 얇은 날개판, 긴 다리 */
function aRun(h){const K=new Kit,J=n=>h[BI[n]];
  const hy=J('Head')[1];K.add('Head',con(.115,.012,.62,12),AL.shell,[0,hy+.16,-.19],[-1.02,0,0],[.72,1,1]).add('Head',sph(14,10),AL.shell,[0,hy+.02,.06],[.3,0,0],[.084,.1,.13]).add('Head',tor(.06,.013,PI,12),AL.glow,[0,hy+.02,.165],[0,0,PI],[.8,1.1,1],1);
  K.add('Chest',lat([[.02,.24],[.12,.18],[.155,.06],[.08,-.14]],12),AL.shade,[0,J('Chest')[1]-.02,0],[0,0,0],[1,1,.8]);for(let i=0;i<4;i++)K.add(i>1?'Chest':'Spine',con(.0,.05,.17,5),AL.glow,[0,J('Spine')[1]+.0+i*.105,-.14],[-2.1,0,0],[.5,1,1],1);
  K.add('Spine',con(.06,.05,.24),AL.ink,[0,J('Spine')[1]+.02,0]).add('Hips',sph(12,8),AL.shell,[0,J('Hips')[1],0],[0,0,0],[.13,.1,.1]);
  K.both((s,k)=>{const U0=J('UpperArm_'+s),F=J('Forearm_'+s),H0=J('Hand_'+s),T0=J('Thigh_'+s),S0=J('Shin_'+s),O=J('Foot_'+s);
    K.add('UpperArm_'+s,sph(10,8),AL.shell,U0,[0,0,k*.5],[.06,.085,.065]);limb(K,'UpperArm_'+s,U0,F,.032,.026,AL.ink);limb(K,'Forearm_'+s,F,H0,.034,.02,AL.ink);K.add('Forearm_'+s,con(.13,.01,.52,3),AL.shell,[(F[0]+H0[0])/2+k*.05,(F[1]+H0[1])/2-.02,-.04],[0,k*.6,-k*.27],[.22,1,1]);limb(K,'Hand_'+s,H0,[H0[0]+k*.05,H0[1]-.24,H0[2]+.03],.022,.002,AL.glow,5);
    limb(K,'Thigh_'+s,T0,S0,.07,.035,AL.shell);limb(K,'Shin_'+s,S0,O,.045,.02,AL.ink);K.add('Shin_'+s,con(.065,.012,.34,8),AL.shell,[S0[0],S0[1]-.13,.03]);K.add('Foot_'+s,con(.0,.05,.26,6),AL.shade,[O[0],.05,.09],[PI/2,0,0],[1,1,.7])});return K}
/* 3 납작이(기기): 등에 얹은 넓은 사발 껍데기와 빛 점 여섯 개 */
function aCrawl(h){const K=new Kit,J=n=>h[BI[n]];
  const dome=new T.SphereGeometry(1,20,8,0,6.2832,0,PI*.52);K.add('Chest',dome,AL.shell,[0,1.16,-.02],[-PI/2,0,0],[.40,.27,.52]).add('Chest',tor(.40,.022,6.2832,28),AL.gold,[0,1.16,-.03],[0,0,0],[1,1.3,1]).add('Chest',sph(12,8),AL.ink,[0,1.16,.02],[0,0,0],[.3,.42,.1]);
  for(let i=0;i<6;i++){const a=i/6*2*PI+.52;K.add('Chest',sph(8,6),AL.glow,[sin(a)*.235,1.16+cos(a)*.31,-.215],[0,0,0],[.04,.05,.035],1)}
  K.add('Head',sph(12,10),AL.shade,[0,1.64,.05],[0,0,0],[.12,.12,.13]).add('Head',new T.BoxGeometry(.15,.022,.03),AL.glow,[0,1.69,.155],[0,0,0],[1,1,1],1);K.add('Hips',sph(10,8),AL.ink,[0,.93,0],[0,0,0],[.14,.13,.1]);
  K.both((s,k)=>{const U0=J('UpperArm_'+s),F=J('Forearm_'+s),H0=J('Hand_'+s),T0=J('Thigh_'+s),S0=J('Shin_'+s),O=J('Foot_'+s);
    limb(K,'UpperArm_'+s,U0,F,.055,.04,AL.ink);K.add('Forearm_'+s,sph(10,8),AL.shell,F,[0,0,0],[.07,.08,.07]);limb(K,'Forearm_'+s,F,H0,.045,.03,AL.shell);limb(K,'Hand_'+s,H0,[H0[0]+k*.03,H0[1]-.2,H0[2]+.04],.045,.005,AL.shade,6);limb(K,'Thigh_'+s,T0,S0,.07,.045,AL.ink);K.add('Shin_'+s,sph(10,8),AL.shell,S0,[0,0,0],[.07,.08,.07]);limb(K,'Shin_'+s,S0,O,.045,.02,AL.shell)});return K}
/* 4 바위등(덩치): 돌담처럼 쌓인 어깨, 파묻힌 머리, 가슴의 빛 고리 */
function aBrute(h){const K=new Kit,J=n=>h[BI[n]];
  K.add('Chest',sph(16,12),AL.shade,[0,1.33,-.03],[0,0,0],[.36,.32,.27]).add('Chest',sph(12,9),AL.shell,[0,1.6,-.14],[.3,.4,0],[.3,.2,.24]).add('Chest',sph(10,8),AL.shell,[.17,1.52,-.2],[0,0,.5],[.2,.2,.2]).add('Chest',sph(10,8),AL.shade,[-.18,1.47,-.22],[0,0,-.4],[.19,.21,.17]);
  K.add('Chest',tor(.135,.03),AL.glow,[0,1.33,.235],[-.12,0,0],[1,1,1],1).add('Chest',sph(12,8),AL.ink,[0,1.33,.2],[0,0,0],[.12,.12,.07]);
  K.add('Head',sph(12,10),AL.shell,[0,1.6,.14],[.2,0,0],[.11,.12,.13]).add('Head',new T.BoxGeometry(.018,.11,.03),AL.glow,[0,1.6,.262],[.1,0,0],[1,1,1],1);K.add('Spine',con(.25,.2,.2,12),AL.ink,[0,1.07,0]).add('Hips',sph(12,9),AL.shade,[0,.92,0],[0,0,0],[.25,.16,.2]);
  K.both((s,k)=>{const U0=J('UpperArm_'+s),F=J('Forearm_'+s),H0=J('Hand_'+s),T0=J('Thigh_'+s),S0=J('Shin_'+s),O=J('Foot_'+s);
    K.add('UpperArm_'+s,sph(14,10),AL.shell,[U0[0]+k*.03,U0[1]+.03,0],[0,0,k*.3],[.19,.2,.2]);limb(K,'UpperArm_'+s,U0,F,.1,.085,AL.ink);limb(K,'Forearm_'+s,F,H0,.1,.17,AL.shell,12);K.add('Forearm_'+s,tor(.165,.018),AL.gold,[H0[0],H0[1]+.02,H0[2]],[PI/2,0,0]);K.add('Hand_'+s,sph(12,9),AL.shade,[H0[0]+k*.01,H0[1]-.1,H0[2]+.01],[0,0,0],[.15,.14,.16]);
    limb(K,'Thigh_'+s,T0,S0,.14,.1,AL.ink,10);limb(K,'Shin_'+s,S0,O,.12,.15,AL.shell,12);K.add('Foot_'+s,sph(10,7),AL.shade,[O[0],.07,.06],[0,0,0],[.15,.08,.2])});return K}
/* 보스 달지기: 등 뒤에 반달 모양으로 펼친 일곱 꽃판, 가슴의 등불, 종처럼 큰 손 */
function aBoss(h){const K=new Kit,J=n=>h[BI[n]];
  K.add('Head',sph(18,14),AL.shell,[0,1.72,.03],[.1,0,0],[.105,.18,.12]).add('Head',new T.BoxGeometry(.015,.16,.03),AL.glow,[0,1.72,.137],[.08,0,0],[1,1,1],1).add('Head',con(.0,.045,.2,6),AL.gold,[0,1.95,.0],[-.25,0,0]);
  for(let i=0;i<7;i++){const a=(i-3)*.43,q=.60+(.07*(3-abs(i-3)));K.add('Chest',sph(10,8),i%2?AL.shade:AL.shell,[sin(a)*q,1.48+cos(a)*q,-.25],[-.12,0,-a],[.115,.30,.035]).add('Chest',sph(8,6),AL.glow,[sin(a)*(q+.1),1.48+cos(a)*(q+.1),-.205],[0,0,-a],[.03,.095,.02],1)}
  K.add('Chest',tor(.33,.022,PI*1.15,26),AL.gold,[0,1.48,-.22],[0,0,-.24]);
  K.add('Chest',lat([[.02,.26],[.17,.22],[.27,.10],[.23,-.05],[.12,-.17]],18),AL.shell,[0,1.27,0],[0,0,0],[1,1,.74]).add('Chest',sph(14,10),AL.glow,[0,1.29,.16],[0,0,0],[.085,.11,.06],1).add('Chest',tor(.115,.018),AL.gold,[0,1.29,.18],[-.05,0,0],[1,1.2,1]);
  K.add('Spine',con(.1,.13,.22,12),AL.ink,[0,1.05,0]);for(let i=0;i<8;i++){const a=i/8*2*PI;K.add('Hips',sph(8,8),i%2?AL.shell:AL.shade,[sin(a)*.19,.78,cos(a)*.17],[cos(a)*-.22,0,sin(a)*.22],[.085,.25,.05])}K.add('Hips',tor(.17,.022),AL.gold,[0,.98,0],[PI/2,0,0]);
  K.both((s,k)=>{const U0=J('UpperArm_'+s),F=J('Forearm_'+s),H0=J('Hand_'+s),T0=J('Thigh_'+s),S0=J('Shin_'+s),O=J('Foot_'+s);
    K.add('UpperArm_'+s,sph(14,10),AL.shell,[U0[0]+k*.03,U0[1]+.04,0],[0,0,k*.7],[.1,.17,.13]);limb(K,'UpperArm_'+s,U0,F,.055,.045,AL.ink);limb(K,'Forearm_'+s,F,H0,.05,.13,AL.shell,14);K.add('Forearm_'+s,tor(.125,.016),AL.gold,H0,[PI/2,k*.25,0]).add('Hand_'+s,sph(10,8),AL.glow,[H0[0],H0[1]-.02,H0[2]],[0,0,0],[.075,.08,.075],1);
    for(let i=0;i<4;i++){const a=i/4*2*PI+.4;limb(K,'Hand_'+s,[H0[0]+sin(a)*.1,H0[1],H0[2]+cos(a)*.1],[H0[0]+sin(a)*.07,H0[1]-.25,H0[2]+cos(a)*.07],.025,.004,AL.ink,6)}
    limb(K,'Thigh_'+s,T0,S0,.1,.06,AL.ink);limb(K,'Shin_'+s,S0,O,.06,.1,AL.shell,12);K.add('Foot_'+s,sph(10,7),AL.shade,[O[0],.06,.06],[0,0,0],[.1,.06,.17])});return K}

/* 재질: 지금 캐릭터 재질을 그대로 쓰되, 얼룩 대신 매끈한 도자기 결 + 빛나는 곳 */
function alMat(hd){const H1={value:hd.map(v=>new T.Vector3(...v))},m=skinMat(),d=skinDepth().clone();d.onBeforeCompile=skinDepth().onBeforeCompile;for(const q of[m,d]){const f=q.onBeforeCompile;q.onBeforeCompile=s=>{f(s);s.uniforms.uH=H1;if(q===m){s.uniforms.uT=U.time;
    s.fragmentShader='uniform float uT;\n'+s.fragmentShader.replace('diffuseColor.rgb*=c*.74;',`c=vC.rgb*vC.rgb;if(K<6){/* 도자기 실금 + 아래로 갈수록 그을음 */float cr=abs(sin(13.*vR.x+2.1*sin(9.*vR.y+5.*vR.z))*sin(11.*vR.y+2.3*sin(10.*vR.x-7.*vR.z)+4.*vR.z));c*=mix(.30,1.,smoothstep(.015,.07,cr));c*=mix(.42,1.,smoothstep(.1,1.35,vR.y+(d-.5)*.5));c=mix(c,vec3(.035,.036,.045),smoothstep(.50,.70,gb)*.75);c*=.55+d*.75;}diffuseColor.rgb=c*.9;`).replace('outgoingLight=mix(outgoingLight,vec3(.95,.34,.22),vHit*.16);','outgoingLight+=rim*vec3(.03,.13,.14);if(K>5)outgoingLight=c*(1.9+.35*sin(uT*3.+vR.y*5.));outgoingLight=mix(outgoingLight,vec3(1.,.95,.8),vHit*.10);')}}}
  m.customProgramCacheKey=()=>'alien';d.customProgramCacheKey=()=>'endep';return[m,d]}
const AMD={AL_Walk:[aWalk,1.78],AL_Run:[aRun,1.86],AL_Crawl:[aCrawl,1.75],AL_Brute:[aBrute,2.25],AL_Boss:[aBoss,1.75]};
function alMake(n,hd){const K=AMD[n][0](hd),[m,d]=alMat(hd),g=new T.InstancedBufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(K.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(K.n,3));g.setAttribute('cC',new T.BufferAttribute(new Uint8Array(K.c),4,true));g.setAttribute('bone',new T.BufferAttribute(new Uint8Array(K.b),4,true));
  const r=new T.InstancedBufferAttribute(new Float32Array(ROWS),1);r.setUsage(T.DynamicDrawUsage);g.setAttribute('row',r);g.instanceCount=0;const o=new T.Mesh(g,m);o.frustumCulled=false;o.castShadow=o.receiveShadow=true;o.customDepthMaterial=d;o.userData={n:0,r};scene.add(o);/* 가까이·멀리 모두 같은 모양 */CM[n+'#0']=o;Object.defineProperty(CM,n+'#1',{value:o});A.enemy.meta[n]={hd,h:AMD[n][1],a:'h',al:1};o.userData.tri=K.p.length/9;return o}

/* 도자기 실금 재질(배·닻) */
const crackM=()=>{const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.5,metalness:.05});m.onBeforeCompile=s=>{s.vertexShader='varying vec3 vQ;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvQ=position;');s.fragmentShader='varying vec3 vQ;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 float cr=abs(sin(5.*vQ.x+2.1*sin(4.*vQ.y+3.*vQ.z))*sin(5.*vQ.z+2.3*sin(4.*vQ.x-3.*vQ.y)+2.*vQ.y));diffuseColor.rgb*=mix(.35,1.,smoothstep(.01,.06,cr))*(.72+.28*sin(vQ.x*2.3+sin(vQ.z*3.1)*1.7+vQ.y*1.9));`)};m.customProgramCacheKey=()=>'crack';return m};
/* 등불배: 꽃봉오리를 엎어 놓은 모양. 길 위 세 곳에 빛줄을 내림 */
function shipMesh(){const g=new Geo0,S=new T.Group;g.add(lat([[.0,1.5],[.5,1.42],[1.15,.95],[1.35,.3],[1.05,-.35],[.7,-.5]],28),AL.shell);g.add(tor(1.33,.07,6.2832,40),AL.gold,[0,.3,0],[PI/2,0,0]);g.add(tor(.66,.06,6.2832,30),AL.gold,[0,1.36,0],[PI/2,0,0]);g.add(lat([[.0,2.3],[.07,2.2],[.1,1.9],[.26,1.45]],12),AL.gold);
  /* 바깥 여덟 장 + 안쪽 여덟 장: 아래로 벌어지다 만 꽃봉오리 */for(let i=0;i<8;i++){const a=i/8*2*PI,b=a+PI/8;g.add(sph(18,12),AL.shell,[sin(a)*1.72,.0,cos(a)*1.72],[.72,a,0],[.60,1.12,.13],'YXZ');g.add(sph(14,10),AL.shade,[sin(b)*1.28,-.22,cos(b)*1.28],[.42,b,0],[.46,.95,.12],'YXZ')}
  const body=new T.Mesh(g.geo(),crackM());body.castShadow=true;S.add(body);
  const q=new Geo0;q.add(sph(20,12),AL.glow,[0,-.45,0],[0,0,0],[.62,.42,.62]);for(let i=0;i<8;i++){const a=i/8*2*PI;q.add(sph(8,8),AL.glow,[sin(a)*1.80,.10,cos(a)*1.80],[.72,a,0],[.05,.62,.125],'YXZ')}S.add(new T.Mesh(q.geo(),new T.MeshBasicMaterial({vertexColors:true,color:new T.Color(1.9,1.9,1.9),fog:false})));return S}
class Geo0{constructor(){this.p=[];this.n=[];this.c=[]}add(g0,col,pos=[0,0,0],rot=[0,0,0],scl=[1,1,1],ord='XYZ'){const g=g0.index?g0.toNonIndexed():g0;g.applyMatrix4(new T.Matrix4().compose(new T.Vector3(...pos),new T.Quaternion().setFromEuler(new T.Euler(rot[0],rot[1],rot[2],ord)),new T.Vector3(...scl)));const P=g.attributes.position.array,N=g.attributes.normal.array,k=lin(col);for(let i=0;i<P.length;i+=3){this.p.push(P[i],P[i+1],P[i+2]);this.n.push(N[i],N[i+1],N[i+2]);this.c.push(k.r,k.g,k.b)}}
  geo(){const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(this.n,3));g.setAttribute('color',new T.Float32BufferAttribute(this.c,3));return g}}
/* 빛기둥·바닥 빛: 더하기로 겹치는 판 한 장씩. 진짜 조명은 늘리지 않음 */
const addMat=(f,c)=>new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{c:{value:lin(c)},t:U.time},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 v;uniform vec3 c;uniform float t;void main(){float a=${f};gl_FragColor=vec4(c*a,1.);}`});
const poolM=(r,c=AL.glow,k=.5)=>{const m=new T.Mesh(new T.PlaneGeometry(r*2,r*2).rotateX(-PI/2),addMat(`${k.toFixed(2)}*pow(max(0.,1.-length(v-.5)*2.),1.7)`,c));m.renderOrder=-5;return m};
const ringP=(r,c=AL.glow,k=.9)=>{const m=new T.Mesh(new T.PlaneGeometry(r*2,r*2).rotateX(-PI/2),addMat(`${k.toFixed(2)}*(smoothstep(.06,.0,abs(length(v-.5)*2.-.92))+.16*step(length(v-.5)*2.,.9))`,c));m.renderOrder=-5;return m};
const beamM=(r0,r1,h,k=.2)=>new T.Mesh(new T.CylinderGeometry(r0,r1,h,24,1,true).translate(0,h/2,0),addMat(`${k.toFixed(2)}*(.35+.65*v.y)`,AL.glow));
function anchorM(){const g=new Geo0;g.add(lat([[.0,.95],[.16,.86],[.30,.5],[.24,.16],[.36,.0]],16),AL.shell);g.add(tor(.3,.035),AL.gold,[0,.5,0],[PI/2,0,0]);for(let i=0;i<3;i++){const a=i/3*2*PI;g.add(con(.05,.01,.55,6),AL.ink,[sin(a)*.4,.14,cos(a)*.4],[.95,a,0],[1,1,1],'YXZ')}const S=new T.Group,m=new T.Mesh(g.geo(),crackM());m.castShadow=true;S.add(m);const q=new Geo0;for(let i=0;i<3;i++){const a=i/3*2*PI+.5;q.add(sph(8,6),AL.glow,[sin(a)*.27,.62,cos(a)*.27],[0,a,0],[.07,.14,.04],'YXZ')}S.add(new T.Mesh(q.geo(),new T.MeshBasicMaterial({vertexColors:true,color:new T.Color(1.9,1.9,1.9)})));return S}
function ropeM(a,b){const A0=new T.Vector3(...a),d=new T.Vector3(...b).sub(A0),l=d.length(),m=new T.Mesh(new T.CylinderGeometry(.035,.035,l,6,1,true),new T.MeshBasicMaterial({color:lin(AL.glow).multiplyScalar(1.5),transparent:true,opacity:.85,fog:false}));m.position.copy(A0).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return m}

/* 켜기: 적 표의 모양 이름과 날씨 색만 바꿈. 체력·속도·피해 값은 건드리지 않음 */
WXT.alien={n:'보랏빛 하늘',sun:1.5,sc:'#d9c4ff',hem:1.0,hz:'#3f4066',f:[40,110]};
function seasonOn(){alMake('AL_Walk',hdMod(h=>{for(const[s,k]of[['L',1],['R',-1]]){shift(h,['Forearm_'+s],k*.02,-.05);shift(h,['Hand_'+s],k*.04,-.2)}shift(h,['Neck','Head'],0,0,.06)}));alMake('AL_Run',hdMod(h=>{shift(h,BN.slice(1,14),0,.07);for(const s of['L','R']){shift(h,['Thigh_'+s],0,.07);shift(h,['Shin_'+s],0,.05);shift(h,['Hand_'+s],0,-.05)}}));alMake('AL_Crawl',hdMod(h=>h));
  alMake('AL_Brute',hdMod(h=>{for(const[s,k]of[['L',1],['R',-1]]){shift(h,['UpperArm_'+s],k*.14,-.02);shift(h,['Forearm_'+s],k*.15,-.07);shift(h,['Hand_'+s],k*.14,-.16);shift(h,['Thigh_'+s,'Shin_'+s,'Foot_'+s,'Toe_'+s],k*.05,0)}}));
  alMake('AL_Boss',hdMod(h=>{for(const[s,k]of[['L',1],['R',-1]]){shift(h,['UpperArm_'+s],k*.07,0);shift(h,['Forearm_'+s],k*.1,-.06);shift(h,['Hand_'+s],k*.12,-.14)}}));
  ZK.walk.m=['AL_Walk'];ZK.run.m=['AL_Run'];ZK.crawl.m=['AL_Crawl'];ZK.brute.m=['AL_Brute'];BOSS.Colossus.m='AL_Boss';
  sv.op.blood=false;/* 시안용: 실제로 붙일 때는 저장된 설정을 바꾸지 말고 시즌 표시를 따로 봄 */blood8=(x,y,z,vx,vz,n=1)=>{for(let i=0;i<3+n;i++)FX8.add(11,2,x,y,z,rr(.05,.1),{st:2,d:rr(.3,.7),vx:vx*rr(.5,3)+rr(-1.5,1.5),vz:vz*rr(.5,3)+rr(-1.5,1.5),vy:rr(1,3.2),g:7,c:[.25,1.6,1.15],a:1.8,fi:.01})};
  applyWx({k:'alien',night:false,temp:null});return Object.keys(AMD).map(n=>n+' '+CM[n+'#0'].userData.tri+'면')}
return{seasonOn,shipMesh,anchorM,ropeM,poolM,ringP,beamM,AL}})();
