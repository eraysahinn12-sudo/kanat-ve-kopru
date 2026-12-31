// V02 çizim motoru: 1940'lar serigrafi afişi. three.js (MIT) toon boya + derinlikten mürekkep çizgi + tram nokta.
const PI=Math.PI,INKC='#17262B',KREM='#F3E7CB',PAS='#C5482A',HARD='#E5A62F',YES='#2F6B5E',PETR='#1F4E56',GRI='#8C9A94',KAGIT='#EFE2C4';
let R3,RT,PQ,PM,GL,GRAD;const MM={};
const col3=h=>new THREE.Color(h);
const M=(col,o={})=>{const k=col+JSON.stringify(o);if(MM[k])return MM[k];const{duz,...r}=o;const m=duz?new THREE.MeshBasicMaterial({color:col,...r}):new THREE.MeshToonMaterial({color:col,gradientMap:GRAD,side:THREE.DoubleSide,...r});if(!duz)m.flatShading=true;return MM[k]=m};
const mm=m=>typeof m=='string'?M(m):m;
function kat(p,g,m,x=0,y=0,z=0,sh=1){const q=new THREE.Mesh(g,mm(m));q.position.set(x,y,z);q.castShadow=!!sh;q.receiveShadow=true;p.add(q);return q}
const B=(p,w,h,d,m,x=0,y=0,z=0,sh=1)=>kat(p,new THREE.BoxGeometry(w,h,d),m,x,y,z,sh);
const Cy=(p,r1,r2,h,n,m,x=0,y=0,z=0,sh=1)=>kat(p,new THREE.CylinderGeometry(r1,r2,h,n),m,x,y,z,sh);
const G=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);if(p)p.add(g);return g};
const cub=(p,a,b,r,m,sh=1)=>{const A=new THREE.Vector3(...a),D=new THREE.Vector3(...b),q=Cy(p,r,r,A.distanceTo(D),6,m,0,0,0,sh);q.position.copy(A).add(D).multiplyScalar(.5);q.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),D.sub(A).normalize());return q};
function ex(pts,depth,bev=0){const s=new THREE.Shape();pts.forEach((q,i)=>i?s.lineTo(q[0],q[1]):s.moveTo(q[0],q[1]));s.closePath();return new THREE.ExtrudeGeometry(s,{depth,bevelEnabled:bev>0,bevelSize:bev,bevelThickness:bev,bevelSegments:2,steps:1,curveSegments:8})}
function motor(){if(R3)return;GL=document.createElement('canvas');R3=new THREE.WebGLRenderer({canvas:GL,antialias:false,preserveDrawingBuffer:true});R3.setSize(W,H,false);R3.shadowMap.enabled=true;R3.shadowMap.type=THREE.PCFShadowMap;R3.outputColorSpace=THREE.LinearSRGBColorSpace;
 RT=new THREE.WebGLRenderTarget(W,H,{samples:4,type:THREE.HalfFloatType});RT.depthTexture=new THREE.DepthTexture(W,H,THREE.FloatType);
 PM=new THREE.ShaderMaterial({uniforms:{tC:{value:RT.texture},tD:{value:RT.depthTexture},px:{value:new THREE.Vector2(1/W,1/H)},ink:{value:col3(INKC).convertLinearToSRGB()},kz:{value:1},tram:{value:.2},esk:{value:1}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 v;uniform sampler2D tC,tD;uniform vec2 px;uniform vec3 ink;uniform float kz,tram,esk;
 float D(float x,float y){return texture2D(tD,v+vec2(x,y)*px).x;}
 vec3 S(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
 void main(){vec3 c=S(texture2D(tC,v+vec2(1.6,-1.2)*px).rgb);float d=D(0.,0.);
 float w=1.25,a=D(w,0.),b=D(-w,0.),e=D(0.,w),f=D(0.,-w);float l=abs(a+b-2.*d)+abs(e+f-2.*d);
 float zi=max(1.-min(d,min(min(a,b),min(e,f))),1e-7);float k=smoothstep(.006*esk,.03*esk,l/zi);
 float near=clamp(zi*kz,0.,1.);k*=mix(.16,1.,smoothstep(0.,1.,near));
 float L=dot(c,vec3(.3,.59,.11));vec2 q=mat2(.7071,-.7071,.7071,.7071)*(v/px)/7.;vec2 g=fract(q)-.5;float r=sqrt(clamp(.62-L,0.,.6))*.62;float dt=1.-smoothstep(r-.09,r+.09,length(g));
 c=mix(c,ink,dt*tram*step(.02,.62-L));c=mix(c,ink,k*.93);gl_FragColor=vec4(c,1.);}`});
 const gg=new THREE.BufferGeometry();gg.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3));gg.setAttribute('uv',new THREE.BufferAttribute(new Float32Array([0,0,2,0,0,2]),2));const me=new THREE.Mesh(gg,PM);me.frustumCulled=false;PQ=new THREE.Scene();PQ.add(me);PQ.c=new THREE.OrthographicCamera(-1,1,1,-1,0,1)}
function gradyan(){const d=new Uint8Array([96,96,176,176,255,255,255,255]);GRAD=new THREE.DataTexture(d,8,1,THREE.RedFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true}
function ciz3(U,x=0,y=0,w=W,h=H){motor();U.s.updateMatrixWorld(true);PM.uniforms.kz.value=U.kz||160;PM.uniforms.tram.value=U.tram==null?.2:U.tram;PM.uniforms.esk.value=U.esk||1;U.esk=0;R3.setRenderTarget(RT);R3.render(U.s,U.cam);R3.setRenderTarget(null);R3.render(PQ,PQ.c);c.drawImage(GL,x,y,w,h)}
// ---- sahne: gök kubbe boyalı tuvalden, güneş ışığı, sis
function gokBoya(o){return off(2048,1024,()=>{const{bant=['#8FA8A0','#A9B9A6','#C6CBB0','#DCD7BA','#E9DFC2'],ufuk=520,bulut='#F3E7CB',dag=1,karli=1,dagc=['#9DB0A4','#7E988F','#5F7F78'],isin=0,sd=3,nb=16,gunes=null}=o;const n=bant.length;for(let i=0;i<n;i++){c.fillStyle=bant[i];const y0=i?ufuk*Math.pow(i/n,.8):0;c.beginPath();c.moveTo(0,y0);for(let x=0;x<=2048;x+=16)c.lineTo(x,y0+(i?Math.sin(x/2048*PI*2*(2+i)+i)*7:0));c.lineTo(2048,1024);c.lineTo(0,1024);c.fill()}
  if(gunes){const[gx,gy,gr,gc,rc]=gunes;c.save();c.translate(gx,gy);c.fillStyle=rc;for(let i=0;i<28;i++){c.rotate(PI*2/28);c.beginPath();c.moveTo(0,0);c.lineTo(1500,-80);c.lineTo(1500,80);c.fill()}c.restore();c.fillStyle=gc;c.beginPath();c.arc(gx,gy,gr,0,7);c.fill()}
  const q=rng(sd);for(let i=0;i<nb;i++){const x=q()*2048,y=ufuk-60-q()*300,s=.5+q()*.9;c.fillStyle=bulut;c.globalAlpha=.9;[-2048,0].forEach(dx=>{c.beginPath();c.moveTo(x+dx,y);const w=170*s;c.bezierCurveTo(x+dx+w*.1,y-34*s,x+dx+w*.3,y-46*s,x+dx+w*.45,y-26*s);c.bezierCurveTo(x+dx+w*.55,y-60*s,x+dx+w*.85,y-50*s,x+dx+w*.95,y-18*s);c.bezierCurveTo(x+dx+w*1.1,y-26*s,x+dx+w*1.2,y-8*s,x+dx+w*1.25,y);c.closePath();c.fill()});c.globalAlpha=1}
  if(dag){if(karli)[[520,1],[1560,.8]].forEach(([mx,s])=>{c.fillStyle='#8EA7A6';c.beginPath();c.moveTo(mx-190*s,ufuk+6);c.lineTo(mx-60*s,ufuk-78*s);c.lineTo(mx-14*s,ufuk-104*s);c.lineTo(mx+22*s,ufuk-98*s);c.lineTo(mx+74*s,ufuk-66*s);c.lineTo(mx+210*s,ufuk+6);c.fill();c.fillStyle='#F6EFDC';c.beginPath();c.moveTo(mx-84*s,ufuk-62*s);c.lineTo(mx-60*s,ufuk-78*s);c.lineTo(mx-14*s,ufuk-104*s);c.lineTo(mx+22*s,ufuk-98*s);c.lineTo(mx+74*s,ufuk-66*s);c.lineTo(mx+48*s,ufuk-58*s);c.lineTo(mx+30*s,ufuk-74*s);c.lineTo(mx+6*s,ufuk-50*s);c.lineTo(mx-16*s,ufuk-76*s);c.lineTo(mx-44*s,ufuk-46*s);c.fill()});
   dagc.forEach((k,i)=>{const r=rng(sd*7+i);c.fillStyle=k;c.beginPath();c.moveTo(0,1024);const f=[r()*6,r()*6,r()*6];for(let x=0;x<=2048;x+=8){const u=x/2048*PI*2;c.lineTo(x,ufuk+8-(30-i*7)*(1+.5*Math.sin(u*(3+i)+f[0])+.35*Math.sin(u*(7+i*2)+f[1]))*(i==2?.55:1)-(i==2?Math.abs(Math.sin(x*.21+Math.sin(x*.05)*2))*7:0))}c.lineTo(2048,1024);c.fill()})}
  if(o.ust)o.ust()})}
function kur(o={}){const s=new THREE.Scene(),{sis='#DCD7BA',f0=500,f1=2300,gun=[40,60,30],gk=2.6,hk=1.7,gc='#FFF3D8',zem='#6E8C86',gok='#F4F1E2',su='#6F9A92',suy=-60,kub=null,dalga=700}=o;if(!GRAD)gradyan();s.fog=new THREE.Fog(sis,f0,f1);
 if(kub){const tx=new THREE.CanvasTexture(gokBoya(kub));tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=THREE.RepeatWrapping;const g=new THREE.SphereGeometry(4200,48,32);const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:tx,side:THREE.BackSide,fog:false,depthWrite:false}));m.renderOrder=-10;s.add(m);s.kub=m}else s.background=col3(sis);
 const L=new THREE.DirectionalLight(gc,gk);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0008;L.shadow.normalBias=.03;s.add(L,L.target);s.add(new THREE.HemisphereLight(gok,zem,hk));
 const U={s,L,cam:new THREE.PerspectiveCamera(40,W/H,.4,6000),g:gun};U.isik=(x,y,z,e)=>{L.target.position.set(x,y,z);const n=new THREE.Vector3(...U.g).normalize().multiplyScalar(e*3);L.position.set(x+n.x,y+n.y,z+n.z);const q=L.shadow.camera;q.left=q.bottom=-e;q.right=q.top=e;q.near=.1;q.far=e*8;q.updateProjectionMatrix()};U.isik(0,0,0,60);
 U.bak=(p,q,f=40,of=0,yan=0)=>{U.cam.fov=f;U.cam.setViewOffset(W,H,0,of,W,H);U.cam.up.set(Math.sin(yan),Math.cos(yan),0);U.cam.position.set(...p);U.cam.lookAt(...q);U.cam.updateProjectionMatrix();U.cam.updateMatrixWorld()};
 U.px=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).project(U.cam);return[(v.x*.5+.5)*W,(-v.y*.5+.5)*H]};
 if(su){const m=new THREE.Mesh(new THREE.PlaneGeometry(9000,9000),M(su));m.rotation.x=-PI/2;m.position.y=suy;m.receiveShadow=true;s.add(m);
  if(dalga){const n=dalga,sh=new THREE.Shape();sh.moveTo(-1,0);sh.quadraticCurveTo(0,.42,1,0);sh.quadraticCurveTo(0,.2,-1,0);const g=new THREE.ShapeGeometry(sh,6);g.rotateX(-PI/2);const I=new THREE.InstancedMesh(g,M(o.kopuk||'#E9E2C8',{duz:1,depthWrite:false,transparent:true,opacity:.8}),n);I.frustumCulled=false;s.add(I);const q=rng(11),D=[...Array(n)].map(()=>{const r=40+Math.pow(q(),.8)*1100,a=q()*2*PI;return[r*Math.cos(a),r*Math.sin(a)*1.1,3+q()*7,q()*6.28,.7+q()*.8]}),Mx=new THREE.Matrix4();U.dalga=t=>{D.forEach(([x,z,sz,f,v],i)=>{const k=.5+.5*Math.sin(t*1.6*v+f);Mx.makeScale(sz*(.5+.7*k),1,sz*(.35+.6*k));const yon=o.akis||[1,0];Mx.setPosition(x+t*3*yon[0],suy+.15,z+t*3*yon[1]);I.setMatrixAt(i,Mx)});I.instanceMatrix.needsUpdate=true};U.dalga(0)}}
 return U}
// rüzgâr şeritleri (+x yönünde)
function ruzgar(U,n,al,yl,zl,o={}){const{v=60,uz=26,k=.09,col=KREM,op=.75}=o;const I=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),M(col,{duz:1,transparent:true,opacity:op,depthWrite:false,fog:false}),n);I.frustumCulled=false;U.s.add(I);const q=rng(o.sd||5),D=[...Array(n)].map(()=>[q(),lerp(yl[0],yl[1],q()),lerp(zl[0],zl[1],q()),.6+q()*.9,q()]),Mx=new THREE.Matrix4(),w=al[1]-al[0];U.ruz=(t,g=1)=>{D.forEach(([a,y,z,s,b],i)=>{const u=(a+t*v*s/w)%1,e=Math.sin(PI*u)*(b<g?1:0);Mx.makeScale(uz*s*e+.001,k*e+.0001,k*e+.0001);Mx.setPosition(al[0]+w*u,y+Math.sin(u*9+b*6)*.4,z);I.setMatrixAt(i,Mx)});I.instanceMatrix.needsUpdate=true};U.ruz(0);U.rI=I;return I}
// ---- süpürme: kapalı kesit z istasyonları boyunca, F(x,y,z) ile bükülür
function supur(p,prof,m,zs,o={}){const n=zs.length,k=prof.length,g=new THREE.BufferGeometry(),A=new Float32Array(n*k*3);g.setAttribute('position',new THREE.BufferAttribute(A,3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(n*k*3).fill(.577),3));const q=new THREE.Mesh(g,mm(m));q.frustumCulled=false;q.castShadow=o.sh!==0;q.receiveShadow=true;p.add(q);
 q.kes=f=>{const ix=[];const kap=(i,t)=>{for(let j=1;j<k-1;j++)ix.push(i*k,i*k+(t?j+1:j),i*k+(t?j:j+1))};let on=false;for(let i=0;i<n-1;i++){const v=!f||!f((zs[i]+zs[i+1])/2,i);if(v&&!on)kap(i,0);if(!v&&on)kap(i,1);on=v;if(v)for(let j=0;j<k;j++){const a=i*k+j,b=i*k+(j+1)%k;ix.push(a,b,a+k,b,b+k,a+k)}}if(on)kap(n-1,1);g.setIndex(ix)};q.kes(o.kes);
 q.bk=F=>{let r=0;for(let i=0;i<n;i++){const E=F(zs[i]);for(let j=0;j<k;j++){const x=prof[j][0],y=prof[j][1];A[r++]=E[0]+x*E[3]-y*E[4];A[r++]=E[1]+x*E[4]+y*E[3];A[r++]=E[2]}}g.attributes.position.needsUpdate=true};return q}
const dik=(x0,x1,y0,y1)=>[[x0,y0],[x1,y0],[x1,y1],[x0,y1]];
// ---- köprü. o.HL yarım ana açıklık, o.SL yan açıklık. sekil(z)->{w:düşey, th:burulma}
function kopru(U,o={}){const{HL=250,SL=130,kulec=YES,tabc='#D8CDAA',asf='#56645F',halc='#2A3B3C',adim=4,kafes=0,ikiz=0,lamba=1,kuleH=70,suy=-60,x6=6,kr=.42}=o,g=G(U.s),K={g,HL,SL};const Z0=-HL-SL,Z1=HL+SL,zs=[];for(let z=Z0;z<=Z1+.01;z+=adim)zs.push(z);
 K.tab=[];const T=(pr,m,op)=>{const q=supur(g,pr,m,zs,op);K.tab.push(q);return q};
 if(ikiz)[-1,1].forEach(s=>{T([[s*4.5,0],[s*4.5,-1.4],[s*8,-3.5],[s*17,-3.5],[s*22.5,-1.1],[s*22.5,0]],tabc);T(dik(Math.min(s*5.6,s*20.4),Math.max(s*5.6,s*20.4),.01,.1),asf);[4.7,22.3].forEach(x=>T(dik(s*x-.12,s*x+.12,0,1.2),'#EBE0BE'))});
 else if(kafes){[[-7.2,-3.9],[-3.06,-.42],[.42,3.06],[3.9,7.2]].forEach(([a,b])=>T(dik(a,b,-.5,0),asf));T(dik(-9.2,-7.2,-.45,.25),'#CFC5A6');T(dik(7.2,9.2,-.45,.25),'#CFC5A6')}
 else{T(dik(-4.1,4.1,-.45,0),asf);T(dik(-5.7,-4.1,-.45,.22),'#CFC5A6');T(dik(4.1,5.7,-.45,.22),'#CFC5A6')}
 if(!kafes&&!ikiz)[-1,1].forEach(s=>{T(s<0?dik(-x6-.12,-x6+.12,-1.22,1.22):dik(x6-.12,x6+.12,-1.22,1.22),tabc);T(dik(s*x6-.42,s*x6+.42,1.22,1.36),'#EBE0BE');T(dik(s*x6-.42,s*x6+.42,-1.36,-1.22),'#B9AE8C')});
 else if(kafes)[-1,1].forEach(s=>{T(dik(s*(x6+1)-.4,s*(x6+1)+.4,-.4,.4),kulec);T(dik(s*(x6+1)-.4,s*(x6+1)+.4,-10.4,-9.6),kulec)});
 K.ser=supur(g,ikiz?dik(12.85,13.15,.11,.14):kafes?dik(-1.9,-1.7,.012,.03):dik(-.11,.11,.012,.03),M('#F0C95A',{duz:1}),zs.flatMap(z=>[z,z+adim*.55]).filter(z=>z<=Z1),{sh:0,kes:(z,i)=>i%2==1});
 const inst=(ge,m,L,sh=1)=>{const I=new THREE.InstancedMesh(ge,mm(m),L.length);I.L=L;I.frustumCulled=false;I.castShadow=!!sh;I.receiveShadow=true;g.add(I);return I};const box=new THREE.BoxGeometry(1,1,1);
 // [x,y,z,sx,sy,sz,ek dönüş]
 const kir=[],din=[],lam=[],isk=[];for(let z=Z0+4;z<Z1;z+=ikiz?24:8)kir.push(ikiz?[0,-1.6,z,10,2.2,3]:[0,-1,z,x6*2-.3,.9,.4]);if(!kafes&&!ikiz)for(let z=Z0+2;z<Z1;z+=4)[-1,1].forEach(s=>din.push([s*(x6+.2),0,z,.18,2.4,.22]));
 if(kafes)for(let z=Z0;z<Z1;z+=1)[-3.48,0,3.48].forEach(x=>isk.push([x,-.12,z,.84,.14,.16]));if(kafes)for(let z=Z0;z<Z1;z+=8)[-1,1].forEach(s=>{const x=s*(x6+1);din.push([x,-5,z,.5,9.6,.5]);din.push([x,-5,z+4,.42,12.4,.42,(Math.round((z-Z0)/8)%2?1:-1)*.695]);din.push([0,-10,z,x6*2+2,.5,.5])});
 if(lamba)for(let z=Z0+20;z<Z1;z+=30)[-1,1].forEach(s=>{const e=ikiz?21.4:kafes?8.4:5.2;lam.push([s*e,3.2,z,.16,6.2,.16]);lam.push([s*(e-.65),6.25,z,1.5,.14,.16])});
 const amp=lam.length?[...Array(lam.length/2)].map((_,i)=>[lam[i*2+1][0]>0?lam[i*2+1][0]-.6:lam[i*2+1][0]+.6,6.1,lam[i*2][2],.55,.3,.34]):[];
 K.ins=[inst(box,'#A79C7C',kir),inst(box,kafes?kulec:'#C7BC99',din)];if(isk.length)K.ins.push(inst(box,'#39494A',isk,0));if(lamba)K.ins.push(inst(box,kulec,lam),inst(box,M('#FFE7A0',{duz:1}),amp,0));K.lamN=lamba?K.ins.slice(-2):[];
 // kablo eğrisi
 K.ky=z=>{const a=Math.abs(z);return a<=HL?3+(kuleH-3)*(a/HL)**2:kuleH*Math.pow(1-(a-HL)/SL,1.25)+1.5};
 const hz=zs;const pr6=(R=kr)=>[...Array(6)].map((_,i)=>[Math.cos(i*PI/3)*R,Math.sin(i*PI/3)*R]);K.kab=[-1,1].map(s=>{const q=supur(g,pr6(),halc,hz);q.sd=s;return q});
 const ask=[];for(let z=Z0+14;z<Z1;z+=14)if(Math.abs(Math.abs(z)-HL)>6)[-1,1].forEach(s=>ask.push([s,z]));K.ask=new THREE.InstancedMesh(new THREE.CylinderGeometry(.1,.1,1,5),mm(halc),ask.length);K.ask.L=ask;K.ask.frustumCulled=false;K.ask.castShadow=true;g.add(K.ask);
 // kuleler
 K.kule=[-1,1].map(s=>{const k=G(g,0,0,s*HL),x=x6+1.6;[-1,1].forEach(e=>{const l=kat(k,new THREE.CylinderGeometry(o.kc||1.5,(o.kc||1.5)*1.7,kuleH-suy+1,4),kulec,e*x,(kuleH+suy)/2,0);l.rotation.y=PI/4;B(k,3.4,1.6,3.4,kulec,e*x,kuleH+1,0);Cy(k,1,1.3,1.6,8,kulec,e*x,kuleH+2.5,0)});[[kuleH-3,5],[kuleH*.66,3.4],[kuleH*.36,3.4],[-5,4]].forEach(([y,h])=>B(k,x*2,h,1.8,kulec,0,y,0));[[kuleH*.66,kuleH-3],[kuleH*.36,kuleH*.66]].forEach(([a,b])=>{cub(k,[-x+1,a+1.5,0],[x-1,b-1.5,0],.55,kulec);cub(k,[x-1,a+1.5,0],[-x+1,b-1.5,0],.55,kulec)});[-24,-42].forEach(y=>B(k,x*2,2.6,1.6,kulec,0,y,0));B(k,30,16,15,'#CFC5A6',0,suy+3,0);B(k,34,4,19,'#B9AE8C',0,suy-1,0);return k});
 [-1,1].forEach(s=>{B(g,26,70,60,'#CFC5A6',0,-36.6,s*(Z1+28));[-1,1].forEach(e=>B(g,5,6,16,'#B9AE8C',e*(x6+3.2),.6,s*(Z1+9)))});
 const Mx=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),V=new THREE.Vector3(),S=new THREE.Vector3(),sif=new THREE.Matrix4().makeScale(0,0,0);
 K.F=z=>[0,0,z,1,0];K.sekil=()=>({w:0,th:0});
 // yolun üzerindeki nokta ve eğim
 K.nok=(x,y,z)=>{const s=K.sekil(z),c1=Math.cos(s.th),s1=Math.sin(s.th),s2=K.sekil(z+.5);return{p:[x*c1-y*s1,s.w+x*s1+y*c1,z],th:s.th,eg:-Math.atan2(s2.w-s.w+x*(Math.sin(s2.th)-s1),.5)}};
 K.koy=(ob,x,z,yon=1,y=0)=>{const n=K.nok(x,y,z);ob.position.set(...n.p);ob.rotation.set(0,0,0);ob.rotation.order='ZXY';ob.rotation.z=n.th;ob.rotation.x=n.eg;ob.rotation.y=yon>0?0:PI;return n};
 K.yok=null;K.kesim=f=>{K.yok=f;K.tab.forEach(q=>q.kes(f));K.ser.kes((z,i)=>i%2==1||(f&&f(z)))};
 K.kur=(sek,kabS)=>{K.sekil=sek;const F=z=>{const s=sek(z);return[0,s.w,z,Math.cos(s.th),Math.sin(s.th)]};K.tab.forEach(q=>q.bk(F));K.ser.bk(F);const kd=kabS||((e,z)=>{const s=sek(z);return s.w+e*x6*Math.sin(s.th)});K.kab.forEach(q=>q.bk(z=>[q.sd*x6,K.ky(z)+kd(q.sd,z),z,1,0]));
  K.ins.forEach(I=>{I.L.forEach((d,i)=>{if(K.yok&&K.yok(d[2])||(K.lamS&&K.lamN.includes(I)&&K.lamS(d[2]))){I.setMatrixAt(i,sif);return}const s=sek(d[2]),c1=Math.cos(s.th),s1=Math.sin(s.th);E.set(d[6]||0,0,s.th,'ZXY');Q.setFromEuler(E);V.set(d[0]*c1-d[1]*s1,s.w+d[0]*s1+d[1]*c1,d[2]);S.set(d[3],d[4],d[5]);Mx.compose(V,Q,S);I.setMatrixAt(i,Mx)});I.instanceMatrix.needsUpdate=true});
  K.ask.L.forEach(([e,z],i)=>{const s=sek(z),gz=K.yok&&K.yok(z),x1=e*x6*Math.cos(s.th),y1=gz?K.ky(z)+kd(e,z)-Math.min(14,K.ky(z)*.5+3):s.w+e*x6*Math.sin(s.th),x0=e*x6,y0=K.ky(z)+kd(e,z);V.set((x0+x1)/2,(y0+y1)/2,z);const dx=x0-x1,dy=y0-y1,L=Math.hypot(dx,dy);E.set(0,0,Math.atan2(-dx,dy),'XYZ');Q.setFromEuler(E);S.set(1,Math.max(L,.01),1);Mx.compose(V,Q,S);K.ask.setMatrixAt(i,Mx)});K.ask.instanceMatrix.needsUpdate=true};
 K.kur(K.sekil);return K}
// ---- 1940 arabası, ileri +z
function araba(p,col='#C5482A',o={}){const g=G(p),w=1.7;const yan=(pts,ww,m,bev=.12)=>{const e=ex(pts,ww-bev*2,bev);e.rotateY(-PI/2);e.translate((ww-bev*2)/2,0,0);return kat(g,e,m)};
 yan([[-2.2,.45],[2.25,.45],[2.3,.8],[2.1,1.08],[1.1,1.16],[-1.5,1.16],[-2.1,.95]],1.36,col);yan([[-1.9,1.1],[1.0,1.1],[.62,1.62],[.3,1.74],[-.7,1.76],[-1.35,1.6]],1.3,col,.14);
 yan([[-1.1,1.2],[.72,1.2],[.46,1.58],[-.75,1.62]],1.44,'#22363B',.03);B(g,1.02,.34,.06,'#22363B',0,1.4,.86).rotation.x=-.62;B(g,.9,.26,.06,'#22363B',0,1.42,-1.6).rotation.x=.62;
 [[1.42],[-1.4]].forEach(([z])=>[-1,1].forEach(s=>{const e=ex([...Array(9)].map((_,i)=>[Math.cos(PI*i/8)*.62,Math.sin(PI*i/8)*.6]),.34,.04);e.rotateY(-PI/2);e.translate(s*.72+.17,.42,z);kat(g,e,col)}));
 g.tk=[];[1.42,-1.4].forEach(z=>[-1,1].forEach(s=>{const k=G(g,s*.74,.36,z),l=Cy(k,.36,.36,.24,14,'#1B2528');l.rotation.z=PI/2;const j=Cy(k,.17,.17,.27,8,'#EDE3C6');j.rotation.z=PI/2;g.tk.push(k)}));
 [-1,1].forEach(s=>{const f=kat(g,new THREE.SphereGeometry(.17,8,6),M('#FFE9A8',{duz:1}),s*.62,.98,2.0)});B(g,1.7,.12,.1,'#D9D2BC',0,.5,2.42);B(g,1.7,.12,.1,'#D9D2BC',0,.5,-2.34);for(let i=-2;i<=2;i++)B(g,.05,.42,.06,'#D9D2BC',i*.1,.78,2.32);
 g.don=x=>g.tk.forEach(k=>k.rotation.x=x/.36);return g}
// ---- insan: basit figür, emekle=1 dört ayak
function insan(p,o={}){const{pan='#2E3F44',ust='#7B4A35',ten='#E3B48F',sap='#4A3B2E',sapka=1}=o,g=G(p);g.b=G(g);const b=g.b;B(b,.46,.62,.28,ust,0,1.18,0);kat(b,new THREE.SphereGeometry(.15,10,8),ten,0,1.66,0);if(sapka){Cy(b,.24,.24,.04,12,sap,0,1.76,0);Cy(b,.13,.15,.16,12,sap,0,1.85,0)}
 g.kol=[-1,1].map(s=>{const k=G(b,s*.29,1.44,0);B(k,.13,.62,.14,ust,0,-.28,0);B(k,.11,.12,.12,ten,0,-.62,0);return k});g.bac=[-1,1].map(s=>{const k=G(b,s*.12,.88,0);B(k,.18,.86,.2,pan,0,-.42,0);B(k,.19,.1,.3,'#1B2528',0,-.84,.05);return k});return g}

// ---- tabliye dilimi (boyu z ekseninde, ortalı). tip 'levha' ya da kafes derinliği (m)
function dilim(p,len,tip='levha',o={}){const g=G(p),{kc=YES}=o;B(g,8.2,.45,len,'#56645F',0,-.225,0);[-1,1].forEach(s=>B(g,1.6,.67,len,'#CFC5A6',s*4.9,-.115,0));for(let z=-len/2+1;z<len/2-1;z+=4)B(g,.22,.02,2.2,M('#F0C95A',{duz:1}),0,.02,z+1.1,0);
 for(let z=-len/2+2;z<len/2;z+=8)B(g,11.7,.9,.4,'#A79C7C',0,-1,z);
 if(tip=='levha')[-1,1].forEach(s=>{B(g,.24,2.44,len,'#D8CDAA',s*6,0,0);B(g,.84,.14,len,'#EBE0BE',s*6,1.29,0);B(g,.84,.14,len,'#B9AE8C',s*6,-1.29,0);for(let z=-len/2+2;z<len/2;z+=4)B(g,.18,2.4,.22,'#C7BC99',s*6.2,0,z)});
 else[-1,1].forEach(s=>{const h=tip,n=Math.round(len/h),a=len/n;g.kf=g.kf||[];const f=G(g,s*6.4,0,0);g.kf.push(f);B(f,.6,.6,len,kc,0,1.2,0);B(f,.6,.6,len,kc,0,1.2-h,0);for(let i=0;i<=n;i++){const z=-len/2+i*a;B(f,.42,h,.42,kc,0,1.2-h/2,z);if(i<n)cub(f,i%2?[0,1.2,z]:[0,1.2-h,z],i%2?[0,1.2-h,z+a]:[0,1.2,z+a],.24,kc)}});return g}
// ---- su sıçraması: dışa açılan su dilleri, damlalar ve köpük halkası
function sicra(U,n=130,sd=4){const q=rng(sd),I=new THREE.InstancedMesh(new THREE.OctahedronGeometry(1,0),M('#F6F0DD'),n),cg=new THREE.ConeGeometry(1,1,6);cg.translate(0,.5,0);const N=34,J=new THREE.InstancedMesh(cg,M('#F6F0DD'),N),rg3=new THREE.RingGeometry(.78,1,40);rg3.rotateX(-PI/2);const R=[0,1].map(()=>new THREE.Mesh(rg3,M('#F6F0DD',{duz:1,transparent:true,opacity:.8,depthWrite:false})));[I,J,...R].forEach(m=>{m.frustumCulled=false;U.s.add(m)});
 const D=[...Array(n)].map(()=>{const a=q()*6.28,r=q();return[Math.cos(a)*(3+r*12),16+(1-r)*18*(.5+q()),Math.sin(a)*(5+r*14),.22+q()*.6,q()*.3]}),E=[...Array(N)].map((_,i)=>{const a=i/N*6.283+q()*.3,ic=i%3==0;return[a,ic?3+q()*3:8+q()*5,ic?26+q()*10:12+q()*12,ic?.12+q()*.12:.35+q()*.3,1.6+q()*1.6,q()*.18]}),Mx=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),S1=new THREE.Vector3(),ax=new THREE.Vector3();
 return(tt,x,y,z,g=1)=>{const v=tt>0&&tt<4;I.visible=J.visible=v;R.forEach((m,i)=>{const u=tt-i*.35;m.visible=u>0&&u<3.4;const r=(7+u*13)*g;m.scale.set(r,1,r*1.25);m.position.set(x,y+.4,z);m.material=M('#F6F0DD',{duz:1,transparent:true,opacity:.8,depthWrite:false})});if(!v)return;
 D.forEach(([vx,vy,vz,s,dl],i)=>{const u=tt-dl,yy=vy*u-4.9*u*u;const k=u>0&&yy>-1?s*g:0;Mx.makeScale(k,k*1.5,k);Mx.setPosition(x+vx*u*g,y+yy*g,z+vz*u*g);I.setMatrixAt(i,Mx)});I.instanceMatrix.needsUpdate=true;
 E.forEach(([a,r,h,eg,w,dl],i)=>{const u=(tt-dl)/2.1,k=u>0&&u<1?Math.sin(PI*Math.pow(u,.6)):0,rr1=(r+u*5)*g;ax.set(Math.sin(a),0,-Math.cos(a));Q.setFromAxisAngle(ax,-(eg+u*.25));V.set(x+Math.cos(a)*rr1,y,z+Math.sin(a)*rr1*1.25);S1.set(w*g*(k?1+u*.6:0)+1e-4,h*k*g+1e-4,w*g*(k?1+u*.6:0)+1e-4);Mx.compose(V,Q,S1);J.setMatrixAt(i,Mx)});J.instanceMatrix.needsUpdate=true}}
// ---- dört ayak üstünde ilerleyen kişi, ileri +z
function emekle(p){const g=G(p),b=g.g2=G(g),cu='#D9A24A',pa='#26373D';const t=B(b,.46,.32,.78,cu,0,.68,.1);t.rotation.x=.12;B(b,.44,.34,.36,pa,0,.62,-.42);kat(b,new THREE.SphereGeometry(.16,12,9),'#E3B48F',0,.86,.64);const h=G(b,0,.95,.6);h.rotation.x=.35;Cy(h,.26,.26,.04,14,'#4A3B2E');Cy(h,.14,.17,.17,12,'#4A3B2E',0,.09,0);
 g.kol=[-1,1].map(s=>{const k=G(b,s*.25,.72,.42);B(k,.14,.6,.15,cu,0,-.3,0);B(k,.13,.09,.2,'#E3B48F',0,-.66,.04);return k});g.bac=[-1,1].map(s=>{const k=G(b,s*.13,.56,-.46);B(k,.19,.52,.2,pa,0,-.22,0);B(k,.17,.17,.55,pa,0,-.45,-.24);B(k,.17,.2,.12,'#1B2528',0,-.45,-.54);return k});return g}
