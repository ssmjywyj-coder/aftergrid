'use strict';
/* 공통 22본 뼈대로 여러 명을 한 번에 그리기 + 동작 섞기 */
const BN=['Root','Hips','Spine','Chest','Neck','Head','Clavicle_L','UpperArm_L','Forearm_L','Hand_L','Clavicle_R','UpperArm_R','Forearm_R','Hand_R','Thigh_L','Shin_L','Foot_L','Toe_L','Thigh_R','Shin_R','Foot_R','Toe_R'],BI=Object.fromEntries(BN.map((n,i)=>[n,i]));
const PAR=[-1,-1,1,2,3,4,3,6,7,8,3,10,11,12,1,14,15,16,1,18,19,20],UP=[0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0];
const ROWS=80,BW=46;let HD,BT,BD;                                                          // 뼈 자료 텍스처
const CLIP={};let BMAP;
function initActors(){const c=A.chars,a=A.anims;HD=BN.map(n=>c.head[c.bones.indexOf(n)]);BMAP=BN.map(n=>a.bones.indexOf(n));
  for(const k in a.meta){const m=a.meta[k],q=new Int16Array(a.buf,m.o,m.n*88),h=new Int16Array(a.buf,m.o+m.n*176,m.n*3);CLIP[k]={n:m.n,q,h,len:(m.n-1)/15}}
  BD=new Float32Array(BW*ROWS*4);BT=new T.DataTexture(BD,BW,ROWS,T.RGBAFormat,T.FloatType);BT.needsUpdate=true;U.bones.value=BT;U.hd={value:HD.map(v=>new T.Vector3(...v))}}
const SKV=`attribute vec4 bone;attribute float row;attribute vec4 cC;uniform highp sampler2D uB;uniform vec3 uH[22];varying vec4 vC;varying vec3 vR;varying float vHit;
 vec4 bt(float x){return texture2D(uB,vec2((x+.5)/${BW}.,(row+.5)/${ROWS}.));}
 vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
`;
const SKB=`float b0=floor(bone.x*255.+.5),b1=floor(bone.y*255.+.5),w1=bone.z;vec4 rt=bt(44.),rs=bt(45.);vec4 q0=bt(b0*2.),q1=bt(b1*2.);vec3 h0=uH[int(b0)],h1=uH[int(b1)];vec3 pp=position*vec3(2.7305833);
 vec3 sp=qr(q0,pp-h0)+bt(b0*2.+1.).xyz;if(w1>.004)sp=mix(sp,qr(q1,pp-h1)+bt(b1*2.+1.).xyz,w1);float sy=sin(rt.w),cy=cos(rt.w);sp*=rs.x;sp=vec3(cy*sp.x+sy*sp.z,sp.y,-sy*sp.x+cy*sp.z)+rt.xyz;`;
function skinMat(tint,map){const m=new T.MeshLambertMaterial();const uT={value:tint||[new T.Vector3(1,1,1),new T.Vector3(1,1,1)]};m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uB:U.bones,uH:U.hd,uD:U.det,uTn:uT,uSnow:{get value(){return max(0,U.snow.value-.5)*2}},uMp:{value:map||null}});
  s.vertexShader=(map?'attribute vec2 uvh;varying vec2 vUh;\n':'')+SKV+'uniform vec3 uTn[2];\n'+s.vertexShader.replace('#include <beginnormal_vertex>',`${SKB}
    vec3 objectNormal=qr(q0,normal);if(w1>.004)objectNormal=normalize(mix(objectNormal,qr(q1,normal),w1));objectNormal=vec3(cy*objectNormal.x+sy*objectNormal.z,objectNormal.y,-sy*objectNormal.x+cy*objectNormal.z);
    vC=cC;vR=pp;vHit=rs.y;float kk=floor(bone.w*255.+.5);float tt=floor(kk/8.);vC.a=mod(kk,8.);if(tt>.5&&tt<1.5)vC.rgb*=uTn[0];if(tt>1.5)vC.rgb*=uTn[1];${map?'vUh=uvh;':''}`).replace('#include <begin_vertex>','vec3 transformed=sp;');
  s.fragmentShader=(map?'varying vec2 vUh;uniform sampler2D uMp;\n':'')+'precision highp sampler2DArray;uniform sampler2DArray uD;uniform float uSnow;varying vec4 vC;varying vec3 vR;varying float vHit;\n'+s.fragmentShader.replace('#include <map_fragment>',`vec3 c=vC.rgb*vC.rgb;int K=int(vC.a+.5);vec2 u=vR.xy*1.0+vR.z*.7;float d=texture(uD,vec3(u*(K==0?1.4:3.2),K==1?2.:(K==2?8.:3.))).g;float d2=texture(uD,vec3(u*.9,10.)).g;${map?'vec3 q=texture2D(uMp,vUh).rgb;q*=q;c=q*c*1.45;diffuseColor.rgb*=c;':'c*=(.52+d*.78)*(.66+d2*.54);float lm=dot(c,vec3(.3,.59,.11));c=mix(vec3(lm),c,.85)*vec3(.92,.80,.64);float gr=texture(uD,vec3(vR.xy*.55+vR.z*.4,2.)).g,gb=texture(uD,vec3(vR.xy*.33+vR.z*.23+.37,10.)).g;c*=mix(.38,1.08,smoothstep(.22,.62,gr));c=mix(c,vec3(.085,.022,.016),smoothstep(.60,.74,gb)*.8);c*=mix(.55,1.,smoothstep(.05,.75,vR.y));diffuseColor.rgb*=c*.74;'}`).replace('#include <output_fragment>',`vec3 vv=normalize(vViewPosition);float rim=pow(1.-max(dot(normal,vv),0.),3.);outgoingLight+=diffuseColor.rgb*rim*.55*hemisphereLights[0].skyColor;outgoingLight=mix(outgoingLight,vec3(.95,.34,.22),vHit*.75);
    #include <output_fragment>`)};m.userData.t=uT;if(map){m.customProgramCacheKey=()=>'skinmap';m.userData.map=map}return m}
