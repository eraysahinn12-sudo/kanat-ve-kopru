const W=window.VW||1920,H=window.VH||1080;
const cv=document.getElementById('c');cv.width=W;cv.height=H;let c=cv.getContext('2d',{alpha:false});const main=c;
const NAVY='#0B1C38',INK='#060F1E',ORG='#FF8B3D',CREAM='#FFF6E6',SKY='#7CC4F0',RED='#FF4B3E',MINT='#6FE0B5';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const ss=(a,b,t)=>{const k=clamp((t-a)/(b-a));return k*k*(3-2*k)};
const io=(a,b,t)=>{const k=clamp((t-a)/(b-a));return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2};
const back=(a,b,t)=>{const k=clamp((t-a)/(b-a));if(k<=0)return 0;const s=1.5;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
const pulse=(a,b,t,f=.4)=>ss(a,a+f,t)*(1-ss(b-f,b,t));
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const tri=(x,a,b)=>{const w=b-a;let k=((x-a)%(2*w)+2*w)%(2*w);return a+(k<w?k:2*w-k)};
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));
const mix=(a,b,k)=>{const A=hex(a),B=hex(b);return'rgb('+A.map((v,i)=>Math.round(lerp(v,B[i],clamp(k)))).join(',')+')'};
function rr(x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,Math.max(0,Math.min(r,w/2,h/2)))}
function lg(x0,y0,x1,y1,...s){const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([p,k])=>g.addColorStop(p,k));return g}
function rg(x,y,r0,r1,...s){const g=c.createRadialGradient(x,y,r0,x,y,r1);s.forEach(([p,k])=>g.addColorStop(p,k));return g}
function off(w,h,f){const o=document.createElement('canvas');o.width=w;o.height=h;const s=c;c=o.getContext('2d');f();c=s;return o}
function txt(s,x,y,size,col,{w=800,al='center',a=1,f='Mont',ls=0}={}){if(a<=0)return;c.save();c.globalAlpha*=a;c.font=`${w} ${size}px ${f}`;c.textAlign=al;c.textBaseline='middle';c.letterSpacing=ls+'px';c.fillStyle=col;c.fillText(s,x,y);c.restore()}
function chip(s,x,y,{size=34,bg='rgba(6,15,30,.88)',col=CREAM,a=1,pad=24,sc=1}={}){if(a<=0||sc<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);c.scale(sc,sc);c.font=`800 ${size}px Mont`;const w=c.measureText(s).width+pad*2,h=size*1.75;rr(-w/2,-h/2,w,h,h/2);c.fillStyle=bg;c.fill();c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,size*.05);c.restore()}
function arrow(x0,y0,x1,y1,w,col,a=1){const d=Math.hypot(x1-x0,y1-y0);if(d<6||a<=0)return;c.save();c.globalAlpha*=a;c.translate(x0,y0);c.rotate(Math.atan2(y1-y0,x1-x0));const hd=Math.min(w*2.3,d*.6);c.beginPath();c.moveTo(0,-w/2);c.lineTo(d-hd,-w/2);c.lineTo(d-hd,-w*1.25);c.lineTo(d,0);c.lineTo(d-hd,w*1.25);c.lineTo(d-hd,w/2);c.lineTo(0,w/2);c.closePath();c.fillStyle=col;c.fill();c.restore()}
const clouds=[];let VIG,GRID,PAPER,ICE;
function initSprites(){const r=rng(7);for(let k=0;k<6;k++)clouds.push(off(900,360,()=>{const n=60;for(let i=0;i<n;i++){const u=r(),x=130+u*640,env=Math.sin(Math.PI*clamp((x-90)/720)),R=34+r()*62*env+10,y=Math.max(R+6,250-r()*165*env);c.fillStyle=rg(x,y,0,R,[0,'rgba(255,255,255,.85)'],[.7,'rgba(250,252,255,.55)'],[1,'rgba(240,247,255,0)']);c.fillRect(x-R,y-R,2*R,2*R)}
 c.globalCompositeOperation='source-atop';c.fillStyle=lg(0,120,0,320,[0,'rgba(120,150,190,0)'],[1,'rgba(110,145,190,.5)']);c.fillRect(0,0,900,360)}));
 VIG=off(W,H,()=>{c.fillStyle=rg(W/2,H/2,520,1180,[0,'rgba(0,0,0,0)'],[1,'rgba(0,4,14,.5)']);c.fillRect(0,0,W,H)});
 GRID=off(W,H,()=>{c.fillStyle=lg(0,0,0,H,[0,'#12305C'],[1,'#0A1C3A']);c.fillRect(0,0,W,H);for(let i=0;i<=W;i+=40){c.fillStyle=i%200?'rgba(140,190,240,.05)':'rgba(140,190,240,.13)';c.fillRect(i,0,1.5,H)}for(let i=0;i<=H;i+=40){c.fillStyle=i%200?'rgba(140,190,240,.05)':'rgba(140,190,240,.13)';c.fillRect(0,i,W,1.5)}});
 PAPER=off(W,H,()=>{c.fillStyle='#EADFC8';c.fillRect(0,0,W,H);const q=rng(3);for(let i=0;i<9000;i++){c.fillStyle=`rgba(${q()<.5?'90,70,40':'255,250,235'},${q()*.09})`;c.fillRect(q()*W,q()*H,1+q()*3,1+q()*2)}c.fillStyle=rg(W/2,H/2,400,1200,[0,'rgba(120,80,30,0)'],[1,'rgba(120,80,30,.28)']);c.fillRect(0,0,W,H)});
 ICE=off(700,700,()=>{const q=rng(21);c.translate(350,350);c.lineCap='round';function br(x,y,a,l,d){if(d<=0||l<5)return;const x2=x+Math.cos(a)*l,y2=y+Math.sin(a)*l;c.strokeStyle=`rgba(255,255,255,${.28+.13*d})`;c.lineWidth=d*.95;c.beginPath();c.moveTo(x,y);c.lineTo(x2,y2);c.stroke();for(let i=1;i<=3;i++){const k=i/3.3;[-1,1].forEach(s=>br(lerp(x,x2,k),lerp(y,y2,k),a+s*(.95+q()*.2),l*(.42-.07*i)*(0.8+q()*.4),d-1))}}
  for(let i=0;i<13;i++){const a=i/13*6.283+q()*.25;br(Math.cos(a)*34,Math.sin(a)*34,a,130+q()*140,4)}})}
