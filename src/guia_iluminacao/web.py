"""Trilingual page for ARA 1086 (EN default, PT, ES)."""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1086 — Public Lighting Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 10% -10%,#5c3d08,transparent),radial-gradient(820px 520px at 112% 112%,#3d2805,transparent),#171106;color:#fff8ec}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffe9c4;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ffb340,#ffd23f);color:#33210a}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#eed9b0;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.roads{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}
.road{border-radius:22px;padding:18px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.16);cursor:pointer;text-align:left;color:inherit;font:inherit}
.road.sel{border-color:#ffb340;background:rgba(255,179,64,.14)}
.road .bulb{width:30px;height:30px;border-radius:50%;background:#ffb340;box-shadow:0 0 24px 6px rgba(255,179,64,.5);margin-bottom:10px}
.road b{font-size:20px;display:block}.road span{color:#e8d5a8}
.controls{display:flex;flex-wrap:wrap;gap:22px;align-items:center;margin-top:20px}
.controls label{font-weight:700}.controls output{color:#ffb340;font-size:20px}
input[type=range]{width:min(420px,80vw);accent-color:#ffb340;height:28px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin-top:18px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:18px}
.stat small{color:#ffb340;font-weight:800;letter-spacing:.08em}.stat b{display:block;font-size:36px;margin-top:6px}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px}
textarea{width:100%;min-height:110px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#1c1406;color:#fff8ec;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#ffb340,#ffd23f);color:#33210a;cursor:pointer;margin-top:12px}
.note{color:#e2cd9c;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1086</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><h2 data-i18n="choose"></h2>
<div class="roads" id="roads"></div>
<div class="controls">
<label><span data-i18n="length"></span> <output id="o-len"></output><br><input type="range" id="len" min="100" max="5000" step="50" value="1200"></label>
<label><span data-i18n="sides"></span><br><span class="pill"><button id="side1">1</button><button id="side2">2</button></span></label>
</div></section>
<section class="stats">
<div class="stat"><small data-i18n="led"></small><b id="r-led">–</b></div>
<div class="stat"><small data-i18n="spacing"></small><b id="r-spacing">–</b></div>
<div class="stat"><small data-i18n="poles"></small><b id="r-poles">–</b></div>
<div class="stat"><small data-i18n="kwhyear"></small><b id="r-kwh">–</b></div></section>
<section class="card"><h2 data-i18n="estimate"></h2><div id="rows"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="guide_btn"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Public Lighting Guide",subtitle:"A practical guide to street lighting choices: pick the road type and length, and get LED wattage, pole spacing and honest estimates — private and offline.",choose:"Choose the road type",length:"Street length",sides:"Sides lit",led:"RECOMMENDED LED",spacing:"POLE SPACING",poles:"POLES NEEDED",kwhyear:"KWH / YEAR",estimate:"Estimate for your street",try:"Guide via the API",tryhint:"Paste JSON like the example and get the same recommendation from the local API.",guide_btn:"Get guide",limits:"Honest limits: an illustrative rule table for early decisions, with made-up tariff and install costs. It does not replace official lighting standards, the utility or a licensed lighting designer.",arterial:"Arterial avenue",collector:"Collector street",local:"Local street",pedestrian:"Pedestrian path",target:"target",height:"pole height",energy_cost:"Energy cost / year",install:"Install estimate",co2:"CO₂ / year",pernight:"kWh/night",ok:"Guide updated.",err:"Invalid JSON or parameters."},
pt:{title:"Guia de Iluminação Pública",subtitle:"Guia prático de escolhas de iluminação pública: escolha o tipo de via e o comprimento e receba potência do LED, espaçamento dos postes e estimativas honestas — privado e offline.",choose:"Escolha o tipo de via",length:"Comprimento da via",sides:"Lados iluminados",led:"LED RECOMENDADO",spacing:"ESPAÇAMENTO",poles:"POSTES NECESSÁRIOS",kwhyear:"KWH / ANO",estimate:"Estimativa para sua via",try:"Guia pela API",tryhint:"Cole JSON como o exemplo e receba a mesma recomendação da API local.",guide_btn:"Consultar guia",limits:"Limites honestos: tabela de regras ilustrativa para decisões iniciais, com tarifa e custo de instalação fictícios. Não substitui normas oficiais de iluminação, a concessionária nem projetista habilitado.",arterial:"Avenida arterial",collector:"Via coletora",local:"Rua local",pedestrian:"Caminho de pedestres",target:"meta",height:"altura do poste",energy_cost:"Custo de energia / ano",install:"Estimativa de instalação",co2:"CO₂ / ano",pernight:"kWh/noite",ok:"Guia atualizado.",err:"JSON ou parâmetros inválidos."},
es:{title:"Guía de Alumbrado Público",subtitle:"Guía práctica de decisiones de alumbrado público: elige el tipo de vía y la longitud y recibe potencia LED, distancia entre postes y estimaciones honestas — privado y sin conexión.",choose:"Elige el tipo de vía",length:"Longitud de la vía",sides:"Lados iluminados",led:"LED RECOMENDADO",spacing:"DISTANCIA ENTRE POSTES",poles:"POSTES NECESARIOS",kwhyear:"KWH / AÑO",estimate:"Estimación para tu vía",try:"Guía mediante la API",tryhint:"Pega JSON como el ejemplo y recibe la misma recomendación de la API local.",guide_btn:"Consultar guía",limits:"Límites honestos: tabla de reglas ilustrativa para decisiones iniciales, con tarifa y costo de instalación ficticios. No sustituye las normas oficiales de alumbrado, la empresa eléctrica ni un proyectista habilitado.",arterial:"Avenida arterial",collector:"Vía colectora",local:"Calle local",pedestrian:"Camino peatonal",target:"meta",height:"altura del poste",energy_cost:"Costo de energía / año",install:"Estimación de instalación",co2:"CO₂ / año",pernight:"kWh/noche",ok:"Guía actualizada.",err:"JSON o parámetros no válidos."}};
const SPEC={arterial:{lux:30,watts:150,height:12,spacing:38},collector:{lux:20,watts:100,height:10,spacing:32},local:{lux:12,watts:60,height:8,spacing:26},pedestrian:{lux:8,watts:35,height:5,spacing:18}};
let lang=localStorage.getItem("ara1086-lang")||"en"; if(!I18N[lang])lang="en";
let road="collector", sides=1;
function money(v){return v.toLocaleString(lang==="pt"?"pt-BR":lang,{maximumFractionDigits:0});}
function render(){const t=I18N[lang], s=SPEC[road], len=+document.getElementById("len").value;
 document.getElementById("roads").innerHTML=Object.keys(SPEC).map(k=>
  '<button class="road'+(k===road?" sel":"")+'" data-road="'+k+'"><div class="bulb"></div><b>'+t[k]+'</b><span>'+SPEC[k].watts+' W LED · '+SPEC[k].spacing+' m · '+t.target+' '+SPEC[k].lux+' lux</span></button>').join("");
 document.querySelectorAll("[data-road]").forEach(e=>e.onclick=()=>{road=e.dataset.road;render();});
 document.getElementById("o-len").textContent=len.toLocaleString()+" m";
 document.getElementById("side1").classList.toggle("on",sides===1);
 document.getElementById("side2").classList.toggle("on",sides===2);
 const poles=Math.max(1,Math.round(len/s.spacing))*sides;
 const kwhNight=poles*s.watts*11.5/1000;
 document.getElementById("r-led").textContent=s.watts+" W";
 document.getElementById("r-spacing").textContent=s.spacing+" m";
 document.getElementById("r-poles").textContent=poles;
 document.getElementById("r-kwh").textContent=money(kwhNight*365);
 document.getElementById("rows").innerHTML=
  '<div class="row"><span>'+t.height+'</span><strong>'+s.height+' m</strong></div>'+
  '<div class="row"><span>'+t.pernight+'</span><strong>'+kwhNight.toFixed(2)+' kWh</strong></div>'+
  '<div class="row"><span>'+t.energy_cost+'</span><strong>'+money(kwhNight*365*0.85)+'</strong></div>'+
  '<div class="row"><span>'+t.install+'</span><strong>'+money(poles*4200)+'</strong></div>'+
  '<div class="row"><span>'+t.co2+'</span><strong>'+money(kwhNight*365*0.09)+' kg</strong></div>';}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 render();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1086-lang",lang);apply();});
document.getElementById("len").oninput=render;
document.getElementById("side1").onclick=()=>{sides=1;render();};
document.getElementById("side2").onclick=()=>{sides=2;render();};
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/guide",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; const d=await r.json(); road=d.road_type; sides=d.sides;
 document.getElementById("len").value=d.length_m; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify({road_type:"collector",length_m:1200,sides:1},null,2);
apply();
</script></body></html>
"""