let HMAT=null;const heroMat=()=>{if(!HMAT){const t=new T.Texture(A.hero);t.anisotropy=8;t.needsUpdate=true;HMAT=skinMat([new T.Vector3(1,1,1),new T.Vector3(1,1,1)],t)}return HMAT};let KMAT=null;const packMat=()=>KMAT||(heroMat(),KMAT=skinMat(null,HMAT.userData.map));
let SDM;function skinDepth(){if(SDM)return SDM;SDM=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});SDM.onBeforeCompile=s=>{Object.assign(s.uniforms,{uB:U.bones,uH:U.hd});s.vertexShader=SKV+s.vertexShader.replace('#include <begin_vertex>',SKB+'vec3 transformed=sp;')};return SDM}
const CM={};let SMAT;
/* 캐릭터 종류마다 메시 하나, 사람마다 row 하나 */
function charMesh(n,mat,maxN=ROWS){if(CM[n])return CM[n];const c=/^Hero/.test(n)?A.heroP:A.chars,m=c.meta[n];if(!m)return null;if(m.u!==undefined)mat=n==='HeroPack'?packMat():heroMat();const g=new T.InstancedBufferGeometry;if(m.u!==undefined)g.setAttribute('uvh',new T.BufferAttribute(new Uint16Array(c.buf,m.u,m.n*2),2,true));g.setAttribute('position',new T.BufferAttribute(new Int16Array(c.buf,m.p,m.n*3),3,true));g.setAttribute('normal',new T.BufferAttribute(new Int8Array(c.buf,m.N,m.n*3),3,true));const C=new Uint8Array(m.n*4),q=new Uint8Array(c.buf,m.c,m.n*3);for(let i=0;i<m.n;i++){C[i*4]=q[i*3]*.96;C[i*4+1]=q[i*3+1]*.96;C[i*4+2]=q[i*3+2]*.96}
  g.setAttribute('cC',new T.BufferAttribute(C,4,true));g.setAttribute('bone',new T.BufferAttribute(new Uint8Array(c.buf,m.b,m.n*4),4,true));g.setIndex(new T.BufferAttribute(new Uint16Array(c.buf,m.f,m.t*3),1));const r=new T.InstancedBufferAttribute(new Float32Array(maxN),1);r.setUsage(T.DynamicDrawUsage);g.setAttribute('row',r);g.instanceCount=0;
  const o=new T.Mesh(g,mat||SMAT||(SMAT=skinMat()));o.frustumCulled=false;o.castShadow=o.receiveShadow=true;o.customDepthMaterial=skinDepth();o.userData={n:0,r};scene.add(o);return CM[n]=o}
