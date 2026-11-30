"""Build both versions of the Henderson tour from tour.py.
   v3/artifact/index.html  — Claude artifact (audio served alongside)
   v3/web/                 — website + installable app (manifest, service worker, icons)
Usage: python3 make_site.py"""
import json, os, shutil, html
from tour import ALL, EXTRA, SECTIONS
from visit_info import VISIT
from things_to_do import THINGS

# Google Form pre-filled link; the stop is appended to it on each stop page.
# GoatCounter account (anonymous, cookie-free visit counts): https://historic-henderson.goatcounter.com
GOATCOUNTER = "historic-henderson"
SUGGEST_URL = "https://docs.google.com/forms/d/e/1FAIpQLSc1IK3muG_7dr9ydm2hE31c2ZPe62aEvZ38hz385lx1rSWHCQ/viewform?usp=pp_url&entry.371547179="
TOWN = "Henderson, MN 56044"

# ---- schematic map coordinates (north up, river on the right/east, not to scale) ----
# Main Street stops are spaced evenly in walking order; cross streets fall between them.
MAIN_Y = 360; GAP = 46
def first_num(st):
    a = st["addr"].split(" ")[0]
    return int(a.split("–")[0]) if a[0].isdigit() else (100 if st["slug"] == "river-levee" else 0)
seq = sorted([st for st in ALL if st["sec"] == "main" or st["slug"] == "700-main"], key=first_num)
MX = {st["slug"]: 1120 - i * GAP for i, st in enumerate(seq)}
STX = {}
for k in range(2, 9):
    east = [MX[st["slug"]] for st in seq if first_num(st) < k * 100]
    west = [MX[st["slug"]] for st in seq if first_num(st) >= k * 100]
    STX[k] = (min(east) + max(west)) / 2 if east and west else (min(east) - GAP / 2 - 10 if east else max(west) + GAP)
def sx(k): return STX[k]
def ns_y(a, north): return MAIN_Y - (a / 100) * 70 * (1 if north else -1)
POS = {}
for st in seq:
    n = first_num(st)
    side = 0 if st["slug"] == "river-levee" else (1 if n % 2 else -1)
    if st["slug"] == "600-block": side = 1
    POS[st["slug"]] = (MX[st["slug"]], MAIN_Y + side * 30)
POS.update({
 "fire-hall": (sx(5) - 30, MAIN_Y - 95), "dakota-exile": (sx(5) + 75, MAIN_Y - 95), "bender-park": (sx(3) + 40, MAIN_Y - 125),
 "hummingbird-garden": (sx(3) + 80, MAIN_Y - 170), "library": (sx(6) - 22, ns_y(110, False)), "hummingbird-center": (sx(6) - 22, ns_y(209, False)),
 "allanson-park": (sx(5) - 45, ns_y(430, False)), "1900-building": (sx(8) - 24, ns_y(127, True)), "veterans-memorial": (sx(8) + 22, ns_y(330, True)),
 "brown-monument": (sx(8) - 70, ns_y(380, True)),
 "100-n-eighth": (sx(8) + 24, MAIN_Y - 62), "104-n-eighth": (sx(8) + 24, MAIN_Y - 110),
 "110-n-sixth": (sx(6) + 24, MAIN_Y - 75), "208-n-sixth": (sx(6) + 24, MAIN_Y - 135), "212-n-sixth": (sx(6) + 24, MAIN_Y - 185),
 "111-n-fifth": (sx(5) - 24, MAIN_Y - 140), "204-n-fifth": (sx(5) + 24, MAIN_Y - 165), "208-n-fifth": (sx(5) + 24, MAIN_Y - 210),
})
for st in ALL:
    if st["slug"] in POS: continue
    a, rest = st["addr"].split(" ", 1)
    n = int(a.split("–")[0])
    street = {"Third": 3, "Fourth": 4, "Fifth": 5, "Sixth": 6, "Eighth": 8}[rest.split()[1]]
    POS[st["slug"]] = (sx(street) + (22 if n % 2 == 0 else -22), ns_y(n, rest.startswith("N")))

