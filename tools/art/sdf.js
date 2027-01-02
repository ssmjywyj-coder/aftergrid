'use strict';
/* 3D 모양 만드는 도구: 둥근 부품(캡슐·타원·상자)을 부드럽게 이어 붙여 겉면을 뽑고, 뼈대에 붙임. 그림 파일이나 다른 게임 자료는 쓰지 않음 */
const BN=['Root','Hips','Spine','Chest','Neck','Head','Clavicle_L','UpperArm_L','Forearm_L','Hand_L','Clavicle_R','UpperArm_R','Forearm_R','Hand_R','Thigh_L','Shin_L','Foot_L','Toe_L','Thigh_R','Shin_R','Foot_R','Toe_R'],BI=Object.fromEntries(BN.map((n,i)=>[n,i]));
const PAR=[-1,-1,1,2,3,4,3,6,7,8,3,10,11,12,1,14,15,16,1,18,19,20];
const {sin,cos,hypot,min,max,floor,abs,sqrt}=Math,clamp=(v,a,b)=>max(a,min(b,v));
const s2l=v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4,hex=h=>{const n=parseInt(h.slice(1),16);return[n>>16&255,n>>8&255,n&255].map(v=>sqrt(s2l(v/255))*255)};
/* 부품 한 개의 거리 함수 */
function dist(p,x,y,z){
  if(p.t==='cap'){const[a,b,c]=p.a,[d,e,f]=p.b,X=d-a,Y=e-b,Z=f-c,u=clamp(((x-a)*X+(y-b)*Y+(z-c)*Z)/(X*X+Y*Y+Z*Z||1e-9),0,1);return hypot(x-a-X*u,y-b-Y*u,(z-c-Z*u)/(p.fz||1))-(p.r1+(p.r2-p.r1)*u)}
  let X=x-p.c[0],Y=y-p.c[1],Z=z-p.c[2];
  if(p.rx){const s=sin(-p.rx),c=cos(-p.rx),t=Y*c-Z*s;Z=Y*s+Z*c;Y=t}if(p.ry){const s=sin(-p.ry),c=cos(-p.ry),t=X*c+Z*s;Z=-X*s+Z*c;X=t}if(p.rz){const s=sin(-p.rz),c=cos(-p.rz),t=X*c-Y*s;Y=X*s+Y*c;X=t}
  if(p.t==='ell'){const[a,b,c]=p.r,k0=hypot(X/a,Y/b,Z/c),k1=hypot(X/a/a,Y/b/b,Z/c/c);return k0<1e-4?-min(a,b,c):k0*(k0-1)/k1}
  if(p.t==='box'){const r=p.q||.01,a=abs(X)-p.h[0]+r,b=abs(Y)-p.h[1]+r,c=abs(Z)-p.h[2]+r;return hypot(max(a,0),max(b,0),max(c,0))+min(max(a,b,c),0)-r}
  if(p.t==='tor'){const q=hypot(X,Z)-p.R;return hypot(q,Y)-p.r}
  if(p.t==='cone'){/* 결정: 팔각뿔 느낌의 뾰족한 모양, 아래가 c */const u=clamp(Y/p.h,0,1),w=p.r*(1-u)*(u<.25?.55+u*1.8:1),q=max(abs(X),abs(Z),(abs(X)+abs(Z))*.72);return max(q-w,-Y,Y-p.h)*.8}
}
const smin=(a,b,k)=>{if(k<=0)return min(a,b);const h=max(k-abs(a-b),0)/k;return min(a,b)-h*h*k*.25};
function field(L,x,y,z){let d=1e9;for(const p of L){if(p.cut)continue;d=smin(d,dist(p,x,y,z),p.k??.03)}for(const p of L)if(p.cut)d=max(d,-dist(p,x,y,z));return d}
/* 표면 그물(surface nets) */
function net(L,cs){let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];const ext=p=>{if(p.cut)return;const P=p.t==='cap'?[[p.a,max(p.r1,p.r2)],[p.b,max(p.r1,p.r2)]]:[[p.c,p.t==='box'?hypot(...p.h):p.t==='ell'?max(...p.r):p.t==='tor'?p.R+p.r:hypot(p.h,p.r)]];for(const[c,r]of P)for(let i=0;i<3;i++){lo[i]=min(lo[i],c[i]-r);hi[i]=max(hi[i],c[i]+r)}};L.forEach(ext);lo=lo.map(v=>v-cs*2);const n=hi.map((v,i)=>Math.ceil((v+cs*2-lo[i])/cs)+1),[nx,ny,nz]=n,F=new Float32Array(nx*ny*nz);
  for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)F[(k*ny+j)*nx+i]=field(L,lo[0]+i*cs,lo[1]+j*cs,lo[2]+k*cs);
  const id=new Int32Array(nx*ny*nz).fill(-1),V=[],T=[],at=(i,j,k)=>(k*ny+j)*nx+i,E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
  for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const f=[];let m=0;for(let c=0;c<8;c++){const v=F[at(i+(c&1),j+(c>>1&1),k+(c>>2))];f.push(v);if(v<0)m|=1<<c}if(m===0||m===255)continue;let s=[0,0,0],q=0;for(const[a,b]of E){if((f[a]<0)===(f[b]<0))continue;const t=f[a]/(f[a]-f[b]);for(let e=0;e<3;e++){const A=a>>e&1,B=b>>e&1;s[e]+=A+(B-A)*t}q++}id[at(i,j,k)]=V.length;V.push([lo[0]+(i+s[0]/q)*cs,lo[1]+(j+s[1]/q)*cs,lo[2]+(k+s[2]/q)*cs])}
  const quad=(a,b,c,d,fl)=>{if(a<0||b<0||c<0||d<0)return;if(fl)T.push([a,b,c],[a,c,d]);else T.push([a,c,b],[a,d,c])};
  for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const a=F[at(i,j,k)]<0;if(a!==F[at(i+1,j,k)]<0)quad(id[at(i,j-1,k-1)],id[at(i,j,k-1)],id[at(i,j,k)],id[at(i,j-1,k)],a);if(a!==F[at(i,j+1,k)]<0)quad(id[at(i-1,j,k-1)],id[at(i-1,j,k)],id[at(i,j,k)],id[at(i,j,k-1)],a);if(a!==F[at(i,j,k+1)]<0)quad(id[at(i-1,j-1,k)],id[at(i,j-1,k)],id[at(i,j,k)],id[at(i-1,j,k)],a)}
  const g=(x,y,z,e=.004)=>{const a=field(L,x+e,y,z)-field(L,x-e,y,z),b=field(L,x,y+e,z)-field(L,x,y-e,z),c=field(L,x,y,z+e)-field(L,x,y,z-e),l=hypot(a,b,c)||1;return[a/l,b/l,c/l]};
  const N=V.map(v=>{for(let r=0;r<2;r++){const d=clamp(field(L,...v),-cs*.5,cs*.5),q=g(...v);v[0]-=q[0]*d;v[1]-=q[1]*d;v[2]-=q[2]*d}return g(...v)});return{V,N,T}}