const addRow=(n,row,mat)=>{const o=charMesh(n,mat);if(!o)return;o.userData.r.array[o.userData.n++]=row};
function flushRows(){for(const k in CM){const o=CM[k];o.geometry.instanceCount=o.userData.n;o.visible=o.userData.n>0;o.userData.r.needsUpdate=true;o.userData.n=0}BT.needsUpdate=true}
/* 동작 재생: 한 사람이 가진 아래층(다리)·위층(상체) 두 겹 */
const qA=new Float32Array(88),qB=new Float32Array(88),hA=[0,0,0],hB=[0,0,0];
function sample(k,t,loop,Q,Hh){const c=CLIP[k]||CLIP.Idle;let f=t*15;if(loop)f=((f%(c.n-1))+c.n-1)%(c.n-1);else f=clamp(f,0,c.n-1.001);const i=floor(f),u=f-i,a=i*88,b=min(c.n-1,i+1)*88;for(let j=0;j<22;j++){const s=BMAP[j]*4;for(let e=0;e<4;e++)Q[j*4+e]=((1-u)*c.q[a+s+e]+u*c.q[b+s+e])/32000}for(let e=0;e<3;e++)Hh[e]=((1-u)*c.h[i*3+e]+u*c.h[min(c.n-1,i+1)*3+e])/10000}
const mixQ=(X,Y,w,sel)=>{for(let j=0;j<22;j++){const k=sel?(UP[j]?w:0):w;if(!k)continue;const i=j*4,d=X[i]*Y[i]+X[i+1]*Y[i+1]+X[i+2]*Y[i+2]+X[i+3]*Y[i+3],s=d<0?-k:k;for(let e=0;e<4;e++)X[i+e]=X[i+e]*(1-k)+Y[i+e]*s}};
class Anim{constructor(){this.a='Idle';this.t=0;this.l=true;this.sp=1;this.p=null;this.pt=0;this.pl=true;this.w=1;this.u=null;this.ut=0;this.uw=0;this.us=1;this.uh=false}
  play(k,loop=true,sp=1,re){if(this.a===k&&!re){this.sp=sp;return}this.p=this.a;this.pt=this.t;this.pl=this.l;this.w=0;this.a=k;this.t=0;this.l=loop;this.sp=sp}
  upper(k,sp=1,hold=false){if(hold&&this.u===k&&this.uh)return;this.u=k;this.ut=0;this.us=sp;this.uh=hold}
  tick(dt){this.t+=dt*this.sp;this.pt+=dt;this.w=min(1,this.w+dt*8);if(this.u){this.ut+=dt*this.us;if(!this.uh&&this.ut>CLIP[this.u].len)this.u=null}this.uw=clamp(this.uw+(this.u?9:-7)*dt,0,1);if(this.u)this.lu=this.u;return this}
  get done(){return!this.l&&this.t>=CLIP[this.a].len}
  pose(){sample(this.a,this.t,this.l,qA,hA);if(this.w<1&&this.p){sample(this.p,this.pt,this.pl,qB,hB);mixQ(qA,qB,1-smooth(0,1,this.w));for(let e=0;e<3;e++)hA[e]=lerp(hB[e],hA[e],smooth(0,1,this.w))}if(this.uw>0&&(this.u||this.lu)){const k=this.u||this.lu;sample(k,this.ut,this.uh&&/Aim|Idle/.test(k),qB,hB);mixQ(qA,qB,this.uw,true)}}}