MINX = min(v[0] for v in POS.values()) - 70
VBW = 1230 - MINX
def gmaps(st):
    q = st.get("maplabel") or f"{st['addr']}, {TOWN}"
    return "https://www.google.com/maps/dir/?api=1&travelmode=walking&destination=" + q.replace(" ", "+").replace("&", "and").replace(",", "%2C").replace("–", "-")

data = []
for st in ALL:
    x, y = POS[st["slug"]]
    data.append(dict(code=st["code"], sec=st["sec"], slug=st["slug"], name=st["name"], addr=st["addr"], built=st.get("built", ""),
                     where=st.get("where", ""), private=st["private"], today=st["today"], script=st["script"], nxt=st.get("nxt", ""),
                     audio=f"audio/{st['slug']}.mp3", map=gmaps(st), x=round(x), y=round(y)))
extra = {e["slug"]: dict(name=e["name"], script=e["script"], audio=f"audio/{e['slug']}.mp3") for e in EXTRA}
secs = [dict(key=k, title=t, sub=s, pre=p) for k, t, s, p, _ in SECTIONS]

ROADS = (f'<line x1="{MINX+20:.0f}" y1="360" x2="1170" y2="360" class="mainst"/>'
         f'<text x="{(sx(5)+sx(4))/2:.0f}" y="364.5" class="road" text-anchor="middle">MAIN ST · HWY 19</text>'
         f'<line x1="{sx(6)+40:.0f}" y1="265" x2="{sx(2):.0f}" y2="265" class="st"/><text x="{sx(4)+12:.0f}" y="257" class="sl">Market St</text>'
         f'<path d="M{sx(8):.0f} 300 C {sx(8)-20:.0f} 240, {sx(8)-50:.0f} 200, {sx(8)-80:.0f} 150" class="st" fill="none"/><text x="{sx(8)-110:.0f}" y="138" class="sl">Fort Rd</text>'
         f'<text x="{MINX+10:.0f}" y="710" class="sl">N ↑ · not to scale · scroll sideways</text>')
STREETS = "".join(
    f'<line x1="{sx(k):.0f}" y1="20" x2="{sx(k):.0f}" y2="700" class="st"/><text x="{sx(k)+6:.0f}" y="40" class="sl">{["","","2nd","3rd","4th","5th","6th","7th","8th"][k]}</text>'
    for k in range(2, 9))