/* 딱딱한 부품과 빛나는 부품은 또렷하게 따로 만듦. q 1 자세히 · 0 멀리서 */
function direct(p,q){const V=[],N=[],T=[],small=p.t==='ell'?max(...p.r):p.t==='cap'?max(p.r1,p.r2):.1,su=q?(small>.07?12:small>.03?8:6):(small>.07?7:4),sv=q?(small>.07?8:small>.03?5:4):(small>.07?4:3);
  const rot=v=>{let[X,Y,Z]=v;if(p.rz){const s=sin(p.rz),c=cos(p.rz),t=X*c-Y*s;Y=X*s+Y*c;X=t}if(p.ry){const s=sin(p.ry),c=cos(p.ry),t=X*c+Z*s;Z=-X*s+Z*c;X=t}if(p.rx){const s=sin(p.rx),c=cos(p.rx),t=Y*c-Z*s;Z=Y*s+Z*c;Y=t}return[X,Y,Z]},nm=v=>{const l=hypot(...v)||1;return v.map(x=>x/l)};
  const grid=(f,U,W,wrap)=>{for(let j=0;j<=W;j++)for(let i=0;i<=U;i++){const[a,b]=f(i/U,j/W);V.push(a);N.push(b)}for(let j=0;j<W;j++)for(let i=0;i<U;i++){const a=j*(U+1)+i,b=a+1,c=a+U+1,d=c+1;if(j>0||wrap)T.push([a,c,b]);if(j<W-1||wrap)T.push([b,c,d])}};
  if(p.t==='ell')grid((u,v)=>{const a=u*6.28318,t=v*3.14159,n=[sin(t)*cos(a),cos(t),-sin(t)*sin(a)];return[rot(n.map((x,i)=>x*p.r[i])).map((x,i)=>x+p.c[i]),nm(rot(n.map((x,i)=>x/p.r[i])))]},su,sv);
  else if(p.t==='cap'){const d=p.b.map((v,i)=>v-p.a[i]),L=hypot(...d)||1e-6,w=d.map(v=>v/L),h=abs(w[1])<.9?[0,1,0]:[1,0,0],U=nm([h[1]*w[2]-h[2]*w[1],h[2]*w[0]-h[0]*w[2],h[0]*w[1]-h[1]*w[0]]),W=[w[1]*U[2]-w[2]*U[1],w[2]*U[0]-w[0]*U[2],w[0]*U[1]-w[1]*U[0]],st=q?(min(p.r1,p.r2)<.012?[[0,-1],[0,0],[1,1]]:[[0,-1],[0,-.6],[0,0],[1,0],[1,.6],[1,1]]):(min(p.r1,p.r2)<.012?[[0,0],[1,1]]:[[0,-1],[0,0],[1,0],[1,1]]);grid((u,v)=>{const[k,e]=st[Math.round(v*(st.length-1))],r=k?p.r2:p.r1,a=-u*6.28318,c=sqrt(max(0,1-e*e)),n=[0,1,2].map(i=>(U[i]*cos(a)+W[i]*sin(a))*c+w[i]*e);return[n.map((x,i)=>(k?p.b:p.a)[i]+x*r),nm(n)]},su,st.length-1)}
  else if(p.t==='tor'){const S=q?22:12,R6=q?6:4;grid((u,v)=>{const a=u*6.28318,b=-v*6.28318,n=[cos(b)*cos(a),sin(b),-cos(b)*sin(a)];return[rot([cos(a)*p.R+n[0]*p.r,n[1]*p.r,-sin(a)*p.R+n[2]*p.r]).map((x,i)=>x+p.c[i]),nm(rot(n))]},S,R6,1)}
  else{const face=L=>{const a=L.map(rot),e=a[1].map((x,i)=>x-a[0][i]),f=a[2].map((x,i)=>x-a[0][i]),n=nm([e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]]),b=V.length;for(const v of a){V.push(v.map((x,i)=>x+p.c[i]));N.push(n)}for(let i=2;i<a.length;i++)T.push([b,b+i-1,b+i])};
   if(p.t==='box'){const[a,b,c]=p.h,r=q?min(p.q||min(a,b,c)*.35,a*.9,b*.9,c*.9):0;if(!r){for(const[x,y,z]of[[0,1,2],[1,2,0],[2,0,1]])for(const s of[1,-1]){const P=(i,j)=>{const v=[0,0,0];v[x]=s*p.h[x];v[y]=i*p.h[y];v[z]=j*p.h[z];return v};face(s>0?[P(-1,-1),P(1,-1),P(1,1),P(-1,1)]:[P(-1,-1),P(-1,1),P(1,1),P(1,-1)])}}
    else{const H=p.h;for(const[x,y,z]of[[0,1,2],[1,2,0],[2,0,1]]){for(const s of[1,-1]){const P=(i,j)=>{const v=[0,0,0];v[x]=s*H[x];v[y]=i*(H[y]-r);v[z]=j*(H[z]-r);return v};face(s>0?[P(-1,-1),P(1,-1),P(1,1),P(-1,1)]:[P(-1,-1),P(-1,1),P(1,1),P(1,-1)])}
      for(const s of[1,-1])for(const t of[1,-1]){const P=(e,k)=>{const v=[0,0,0];v[z]=k*(H[z]-r);v[x]=s*(e?H[x]-r:H[x]);v[y]=t*(e?H[y]:H[y]-r);return v},L=[P(0,-1),P(1,-1),P(1,1),P(0,1)];face(s*t>0?L:L.reverse())}}
      for(const a of[1,-1])for(const b of[1,-1])for(const c of[1,-1]){const L=[[a*H[0],b*(H[1]-r),c*(H[2]-r)],[a*(H[0]-r),b*H[1],c*(H[2]-r)],[a*(H[0]-r),b*(H[1]-r),c*H[2]]];face(a*b*c>0?L:L.reverse())}}}
   else{const S=q?6:4,R1=p.r,m=p.h*.28,B=i=>{const a=i/S*6.28318;return[cos(a),-sin(a)]};for(let i=0;i<S;i++){const a=B(i),b=B(i+1);face([[b[0]*R1*.55,0,b[1]*R1*.55],[a[0]*R1*.55,0,a[1]*R1*.55],[a[0]*R1,m,a[1]*R1],[b[0]*R1,m,b[1]*R1]].reverse());face([[b[0]*R1,m,b[1]*R1],[a[0]*R1,m,a[1]*R1],[0,p.h,0]].reverse())}}}
  /* 면 방향이 법선과 맞는지 맞춤 */for(const t of T){const[a,b,c]=t.map(i=>V[i]),e=b.map((x,i)=>x-a[i]),f=c.map((x,i)=>x-a[i]),n=[e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]],m=N[t[0]].map((v,i)=>v+N[t[1]][i]+N[t[2]][i]);if(n[0]*m[0]+n[1]*m[1]+n[2]*m[2]<0){const x=t[1];t[1]=t[2];t[2]=x}}return{V,N,T}}
