(()=>{c.save();cabin(4.4,{z:1.34,fx:960-480/1.34,fy:408,ring:0,shake:0});c.restore();
c.fillStyle=lg(0,0,1130,0,[0,'rgba(5,14,32,.98)'],[.72,'rgba(5,14,32,.93)'],[1,'rgba(5,14,32,0)']);c.fillRect(0,0,1130,H);
const X=1440,Y=800;c.strokeStyle='#fff';c.lineWidth=38;c.lineCap='round';const ring=()=>{c.beginPath();for(let i=0;i<=60;i++){const a=-2+i/60*6.7,r=138+i*.2;c.lineTo(X+Math.cos(a)*r*1.05,Y+Math.sin(a)*r*.98)}c.stroke()};ring();c.strokeStyle='#FF4B1F';c.lineWidth=26;ring();
c.save();c.translate(X,Y);c.scale(1.25,1.25);c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(0,0,44,0,7);c.fill();c.fillStyle=rg(-8,-12,4,38,[0,'#02060D'],[.8,'#0E1E36'],[1,'#50698A']);c.beginPath();c.arc(0,0,37,0,7);c.fill();c.restore();
const T=(s,y,sz,col)=>{c.font=`900 ${sz}px Mont`;c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.letterSpacing='-5px';c.strokeStyle='#050E20';c.lineWidth=30;c.strokeText(s,70,y);c.fillStyle=col;c.fillText(s,70,y);c.letterSpacing='0px'};
T('BU DELİK',330,208,'#FFFFFF');T('NEDEN',570,208,'#FFB02E');T('VAR?',810,208,'#FFB02E');
})()