CSS = r"""
:root{--paper:#F6F1E7;--card:#FFFDF8;--ink:#231C17;--muted:#5C534B;--brick:#8A3A28;--brick-d:#64271A;--tan:#EBDDC6;--line:#D8C9B0;--teal:#2D5E63;--olive:#4F5C2C;--plum:#6B3F5E}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:18px;line-height:1.55;-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:17px}
main{max-width:580px;margin:0 auto;padding:16px 18px 64px}
h1,h2,h3,.serif{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;margin:0;line-height:1.12;font-weight:700}
a{color:var(--brick)}
.kicker{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--brick)}
.top{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:4px 0 12px;border-bottom:2px solid var(--ink);margin-bottom:16px}
.top a{font-weight:700;text-decoration:none;font-size:15px;padding:10px 2px}
.tabs{display:flex;gap:5px}
.tabs a{padding:8px 10px;border-radius:999px;background:var(--tan);color:var(--ink);white-space:nowrap;font-size:14px}
.top>a{white-space:nowrap}
.tabs a.on{background:var(--ink);color:#fff}
.badge{display:inline-flex;align-items:center;justify-content:center;min-width:44px;height:44px;padding:0 6px;border-radius:22px;background:var(--brick);color:#fff;font:700 15px system-ui,sans-serif;flex:none}
.badge.beyond{background:var(--olive)} .badge.homes{background:var(--plum)}
.hero{display:flex;gap:14px;align-items:flex-start;margin:6px 0 4px}
.hero h1{font-size:30px}
.meta{color:var(--muted);font-weight:600;font-size:15px;margin:4px 0 16px}
.player{background:var(--brick);color:#fff;border-radius:16px;padding:16px;display:flex;align-items:center;gap:14px}
.player.beyond{background:var(--olive)} .player.homes{background:var(--plum)}
.play{width:64px;height:64px;border-radius:50%;border:0;background:#fff;color:var(--ink);display:flex;align-items:center;justify-content:center;cursor:pointer;flex:none}
.play:focus-visible{outline:3px solid #fff;outline-offset:3px}
.play svg{width:28px;height:28px}
.ptext{flex:1;min-width:0}
.ptitle{font-weight:700;font-size:16px}
.bar{height:8px;background:rgba(255,255,255,.3);border-radius:4px;margin:10px 0 6px;overflow:hidden;cursor:pointer}
.bar i{display:block;height:100%;width:0;background:#fff}
.time{font-size:13.5px;opacity:.92;font-variant-numeric:tabular-nums;display:flex;justify-content:space-between}
.time button{background:none;border:1px solid rgba(255,255,255,.6);color:#fff;border-radius:999px;font-size:12.5px;padding:1px 9px;cursor:pointer}
.card{background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:15px 17px;margin-top:16px}
.today{border-color:var(--teal);border-width:2px}
.today .kicker{color:var(--teal)}
.today h3{font-size:21px;margin:5px 0 2px}
.today .kind{color:var(--muted);font-weight:600;font-size:15px}
.today p{margin:8px 0 0}
.phone{display:inline-block;margin-top:8px;font-weight:700;color:var(--teal)}
.private{border-color:var(--plum)} .private .kicker{color:var(--plum)}
details summary{cursor:pointer;font-weight:700;color:var(--brick);padding:4px 0;list-style:none}
details summary::-webkit-details-marker{display:none}
details summary::before{content:"+ "} details[open] summary::before{content:"– "}
.transcript p{margin:10px 0 0;font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:17.5px}
.next{margin-top:16px;padding:12px 15px;border-left:4px solid var(--ink);background:var(--tan);border-radius:0 10px 10px 0;font-size:15.5px}
.nav{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
.btn{display:flex;align-items:center;justify-content:center;min-height:52px;padding:10px 14px;border-radius:12px;font-weight:700;text-decoration:none;text-align:center;border:0;font-size:16px;cursor:pointer}
.btn.primary{background:var(--ink);color:#fff} .btn.secondary{background:var(--tan);color:var(--ink)} .btn.full{grid-column:1/-1}
.intro h1{font-size:42px;color:var(--brick);margin:8px 0 8px}
.intro p{margin:0 0 10px}
.list{list-style:none;padding:0;margin:14px 0 0;display:flex;flex-direction:column;gap:9px}
.list a{display:flex;gap:13px;align-items:center;background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:11px 13px;text-decoration:none;color:var(--ink);min-height:64px}
.list b{display:block;font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:18.5px;line-height:1.15}
.list .sub{display:block;color:var(--muted);font-size:14px;font-weight:600}
.sech{font-size:26px;margin:28px 0 2px;padding-top:16px;border-top:2px solid var(--ink)}
.secsub{margin:0;color:var(--muted);font-size:15.5px}
.foot{margin-top:30px;font-size:13.5px;color:var(--muted)}
.mapwrap{background:var(--card);border:1.5px solid var(--line);border-radius:14px;overflow-x:auto;overflow-y:hidden;margin-top:12px;-webkit-overflow-scrolling:touch}
svg.map{display:block;max-width:none;width:1100px;height:auto}
.map .road{font:700 11px system-ui,sans-serif;fill:#fff;letter-spacing:.08em}
.map .st{stroke:#CDBFA6;stroke-width:6}
.map .mainst{stroke:#B89F7E;stroke-width:12}
.map .sl{font:700 16px system-ui,sans-serif;fill:#8B7B66}
.map .river{fill:#C9DCDD}
.map .lbl{font:700 17px system-ui,sans-serif;fill:#5C534B}
.map .dot circle{stroke:#fff;stroke-width:2.5;cursor:pointer}
.map .dot text{font:700 13px system-ui,sans-serif;fill:#fff;pointer-events:none}
.map .dot.main circle{fill:var(--brick)} .map .dot.beyond circle{fill:var(--olive)} .map .dot.homes circle{fill:var(--plum)}
.map .dot.here circle{stroke:var(--ink);stroke-width:4}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:14px;color:var(--muted);margin:10px 2px 0}
.legend i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.install{display:none;margin-top:14px}
.list .item{display:flex;gap:13px;align-items:center;background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:11px 13px;min-height:64px}
.vlist{margin:0;padding-left:20px}.vlist li{margin:6px 0;line-height:1.5}
@media (prefers-reduced-motion:no-preference){.list a,.btn{transition:transform .08s} .list a:active,.btn:active{transform:scale(.98)}}
"""