const hard=p=>!p.soft&&!p.cut&&(p.K>=2||(p.k??.03)<=.012);
const near=(a,b)=>a===b||PAR[a]===b||PAR[b]===a;
/* 여러 묶음(몸통·팔·다리)을 따로 뽑아 합침. 붙은 다리 사이가 늘어나지 않게 */
function build(groups,cs,q=1,sc=1){const o={p:[],N:[],c:[],b:[],f:[]};for(const[gk,L0]of Object.entries(groups)){const L9=L0.filter(Boolean),L=L9.filter(p=>!hard(p));
  for(const p of L9.filter(hard)){if(!q&&p.tiny)continue;const m=direct(p,q),base=o.p.length/3,a=p.rig!==undefined?p.rig:p.b0;m.V.forEach((v,i)=>{let b=a,w=0;if(p.b1!==undefined&&p.t==='cap'){const d=p.b.map((x,k)=>x-p.a[k]),u=clamp(v.reduce((s,x,k)=>s+(x-p.a[k])*d[k],0)/(d.reduce((s,x)=>s+x*x,0)||1),0,1);b=p.b1;w=u*.5}let c=p.col;if(typeof c==='function')c=c(v,m.N[i]);c=hex(c);const ao=p.K===5?1:clamp(.66+.34*clamp((m.N[i][1]+1)*.7,0,1),0,1);o.p.push(...v.map(x=>x*sc));o.N.push(...m.N[i]);o.c.push(...c.map(x=>clamp(Math.round(x*ao),0,255)));o.b.push(a,b,Math.round(w*255),(p.K||0)+8*(p.tint||0))});for(const t of m.T)o.f.push(t[0]+base,t[1]+base,t[2]+base)}
  if(!L.length)continue;const m=net(L,(L.cs||cs)),base=o.p.length/3,S=L.filter(p=>!p.cut);
  m.V.forEach((v,i)=>{let bp=null,bd=1e9;const B={};for(const p of S){const d=dist(p,...v);if(d-(p.pri||0)<bd){bd=d-(p.pri||0);bp=p}if(B[p.b0]===undefined||d<B[p.b0])B[p.b0]=d;if(p.b1!==undefined){/* 두 뼈에 걸친 부품 */const u=p.t==='cap'?clamp(((v[0]-p.a[0])*(p.b[0]-p.a[0])+(v[1]-p.a[1])*(p.b[1]-p.a[1])+(v[2]-p.a[2])*(p.b[2]-p.a[2]))/(((p.b[0]-p.a[0])**2+(p.b[1]-p.a[1])**2+(p.b[2]-p.a[2])**2)||1),0,1):.5,d1=d+(1-u)*.12;if(B[p.b1]===undefined||d1<B[p.b1])B[p.b1]=d1}}
   const Q=Object.entries(B).map(([k,d])=>[+k,d]).sort((a,b)=>a[1]-b[1]),a=bp.rig!==undefined?bp.rig:Q[0][0],q=bp.rig!==undefined?null:Q.find(([k])=>k!==a&&near(k,a)),w=q?clamp(.5*(1-(q[1]-Q[0][1])/.07),0,.5):0;
   let c=bp.col;if(typeof c==='function')c=c(v,m.N[i]);c=hex(c);const ao=bp.ao===0?1:clamp(.62+.38*clamp((m.N[i][1]+1)*.7,0,1),0,1)*(bp.K===5?1/.9:1);
   o.p.push(...v.map(x=>x*sc));o.N.push(...m.N[i]);o.c.push(...c.map(x=>clamp(Math.round(x*(bp.K===5?1:ao)),0,255)));o.b.push(a,q?q[0]:a,Math.round(w*255),(bp.K||0)+8*(bp.tint||0))});
  for(const t of m.T)o.f.push(t[0]+base,t[1]+base,t[2]+base)}return o}
