import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="NEON//RELIC — Arena Protocol",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap');
:root { color-scheme: dark; }
html, body, [data-testid="stAppViewContainer"] {
    background: #050711 !important;
    color: #eafaff !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer {visibility:hidden;}
.block-container {padding: 1.0rem 1rem 0.5rem !important; max-width: 1500px;}
h1, h2, h3 {font-family: 'Orbitron', sans-serif !important;}
.hero {
    border: 1px solid #17465c; border-radius: 18px; padding: 18px 22px;
    background: radial-gradient(ellipse at 80% 0%, #102a43 0%, #091321 42%, #070b16 100%);
    box-shadow: 0 0 32px #00d9ff12, inset 0 0 28px #00d9ff08;
    margin-bottom: 12px;
}
.kicker {font: 700 11px 'Orbitron'; letter-spacing: .28em; color:#4cecff;}
.hero h1 {font-size: clamp(27px, 4vw, 48px); margin: 5px 0 0; color:#f4fdff; letter-spacing:.06em;}
.hero p {font: 600 16px 'Rajdhani'; color:#9bbac8; margin:4px 0 0;}
.info {font: 600 14px 'Rajdhani'; color:#8daeba; text-align:center; letter-spacing:.04em; margin-top:7px;}
div[data-testid="stMarkdownContainer"] p {font-family:'Rajdhani',sans-serif;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="kicker">INDEPENDENT ARCADE SYSTEMS // GAME 001</div>
  <h1>NEON<span style="color:#39eaff">//</span>RELIC</h1>
  <p>ARENA PROTOCOL — Survive the machine. Recover the relics. Break the record.</p>
</div>
""", unsafe_allow_html=True)

game = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@500;600;700&display=swap');
*{box-sizing:border-box}
body{margin:0;background:#050711;color:#eafaff;font-family:Rajdhani, sans-serif;overflow:hidden}
.shell{width:100%;max-width:1100px;margin:auto}
.hud{display:flex;gap:8px;align-items:stretch;justify-content:space-between;flex-wrap:wrap;margin:0 0 9px}
.stat{flex:1;min-width:90px;padding:8px 11px;border:1px solid #174358;border-radius:10px;background:linear-gradient(145deg,#0d1c2b,#08111d)}
.stat small{display:block;font:700 9px Orbitron;letter-spacing:.17em;color:#6b9bad}
.stat b{font:700 21px Orbitron;color:#e8fbff}
.stat b.cyan{color:#43eaff}.stat b.pink{color:#ff5ebc}.stat b.gold{color:#ffd76b}
.stage{position:relative;border:1px solid #1b5267;border-radius:14px;overflow:hidden;background:#050a14;box-shadow:0 0 28px #00cfff13}
canvas{display:block;width:100%;height:auto;aspect-ratio:16/10;touch-action:none}
.overlay{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;background:#030711d9;backdrop-filter:blur(5px);padding:20px}
.panel{max-width:470px;width:100%;border:1px solid #24627a;border-radius:16px;padding:24px 22px;background:linear-gradient(145deg,#102238f5,#080e1bf5);box-shadow:0 0 45px #00d9ff19}
.eyebrow{font:700 10px Orbitron;letter-spacing:.25em;color:#44eaff}
h2{font:800 clamp(24px,5vw,38px) Orbitron;margin:10px 0;color:#f1fcff}
.panel p{font-size:17px;line-height:1.35;color:#a9c4d1;margin:8px 0 17px}
button{font:700 13px Orbitron;letter-spacing:.12em;color:#031018;background:#45eaff;border:0;border-radius:8px;padding:13px 20px;cursor:pointer;box-shadow:0 0 20px #22dfff45}
button:active{transform:scale(.98)}
.sub{font-size:13px!important;color:#7697a7!important;margin-top:13px!important}
.controls{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:10px 2px 0;color:#83a8b7;font-size:14px}
.keys{color:#d4faff}
.touch{display:none;gap:8px;align-items:center}
.touch button{width:42px;height:42px;padding:0;border-radius:9px;background:#102b3c;color:#5deaff;border:1px solid #24627a;box-shadow:none;font-size:18px}
.touch .fire{background:#173c47;color:#ffe17a;border-color:#8a723a}
@media (pointer:coarse){.touch{display:flex}.desktophint{display:none}}
@media(max-width:560px){.stat{min-width:65px;padding:6px}.stat b{font-size:16px}.stat small{font-size:8px}.controls{font-size:12px}}
</style>
</head>
<body>
<div class="shell">
 <div class="hud">
  <div class="stat"><small>SCORE</small><b class="cyan" id="score">000000</b></div>
  <div class="stat"><small>SECTOR</small><b id="wave">01</b></div>
  <div class="stat"><small>HULL</small><b class="pink" id="hp">100%</b></div>
  <div class="stat"><small>BEST</small><b class="gold" id="best">000000</b></div>
 </div>
 <div class="stage">
  <canvas id="game" width="960" height="600"></canvas>
  <div class="overlay" id="overlay">
   <div class="panel">
    <div class="eyebrow">SYSTEM ONLINE // PILOT REQUIRED</div>
    <h2>ENTER THE<br><span style="color:#42eaff">ARENA</span></h2>
    <p>Recover glowing relics, outmaneuver the hunter drones, and survive increasingly dangerous sectors.</p>
    <button id="start">INITIALIZE RUN</button>
    <p class="sub">WASD / ARROWS to move · Mouse to aim · Click or SPACE to fire · SHIFT to dash · P to pause</p>
   </div>
  </div>
 </div>
 <div class="controls">
  <div class="desktophint"><span class="keys">WASD / ARROWS</span> MOVE &nbsp;·&nbsp; <span class="keys">MOUSE</span> AIM &nbsp;·&nbsp; <span class="keys">CLICK / SPACE</span> FIRE &nbsp;·&nbsp; <span class="keys">SHIFT</span> DASH</div>
  <div class="touch">
   <button data-key="ArrowLeft">◀</button><button data-key="ArrowUp">▲</button><button data-key="ArrowDown">▼</button><button data-key="ArrowRight">▶</button>
   <button class="fire" id="touchfire">✦</button>
  </div>
  <div> <span class="keys">P</span> PAUSE</div>
 </div>
</div>
<script>
(()=>{
const canvas=document.getElementById('game'),ctx=canvas.getContext('2d');
const W=960,H=600,scoreEl=document.getElementById('score'),waveEl=document.getElementById('wave'),hpEl=document.getElementById('hp'),bestEl=document.getElementById('best'),overlay=document.getElementById('overlay');
let best=Number(localStorage.getItem('neonRelicBest')||0);bestEl.textContent=String(best).padStart(6,'0');
let running=false,paused=false,gameOver=false,score=0,wave=1,hp=100,frame=0,spawnClock=0,shotClock=0,dashClock=0,invuln=0;
let player,bullets=[],enemies=[],shards=[],particles=[],keys={},pointer={x:W/2,y:H/2,down:false},last=0;
const rand=(a,b)=>Math.random()*(b-a)+a,dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y),clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function reset(){score=0;wave=1;hp=100;frame=0;spawnClock=0;shotClock=0;dashClock=0;invuln=0;bullets=[];enemies=[];shards=[];particles=[];player={x:W/2,y:H/2,vx:0,vy:0,a:0};for(let i=0;i<7;i++)spawnShard();updateHud();}
function updateHud(){scoreEl.textContent=String(score).padStart(6,'0');waveEl.textContent=String(wave).padStart(2,'0');hpEl.textContent=hp+'%';}
function burst(x,y,color,n=10){for(let i=0;i<n;i++){let a=rand(0,Math.PI*2),s=rand(1,4);particles.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,life:rand(18,38),max:38,color});}}
function spawnShard(){let x,y;do{x=rand(35,W-35);y=rand(35,H-35)}while(player&&Math.hypot(x-player.x,y-player.y)<120);shards.push({x,y,r:rand(7,10),phase:rand(0,7)});}
function spawnEnemy(){let side=Math.floor(rand(0,4)),x=side===0?0:side===1?W:rand(0,W),y=side===2?0:side===3?H:rand(0,H);let type=wave>3&&Math.random()<.28?'brute':'drone';enemies.push({x,y,r:type==='brute'?19:13,hp:type==='brute'?3:1,max:type==='brute'?3:1,speed:(type==='brute'?1.05:1.35)+wave*.075,type,phase:rand(0,7)});}
function nearest(){let e=null,d=1e9;for(const x of enemies){let q=Math.hypot(x.x-player.x,x.y-player.y);if(q<d){d=q;e=x}}return e;}
function shoot(){let target=nearest();let a=target?Math.atan2(target.y-player.y,target.x-player.x):player.a;player.a=a;let speed=8.5;bullets.push({x:player.x+Math.cos(a)*18,y:player.y+Math.sin(a)*18,vx:Math.cos(a)*speed,vy:Math.sin(a)*speed,life:75});burst(player.x+Math.cos(a)*18,player.y+Math.sin(a)*18,'#6cf5ff',2);}
function dash(){if(dashClock>0)return;let dx=(keys.ArrowRight||keys.d?1:0)-(keys.ArrowLeft||keys.a?1:0),dy=(keys.ArrowDown||keys.s?1:0)-(keys.ArrowUp||keys.w?1:0);if(!dx&&!dy){dx=Math.cos(player.a);dy=Math.sin(player.a)}let m=Math.hypot(dx,dy)||1;player.vx=dx/m*12;player.vy=dy/m*12;dashClock=95;invuln=18;burst(player.x,player.y,'#49eaff',15);}
function endGame(){running=false;gameOver=true;if(score>best){best=score;localStorage.setItem('neonRelicBest',best)}bestEl.textContent=String(best).padStart(6,'0');overlay.style.display='flex';overlay.innerHTML=`<div class="panel"><div class="eyebrow">RUN TERMINATED // DATA RECOVERED</div><h2>HULL <span style="color:#ff5ebc">BREACHED</span></h2><p>Final score: <b style="color:#48eaff">${score.toLocaleString()}</b><br>Sector reached: <b>${wave}</b><br>Record: <b style="color:#ffd76b">${best.toLocaleString()}</b></p><button id="restart">RETRY PROTOCOL</button><p class="sub">Every run is different. Adapt, collect, survive.</p></div>`;document.getElementById('restart').onclick=startGame;}
function startGame(){reset();running=true;paused=false;gameOver=false;overlay.style.display='none';last=performance.now();requestAnimationFrame(loop);}
function pause(){if(!running)return;paused=!paused;if(paused){overlay.style.display='flex';overlay.innerHTML='<div class="panel"><div class="eyebrow">SYSTEM HOLD</div><h2>PAUSED</h2><p>Your run is suspended.</p><button id="resume">RESUME RUN</button></div>';document.getElementById('resume').onclick=()=>{paused=false;overlay.style.display='none';last=performance.now();requestAnimationFrame(loop)}}else{overlay.style.display='none';}}
function update(){
 frame++;if(dashClock>0)dashClock--;if(invuln>0)invuln--;if(shotClock>0)shotClock--;
 let dx=(keys.ArrowRight||keys.d?1:0)-(keys.ArrowLeft||keys.a?1:0),dy=(keys.ArrowDown||keys.s?1:0)-(keys.ArrowUp||keys.w?1:0),m=Math.hypot(dx,dy);
 if(m){player.vx+=dx/m*.58;player.vy+=dy/m*.58}
 let drag=dashClock>75?.985:.88;player.vx*=drag;player.vy*=drag;let max=dashClock>75?13:4.2;let sp=Math.hypot(player.vx,player.vy);if(sp>max){player.vx=player.vx/sp*max;player.vy=player.vy/sp*max}
 player.x=clamp(player.x+player.vx,17,W-17);player.y=clamp(player.y+player.vy,17,H-17);
 let target=nearest();if(target)player.a=Math.atan2(target.y-player.y,target.x-player.x);
 if((keys[' ']||pointer.down||keys.f)&&shotClock<=0){shoot();shotClock=11}
 if(frame%540===0){wave++;for(let i=0;i<Math.min(2+Math.floor(wave/2),6);i++)spawnShard();updateHud()}
 spawnClock++;if(spawnClock>Math.max(22,82-wave*4)){spawnEnemy();spawnClock=0}
 for(let b of bullets){b.x+=b.vx;b.y+=b.vy;b.life--}
 bullets=bullets.filter(b=>b.life>0&&b.x>-20&&b.x<W+20&&b.y>-20&&b.y<H+20);
 for(let e of enemies){let a=Math.atan2(player.y-e.y,player.x-e.x);e.x+=Math.cos(a)*e.speed;e.y+=Math.sin(a)*e.speed;e.phase+=.06;
  if(dist(e,player)<e.r+12&&invuln<=0){hp-=e.type==='brute'?12:8;invuln=35;burst(player.x,player.y,'#ff5b9f',12);updateHud();if(hp<=0){hp=0;updateHud();endGame();return}}
  for(let b of bullets){if(b.life>0&&Math.hypot(e.x-b.x,e.y-b.y)<e.r+4){b.life=0;e.hp--;burst(b.x,b.y,'#53efff',4);if(e.hp<=0){e.dead=true;score+=e.type==='brute'?35:15;burst(e.x,e.y,e.type==='brute'?'#ff5aa9':'#42eaff',14);if(Math.random()<.4)spawnShard();updateHud()}}}
 }
 enemies=enemies.filter(e=>!e.dead);
 for(let s of shards){s.phase+=.07;if(Math.hypot(s.x-player.x,s.y-player.y)<s.r+15){s.got=true;score+=10;hp=Math.min(100,hp+2);burst(s.x,s.y,'#ffe078',12);updateHud()}}
 shards=shards.filter(s=>!s.got);while(shards.length<5)spawnShard();
 for(let p of particles){p.x+=p.vx;p.y+=p.vy;p.vx*=.97;p.vy*=.97;p.life--}particles=particles.filter(p=>p.life>0);
}
function draw(){
 ctx.clearRect(0,0,W,H);ctx.fillStyle='#050b16';ctx.fillRect(0,0,W,H);
 ctx.strokeStyle='#10283a';ctx.lineWidth=1;for(let x=0;x<W;x+=40){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}for(let y=0;y<H;y+=40){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
 for(let i=0;i<70;i++){let x=(i*137)%W,y=(i*83)%H;ctx.fillStyle='#7bcde0';ctx.globalAlpha=.12+(Math.sin(frame*.02+i)*.08);ctx.fillRect(x,y,2,2)}ctx.globalAlpha=1;
 for(let s of shards){let pulse=1+Math.sin(s.phase)*.18;ctx.save();ctx.translate(s.x,s.y);ctx.rotate(s.phase*.4);ctx.shadowBlur=22;ctx.shadowColor='#ffdc68';ctx.fillStyle='#ffe58a';ctx.beginPath();ctx.moveTo(0,-s.r*pulse);ctx.lineTo(s.r*.7,0);ctx.lineTo(0,s.r*pulse);ctx.lineTo(-s.r*.7,0);ctx.closePath();ctx.fill();ctx.restore()}
 for(let b of bullets){ctx.shadowBlur=15;ctx.shadowColor='#55edff';ctx.fillStyle='#d9fcff';ctx.beginPath();ctx.arc(b.x,b.y,3.2,0,Math.PI*2);ctx.fill()}ctx.shadowBlur=0;
 for(let e of enemies){ctx.save();ctx.translate(e.x,e.y);ctx.rotate(e.phase);ctx.shadowBlur=20;ctx.shadowColor=e.type==='brute'?'#ff4b9d':'#ff755c';ctx.strokeStyle=e.type==='brute'?'#ff55a8':'#ff866d';ctx.lineWidth=3;ctx.fillStyle='#281323';ctx.beginPath();for(let i=0;i<6;i++){let a=i*Math.PI/3;let r=e.r*(i%2?0.78:1.15);ctx.lineTo(Math.cos(a)*r,Math.sin(a)*r)}ctx.closePath();ctx.fill();ctx.stroke();ctx.shadowBlur=0;ctx.fillStyle='#fff0f4';ctx.fillRect(-3,-3,6,6);ctx.restore();if(e.type==='brute'){ctx.fillStyle='#45213a';ctx.fillRect(e.x-17,e.y-27,34,4);ctx.fillStyle='#ff65b1';ctx.fillRect(e.x-17,e.y-27,34*(e.hp/e.max),4)}}
 for(let p of particles){ctx.globalAlpha=p.life/p.max;ctx.fillStyle=p.color;ctx.fillRect(p.x,p.y,3,3)}ctx.globalAlpha=1;
 ctx.save();ctx.translate(player.x,player.y);ctx.rotate(player.a);ctx.shadowBlur=25;ctx.shadowColor='#43eaff';ctx.fillStyle=invuln>0&&frame%6<3?'#ffffff':'#48eaff';ctx.strokeStyle='#d8fdff';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(19,0);ctx.lineTo(-12,-11);ctx.lineTo(-7,0);ctx.lineTo(-12,11);ctx.closePath();ctx.fill();ctx.stroke();ctx.shadowBlur=0;ctx.fillStyle='#0b3040';ctx.beginPath();ctx.arc(-3,0,4,0,Math.PI*2);ctx.fill();ctx.restore();
 ctx.strokeStyle='#24556a';ctx.lineWidth=2;ctx.strokeRect(8,8,W-16,H-16);
}
function loop(t){if(!running||paused)return;let dt=Math.min(40,t-last);last=t;update();draw();if(running)requestAnimationFrame(loop)}
canvas.addEventListener('pointermove',e=>{let r=canvas.getBoundingClientRect();pointer.x=(e.clientX-r.left)*W/r.width;pointer.y=(e.clientY-r.top)*H/r.height});
canvas.addEventListener('pointerdown',e=>{pointer.down=true;canvas.setPointerCapture(e.pointerId)});
canvas.addEventListener('pointerup',()=>pointer.down=false);canvas.addEventListener('pointercancel',()=>pointer.down=false);
window.addEventListener('keydown',e=>{let k=e.key.length===1?e.key.toLowerCase():e.key;if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight',' '].includes(k))e.preventDefault();keys[k]=true;if(k==='Shift')dash();if(k==='p'||k==='P')pause()});
window.addEventListener('keyup',e=>{let k=e.key.length===1?e.key.toLowerCase():e.key;keys[k]=false});
document.querySelectorAll('[data-key]').forEach(b=>{let k=b.dataset.key;b.addEventListener('pointerdown',e=>{e.preventDefault();keys[k]=true});['pointerup','pointerleave','pointercancel'].forEach(ev=>b.addEventListener(ev,()=>keys[k]=false))});
document.getElementById('touchfire').addEventListener('pointerdown',e=>{e.preventDefault();keys.f=true});['pointerup','pointerleave','pointercancel'].forEach(ev=>document.getElementById('touchfire').addEventListener(ev,()=>keys.f=false));
document.getElementById('start').onclick=startGame;
reset();draw();
})();
</script>
</body>
</html>
"""

components.html(game, height=790, scrolling=False)

st.markdown("""
<div class="info">NEON//RELIC · ARENA PROTOCOL &nbsp;|&nbsp; BUILT FOR KEYBOARD + TOUCH &nbsp;|&nbsp; YOUR RECORD SAVES ON THIS DEVICE</div>
""", unsafe_allow_html=True)