JS = r"""
const VISIT=%VISIT%, THINGS=%THINGS%, SECS=%SECS%, STOPS=%DATA%, EXTRA=%EXTRA%, SUGGEST=%SUGGEST%;
const by=Object.fromEntries(STOPS.map(s=>[s.slug,s]));
const app=document.getElementById('app'), audio=document.getElementById('audio');
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const PLAY='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
const PAUSE='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>';
let rate=1;
function fmt(t){if(!isFinite(t))return'0:00';const m=Math.floor(t/60),s=Math.floor(t%60);return m+':'+String(s).padStart(2,'0')}
function player(src,title,cls){return `<div class="player ${cls||''}"><button class="play" id="pb" aria-label="Play ${esc(title)}">${PLAY}</button>
 <div class="ptext"><div class="ptitle">${esc(title)}</div><div class="bar" id="bar" role="slider" aria-label="Seek"><i id="fill"></i></div>
 <div class="time"><span id="tm">0:00</span><button id="sp" aria-label="Playback speed">${rate}×</button></div></div></div>`}
function wire(src){
 const pb=document.getElementById('pb'),fill=document.getElementById('fill'),tm=document.getElementById('tm'),bar=document.getElementById('bar'),sp=document.getElementById('sp');
 if(!audio.src.endsWith(src)){audio.pause();audio.src=src;}
 const upd=()=>{fill.style.width=(audio.duration?audio.currentTime/audio.duration*100:0)+'%';tm.textContent=fmt(audio.currentTime)+' / '+fmt(audio.duration);pb.innerHTML=audio.paused?PLAY:PAUSE;pb.setAttribute('aria-label',audio.paused?'Play':'Pause')};
 audio.ontimeupdate=upd;audio.onplay=upd;audio.onpause=upd;audio.onloadedmetadata=upd;audio.onended=upd;
 pb.onclick=()=>{audio.paused?audio.play().catch(()=>{}):audio.pause()};
 bar.onclick=e=>{const r=bar.getBoundingClientRect();if(audio.duration)audio.currentTime=(e.clientX-r.left)/r.width*audio.duration};
 sp.onclick=()=>{rate=rate===1?1.25:rate===1.25?1.5:1;audio.playbackRate=rate;sp.textContent=rate+'×'};
 audio.playbackRate=rate;upd();
}
function topbar(active){return `<div class="top"><a href="#">Henderson</a><nav class="tabs"><a href="#" class="${active==='list'?'on':''}">Stops</a><a href="#map" class="${active==='map'?'on':''}">Map</a><a href="#visit" class="${active==='visit'?'on':''}">Visit</a><a href="#do" class="${active==='do'?'on':''}">To do</a></nav></div>`}
function mapSvg(here){
 const dots=STOPS.map(s=>`<a href="#${s.slug}" class="dot ${s.sec} ${s.slug===here?'here':''}" aria-label="${esc(s.code+' '+s.name)}"><circle cx="${s.x}" cy="${s.y}" r="${s.slug===here?21:17}"/><text x="${s.x}" y="${s.y+4.5}" text-anchor="middle">${s.code}</text></a>`).join('');
 return `<div class="mapwrap"><svg class="map" viewBox="%VBX% 0 %VBW% 720" width="%VBW%" height="720" role="img" aria-label="Schematic map of tour stops">
 <path class="river" d="M1190 0 C 1150 200, 1190 460, 1160 720 L1220 720 L1220 0Z"/><text x="1196" y="120" class="lbl" transform="rotate(90 1196 120)">Minnesota River</text>
 %STREETS%%ROADS%${dots}</svg></div>
 <div class="legend"><span><i style="background:var(--brick)"></i>Main Street</span><span><i style="background:var(--olive)"></i>Beyond Main</span><span><i style="background:var(--plum)"></i>Historic Homes</span></div>`}
function home(){
 const w=EXTRA.welcome;
 let h=topbar('list')+`<section class="intro"><div class="kicker">Self-guided audio walking tour</div><h1>Historic Henderson</h1>
 <p>Walk the brick blocks of a river town founded in 1852. Tap a stop to listen, or scan the sign at each building.</p></section>`+player(w.audio,'Start here: Welcome to Henderson')+`<a class="btn secondary full" style="margin-top:12px" href="#visit">Plan your visit: time, parking, restrooms</a>`;
 for(const sec of SECS){h+=`<h2 class="sech">${esc(sec.title)}</h2><p class="secsub">${esc(sec.sub)}</p><ul class="list">`+
   STOPS.filter(s=>s.sec===sec.key).map(s=>`<li><a href="#${s.slug}"><span class="badge ${s.sec}">${s.code}</span><span><b>${esc(s.name)}</b><span class="sub">${esc(s.addr)}${s.private?' · private':''}</span></span></a></li>`).join('')+'</ul>'}
 h+=`<h2 class="sech">Before you go</h2><p class="secsub">A closing thought about Main Street.</p><ul class="list"><li><a href="#thanks"><span class="badge">♥</span><span><b>The Third Place</b><span class="sub">Closing story</span></span></a></li></ul>`;
 h+=foot();app.innerHTML=h;wire(w.audio);
}
function foot(){return `<p class="foot">Narration is AI-generated. History drawn from local newspapers and Henderson histories; business details change, so call ahead. Visits are counted anonymously, with no cookies.${SUGGEST?` Spot a mistake or know more? <a href="${SUGGEST}" target="_blank" rel="noopener">Suggest a correction</a>.`:''}</p><div class="install" id="inst"><button class="btn secondary full" id="instb">Install this tour on your phone</button></div>`}
function thanks(){const t=EXTRA.thanks;app.innerHTML=topbar('')+`<div class="hero"><span class="badge">♥</span><div><div class="kicker">Closing story</div><h1>${esc(t.name)}</h1></div></div><div class="meta">&nbsp;</div>`+player(t.audio,t.name)+
 `<div class="card"><details><summary>Read the story</summary><div class="transcript">${t.script.map(p=>`<p>${esc(p)}</p>`).join('')}</div></details></div><div class="nav"><a class="btn primary full" href="#">All stops</a></div>`+foot();wire(t.audio)}
function stop(s){
 const list=STOPS.filter(x=>x.sec===s.sec),i=list.indexOf(s),prev=list[i-1],next=list[i+1];
 const t=s.today;
 let today=t?`<div class="card today"><div class="kicker">Here today</div><h3>${esc(t.name)}</h3><div class="kind">${esc(t.kind)}</div>${t.blurb?`<p>${esc(t.blurb)}</p>`:''}${t.phone?`<a class="phone" href="tel:${t.phone.replace(/\D/g,'')}">Call ${esc(t.phone)}</a>`:''}</div>`:'';
 if(s.private)today+=`<div class="card private"><div class="kicker">Private home</div><p style="margin:6px 0 0">Please enjoy this house from the sidewalk and respect the owners' privacy.</p></div>`;
 app.innerHTML=topbar('')+`<div class="hero"><span class="badge ${s.sec}">${s.code}</span><div><div class="kicker">${esc(SECS.find(x=>x.key===s.sec).title)}</div><h1>${esc(s.name)}</h1></div></div>
 <div class="meta">${esc(s.addr)}${s.built?' · '+esc(s.built):''}${s.where?'<br>'+esc(s.where):''}</div>`+player(s.audio,'Listen to the story',s.sec)+today+
 `<div class="card"><details><summary>Read the story</summary><div class="transcript">${s.script.map(p=>`<p>${esc(p)}</p>`).join('')}</div></details></div>`+
 (s.nxt?`<div class="next"><b>Next:</b> ${esc(s.nxt)}</div>`:'')+
 `<div class="nav">${prev?`<a class="btn secondary" href="#${prev.slug}">← ${prev.code}</a>`:'<span></span>'}${next?`<a class="btn primary" href="#${next.slug}">${next.code} →</a>`:`<a class="btn primary" href="#">All stops</a>`}
 <a class="btn secondary full" href="${s.map}" target="_blank" rel="noopener">Walking directions (Google Maps)</a><a class="btn secondary full" href="#map/${s.slug}">Show on map</a>${SUGGEST?`<a class="btn secondary full" href="${SUGGEST}${encodeURIComponent(s.code+' · '+s.name+' ('+s.addr+')')}" target="_blank" rel="noopener">Suggest a correction for this stop</a>`:''}</div>`+foot();
 wire(s.audio);
}
function mapView(here){setTimeout(()=>{const w=document.querySelector('.mapwrap');if(!w)return;const s=by[here];const x=s?s.x:700;w.scrollLeft=Math.max(0,(x-(%VBX%))*1100/%VBW%-w.clientWidth/2)},0);app.innerHTML=topbar('map')+`<div class="kicker">Map</div><h1 class="serif" style="font-size:30px;margin:4px 0">Tour map</h1><p class="secsub">Tap a numbered dot to open that stop. Main Street runs from the river (east) to the Outpost (west).</p>`+mapSvg(here)+foot()}
function md(t){return esc(t).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>')}
function visit(){app.innerHTML=topbar('visit')+`<div class="kicker">Before you go</div><h1 class="serif" style="font-size:34px;margin:4px 0 6px">Plan your visit</h1><p class="secsub">Everything you need for a good walk in Henderson.</p>`+
 VISIT.map(([h,items])=>`<div class="card"><h3 class="serif" style="font-size:22px;margin:0 0 6px">${esc(h)}</h3><ul class="vlist">${items.map(i=>`<li>${md(i)}</li>`).join('')}</ul></div>`).join('')+
 `<div class="nav"><a class="btn primary full" href="#">See all stops</a><a class="btn secondary full" href="#map">Open the map</a></div>`+foot()}
function todo(){app.innerHTML=topbar('do')+`<div class="kicker">While you're here</div><h1 class="serif" style="font-size:34px;margin:4px 0 6px">Things to do</h1><p class="secsub">Places to eat, shop and explore along the tour and nearby. Hours change, so call ahead.</p>`+
 THINGS.map(([h,items])=>`<h2 class="sech" style="font-size:23px">${esc(h)}</h2><ul class="list">`+items.map(t=>{const st=t.stop&&by[t.stop];const href=st?`#${t.stop}`:(t.url||'');const ext=!st&&t.url;
  const inner=`${st?`<span class="badge ${st.sec}">${st.code}</span>`:''}<span><b>${esc(t.name)}</b><span class="sub" style="font-weight:400;color:var(--ink)">${esc(t.what)}</span><span class="sub">${esc(t.where)}${ext?' · website ↗':''}</span></span>`;
  return `<li>${href?`<a href="${href}"${ext?' target="_blank" rel="noopener"':''}>${inner}</a>`:`<div class="item">${inner}</div>`}</li>`}).join('')+'</ul>').join('')+
 `<div class="nav"><a class="btn primary full" href="#visit">Plan your visit</a></div>`+foot()}
function route(){
 const h=decodeURIComponent(location.hash.slice(1));
 if(h==='map'||h.startsWith('map/'))mapView(h.split('/')[1]);else if(h==='thanks')thanks();else if(h==='visit')visit();else if(h==='do')todo();else if(by[h])stop(by[h]);else home();
 window.scrollTo(0,0);setupInstall();track(h);
}
function track(h){try{const g=window.goatcounter;if(!g||!g.count)return;const key=(h||'home').split('/')[0];
 const name=by[key]?by[key].code+' · '+by[key].name:({home:'Home',map:'Map',visit:'Plan your visit',do:'Things to do',thanks:'Closing story'}[key]||key);
 g.count({path:'/'+key,title:name})}catch(e){}}
let deferred=null;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;setupInstall()});
function setupInstall(){const d=document.getElementById('inst');if(!d||!deferred)return;d.style.display='block';document.getElementById('instb').onclick=async()=>{deferred.prompt();deferred=null;d.style.display='none'}}
window.addEventListener('hashchange',route);route();
"""