/* 묶음 파일: [머리말 길이][머리말][gzip] */
const zlib=require('zlib'),fs=require('fs');
class Pack{constructor(h={}){this.h=h;this.h.meta={};this.L=[];this.n=0}
  put(a){const b=Buffer.from(a.buffer,a.byteOffset,a.byteLength),o=this.n;this.L.push(b);this.n+=b.length;const r=(4-this.n%4)%4;if(r){this.L.push(Buffer.alloc(r));this.n+=r}return o}
  mesh(o){const n=o.p.length/3,S=32767/2.7305833;if(n>65535)throw Error('too many');return{n,t:o.f.length/3,p:this.put(Int16Array.from(o.p,v=>Math.round(clamp(v*S,-32767,32767)))),N:this.put(Int8Array.from(o.N,v=>Math.round(v*126))),c:this.put(Uint8Array.from(o.c)),b:this.put(Uint8Array.from(o.b)),f:this.put(Uint16Array.from(o.f))}}
  save(f){const h=Buffer.from(JSON.stringify(this.h)),l=Buffer.alloc(4);l.writeUInt32LE(h.length);const z=zlib.gzipSync(Buffer.concat(this.L),{level:9});fs.writeFileSync(f,Buffer.concat([l,h,z]));return h.length+z.length}}
module.exports={direct,BN,BI,PAR,build,Pack,hex,clamp,dist,field};