function sky(h,sun=0){const top=sun?mix('#2A5C9E','#1B2A63',sun):mix('#4A9FE0','#0E2F6E',h),mid=sun?mix('#7CC4F0','#F08A5A',sun):mix('#9AD4F7','#4C95DA',h),bot=sun?mix('#D8F0FF','#FFD9A0',sun):mix('#DDF3FF','#BFE4FB',h);return lg(0,0,0,H,[0,top],[.62,mid],[1,bot])}
function cloudRow(t,y,sc,sp,al,seed,n=5){const q=rng(seed);const span=W+1000*sc;const A=c.globalAlpha;for(let i=0;i<n;i++){const s=sc*(.75+q()*.5);let x=((i/n*span+q()*220-t*sp)%span+span)%span-900*sc*.9;c.globalAlpha=A*al*(.75+.25*q());c.drawImage(clouds[Math.floor(q()*6)],x,y+(q()-.5)*70*sc,900*s,360*s)}c.globalAlpha=A}
function plane(x,y,s,rot,{body=['#FFFFFF','#C9D6E6'],acc=ORG,comet=false}={}){c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);
 const G=lg(0,-60,0,62,[0,body[0]],[.55,body[0]],[1,body[1]]);
 c.fillStyle=comet?'#5C6E86':'#8FA3BC';c.beginPath();c.moveTo(60,10);c.lineTo(-70,-88);c.lineTo(-120,-88);c.lineTo(-60,12);c.fill();
 c.fillStyle=acc;c.beginPath();if(comet){c.moveTo(-395,-30);c.bezierCurveTo(-420,-60,-440,-150,-470,-172);c.lineTo(-505,-172);c.bezierCurveTo(-505,-120,-500,-60,-490,-12);}else{c.moveTo(-330,-46);c.lineTo(-452,-200);c.lineTo(-512,-200);c.lineTo(-478,-20)}c.fill();
 c.beginPath();if(comet){c.moveTo(505,16);c.bezierCurveTo(470,-34,400,-54,330,-54);c.lineTo(-300,-54);c.bezierCurveTo(-400,-52,-470,-34,-520,-8);c.bezierCurveTo(-470,22,-380,50,-260,54);c.lineTo(330,54);c.bezierCurveTo(420,54,480,42,505,16)}else{c.moveTo(500,22);c.bezierCurveTo(488,-10,430,-58,350,-58);c.lineTo(-320,-58);c.lineTo(-505,-36);c.bezierCurveTo(-520,-28,-515,-18,-500,-14);c.bezierCurveTo(-420,28,-340,58,-240,58);c.lineTo(360,58);c.bezierCurveTo(450,58,498,44,500,22)}c.closePath();c.fillStyle=G;c.fill();
 c.save();c.clip();c.fillStyle=acc;if(comet)c.fillRect(-560,-4,1100,9);else{c.beginPath();c.moveTo(-560,20);c.bezierCurveTo(-200,40,200,26,520,30);c.lineTo(520,70);c.lineTo(-560,70);c.fill()}c.restore();
 c.fillStyle='#12243F';c.beginPath();if(comet){c.moveTo(452,-18);c.lineTo(410,-38);c.lineTo(385,-38);c.lineTo(388,-16)}else{c.moveTo(452,-24);c.lineTo(414,-44);c.lineTo(384,-44);c.lineTo(390,-20)}c.fill();
 for(let i=0;i<(comet?9:23);i++){const wx=comet?-250+i*66:-270+i*27;c.fillStyle='#1C3557';if(comet){c.fillRect(wx,-36,26,25)}else{rr(wx,-26,11,17,5.5);c.fill()}}
 c.fillStyle=comet?'#7A8CA5':'#AFC0D4';c.beginPath();c.moveTo(-400,-18);c.lineTo(-520,6);c.lineTo(-560,6);c.lineTo(-480,-24);c.fill();
 c.fillStyle=comet?lg(0,10,0,150,[0,'#A9B8CB'],[1,'#74869F']):lg(0,20,0,170,[0,'#DCE6F1'],[1,'#93A8C2']);c.beginPath();c.moveTo(110,26);c.lineTo(-90,168);c.lineTo(-160,172);c.lineTo(-70,34);c.closePath();c.fill();
 if(!comet){c.fillStyle='#F4F8FC';rr(-6,62,120,46,23);c.fill();c.fillStyle='#1C3557';c.beginPath();c.ellipse(108,85,9,20,0,0,7);c.fill();c.fillStyle=acc;c.fillRect(18,62,14,46)}else{c.fillStyle='#22344F';[0,1].forEach(i=>{c.beginPath();c.ellipse(74-i*34,40+i*13,12,8,.2,0,7);c.fill()})}
 c.restore()}