/* 뼈 위치 계산 후 텍스처에 기록. e: {row,x,y,z,yaw,sc,hit,an,tw(어깨 비틀기),lean} */
const JP=new Float32Array(66);const qv=(Q,i,x,y,z,o)=>{const a=Q[i],b=Q[i+1],c=Q[i+2],w=Q[i+3],tx=b*z-c*y+w*x,ty=c*x-a*z+w*y,tz=a*y-b*x+w*z;o[0]=x+2*(b*tz-c*ty);o[1]=y+2*(c*tx-a*tz);o[2]=z+2*(a*ty-b*tx);return o},tv=[0,0,0];
const qm=(Q,i,a,b,c,d)=>{const x=Q[i],y=Q[i+1],z=Q[i+2],w=Q[i+3];Q[i]=d*x+a*w+b*z-c*y;Q[i+1]=d*y-a*z+b*w+c*x;Q[i+2]=d*z+a*y-b*x+c*w;Q[i+3]=d*w-a*x-b*y-c*z};
function fk(){for(let j=0;j<22;j++){const i=j*4,l=hypot(qA[i],qA[i+1],qA[i+2],qA[i+3])||1;qA[i]/=l;qA[i+1]/=l;qA[i+2]/=l;qA[i+3]/=l}JP[3]=hA[0];JP[4]=hA[1];JP[5]=hA[2];for(let j=2;j<22;j++){const p=PAR[j];qv(qA,p*4,HD[j][0]-HD[p][0],HD[j][1]-HD[p][1],HD[j][2]-HD[p][2],tv);JP[j*3]=JP[p*3]+tv[0];JP[j*3+1]=JP[p*3+1]+tv[1];JP[j*3+2]=JP[p*3+2]+tv[2]}}
/* 팔 IK: 손목을 목표점(몸 좌표)에 */
const V=(x,y,z)=>new T.Vector3(x,y,z),QF=new T.Quaternion,vA=V(),vB=V(),vC=V(),vD=V();
function aimBone(j,k,from,to){vA.set(HD[k][0]-HD[j][0],HD[k][1]-HD[j][1],HD[k][2]-HD[j][2]).normalize();vB.subVectors(to,from).normalize();QF.setFromUnitVectors(vA,vB);qA[j*4]=QF.x;qA[j*4+1]=QF.y;qA[j*4+2]=QF.z;qA[j*4+3]=QF.w}
function armIK(s,tx,ty,tz,pole){const a=BI['UpperArm_'+s],b=BI['Forearm_'+s],h=BI['Hand_'+s],S0=V(JP[a*3],JP[a*3+1],JP[a*3+2]),l1=hypot(HD[b][0]-HD[a][0],HD[b][1]-HD[a][1],HD[b][2]-HD[a][2]),l2=hypot(HD[h][0]-HD[b][0],HD[h][1]-HD[b][1],HD[h][2]-HD[b][2]),G0=V(tx,ty,tz),D=G0.clone().sub(S0),d=clamp(D.length(),.12,(l1+l2)*.995);D.normalize();G0.copy(S0).addScaledVector(D,d);const c=(l1*l1+d*d-l2*l2)/(2*l1*d),n=pole.clone().addScaledVector(D,-pole.dot(D)).normalize(),E=S0.clone().addScaledVector(D,l1*c).addScaledVector(n,l1*sqrt(max(0,1-c*c)));aimBone(a,b,S0,E);aimBone(b,h,E,G0);const hq=h*4;qA[hq]=qA[b*4];qA[hq+1]=qA[b*4+1];qA[hq+2]=qA[b*4+2];qA[hq+3]=qA[b*4+3]}
function writeRow(e){const o=e.row*BW*4;for(let j=0;j<22;j++){const p=o+j*8,i=j*4,k=j*3;BD[p]=qA[i];BD[p+1]=qA[i+1];BD[p+2]=qA[i+2];BD[p+3]=qA[i+3];BD[p+4]=JP[k];BD[p+5]=JP[k+1];BD[p+6]=JP[k+2]}const p=o+176;BD[p]=e.x;BD[p+1]=e.y;BD[p+2]=e.z;BD[p+3]=e.yaw;BD[p+4]=e.sc;BD[p+5]=e.hit||0}
function twist(a,lean=0){const s=sin(a/2),c=cos(a/2);for(let j=2;j<14;j++)qm(qA,j*4,0,s,0,c);if(lean){const s2=sin(lean/2),c2=cos(lean/2);for(let j=2;j<14;j++)qm(qA,j*4,s2,0,0,c2)}}
const worldOf=(e,x,y,z)=>{const s=sin(e.yaw),c=cos(e.yaw);return[e.x+(c*x+s*z)*e.sc,e.y+y*e.sc,e.z+(-s*x+c*z)*e.sc]};
/* 구르기: 웅크린 채 한 바퀴(원본 클립의 땅속 회전을 대신함) */
function rollPose(u,dir){const c=dir==='B'?'RollBack':dir==='L'?'RollLeft':dir==='R'?'RollRight':'RollForward';sample(c,CLIP[c].len*u,false,qA,hA);const k=sin(PI*clamp(u*1.08,0,1)),tk=smooth(0,.75,k),ang=smooth(.04,.9,u)*2*PI;
  // 몸 말기
  const bend=(j,ax,a)=>{const s=sin(a/2)*tk/ (tk||1);qA[j*4]=ax===0?sin(a*tk/2):0;qA[j*4+1]=0;qA[j*4+2]=ax===2?sin(a*tk/2):0;qA[j*4+3]=cos(a*tk/2)};
  bend(1,0,.5);bend(2,0,1.0);bend(3,0,1.35);bend(4,0,1.6);bend(5,0,1.75);for(const s of['L','R']){bend(BI['Clavicle_'+s],0,1.35);bend(BI['UpperArm_'+s],0,.2);bend(BI['Forearm_'+s],0,-1.2);bend(BI['Hand_'+s],0,-1.2);bend(BI['Thigh_'+s],0,-1.75);bend(BI['Shin_'+s],0,.75);bend(BI['Foot_'+s],0,.4);bend(BI['Toe_'+s],0,.4)}
  const ax=dir==='L'||dir==='R'?2:0,sg=dir==='B'?-1:dir==='R'?1:dir==='L'?-1:1,a=ang*sg,s=sin(a/2),c0=cos(a/2);for(let j=1;j<22;j++)qm(qA,j*4,ax===0?s:0,0,ax===2?s:0,c0);hA[0]=0;hA[2]=0;hA[1]=lerp(.91,.36,tk)}