def page(pwa):
    js = (JS.replace("%VISIT%", json.dumps(VISIT, ensure_ascii=False)).replace("%THINGS%", json.dumps(THINGS, ensure_ascii=False)).replace("%SECS%", json.dumps(secs)).replace("%DATA%", json.dumps(data, ensure_ascii=False))
            .replace("%EXTRA%", json.dumps(extra, ensure_ascii=False)).replace("%SUGGEST%", json.dumps(SUGGEST_URL))
            .replace("%STREETS%", STREETS).replace("%ROADS%", ROADS).replace("%VBX%", f"{MINX:.0f}").replace("%VBW%", f"{VBW:.0f}").replace("</", "<\\/"))
    head = ""
    if pwa:
        head = ('<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#8A3A28">'
                '<link rel="apple-touch-icon" href="icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes">')
        js += "\nif('serviceWorker' in navigator){navigator.serviceWorker.register('sw.js').catch(()=>{})}"
        if GOATCOUNTER:
            head += (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" data-goatcounter-settings=\'{{"no_onload":true}}\' '
                     'async src="https://gc.zgo.at/count.js" onload="window.track&&track(decodeURIComponent(location.hash.slice(1)))"></script>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Historic Henderson Walking Tour</title>
<meta name="description" content="A self-guided audio walking tour of historic Henderson, Minnesota: Main Street, parks and churches, and historic homes.">{head}
<style>{CSS}</style></head><body><main id="app"></main><audio id="audio" preload="none"></audio>
<script>{js}</script></body></html>"""

def icon(path, size):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (size, size), "#8A3A28"); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(size * .5))
    except Exception: f = ImageFont.load_default()
    d.text((size / 2, size * .47), "H", fill="#F6F1E7", font=f, anchor="mm")
    d.rectangle([size * .22, size * .78, size * .78, size * .8], fill="#F6F1E7")
    im.save(path)

if __name__ == "__main__":
    # Builds the live site in the repository root (one folder up from source/).
    import hashlib
    web = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    html = page(True)
    open(f"{web}/index.html", "w").write(html)
    if not os.path.exists(f"{web}/icon-192.png"):
        icon(f"{web}/icon-192.png", 192); icon(f"{web}/icon-512.png", 512)
    files = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png"] + [f"audio/{f}" for f in sorted(os.listdir(f"{web}/audio"))]
    h = hashlib.sha256(html.encode())
    for f in files[5:]: h.update(open(f"{web}/{f}", "rb").read())
    V = "henderson-" + h.hexdigest()[:10]   # changes whenever the page or any narration changes, so phones refresh
    open(f"{web}/sw.js", "w").write(f"""// Offline support: cache the page and all narration so the tour works with weak signal.
const V='{V}';const FILES={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.slice(0,5)).then(()=>Promise.allSettled(FILES.slice(5).map(f=>c.add(f))))));self.skipWaiting()}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))));self.clients.claim()}});
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;const u=new URL(e.request.url);
 // The page itself: try the network first so updates show right away; fall back to the saved copy offline.
 if(e.request.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('index.html')||u.pathname.endsWith('sw.js')){{
  e.respondWith(fetch(e.request).then(r=>{{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}}).catch(()=>caches.match(e.request,{{ignoreSearch:true}})));return}}
 // Narration and icons: use the saved copy, so stories play with no signal.
 e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request)))}});
""")
    print("built", len(data), "stops; cache", V)