function logo(x,y,s,{bg=true}={}){c.save();c.translate(x,y);c.scale(s,s);if(bg){c.beginPath();c.arc(0,0,200,0,7);c.fillStyle=lg(0,-200,0,200,[0,'#1D4E93'],[1,'#0B1C38']);c.fill();c.clip();c.scale(.84,.84);c.translate(-6,8)}
 c.lineCap='round';c.lineJoin='round';c.strokeStyle=CREAM;c.lineWidth=14;c.beginPath();c.moveTo(-330,76);c.lineTo(330,76);c.stroke();
 c.lineWidth=16;[-88,60].forEach(X=>{c.beginPath();c.moveTo(X,-52);c.lineTo(X,132);c.stroke()});
 const f=u=>[lerp(-88,60,u),-48+4*84*u*(1-u)];
 c.lineWidth=5;for(let i=1;i<8;i++){const p=f(i/8);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0],74);c.stroke()}
 c.strokeStyle=ORG;c.lineWidth=13;c.beginPath();c.moveTo(-330,92);c.quadraticCurveTo(-170,40,-88,-48);for(let i=0;i<=24;i++){const p=f(i/24);c.lineTo(p[0],p[1])}c.lineTo(92,-84);c.stroke();
 c.save();c.translate(120,-114);c.rotate(-.8);c.scale(1.35,1.35);c.fillStyle=CREAM;c.beginPath();c.moveTo(38,0);c.quadraticCurveTo(28,-9,8,-9);c.lineTo(-14,-44);c.lineTo(-27,-44);c.lineTo(-14,-8);c.lineTo(-32,-6);c.lineTo(-43,-20);c.lineTo(-50,-20);c.lineTo(-44,0);c.lineTo(-50,20);c.lineTo(-43,20);c.lineTo(-32,6);c.lineTo(-14,8);c.lineTo(-27,44);c.lineTo(-14,44);c.lineTo(8,9);c.quadraticCurveTo(28,9,38,0);c.fill();c.restore();c.restore()}
