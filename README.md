# SafeLagos 🚦
AI that predicts Lagos traffic jams and accidents BEFORE they happen.
The Problem
Every day in Lagos, millions of vehicles use the same few roads - Third Mainland Bridge, Ikorodu Road, Lekki-Epe, Apapa-Oshodi.
- Lagosians lose 3-4 hours daily in traffic
- LASTMA and FRSC only react AFTER accident happens
- No early warning system

What We Are Building
1. **SafeLagos App** - Live traffic: Red = Go-slow, Yellow = Moving small-small, Green = Free. Voice alerts in Pidgin, Yoruba, Igbo, Hausa.
2. **Dashboard for LASTMA / FRSC** - AI predicts accident hotspots 2 hours before using weather, time, market days, past accidents.
3. **Community Reporters** - Drivers report with 1 button: Accident / Road blocked / Flood / Checkpoint. AI verifies if 5 people report same thing.

How Reports Work
Drivers send on WhatsApp:
Location - What happened - Time
Example: Ojota Bridge - Accident, 2 vehicles - 7:15am

Tech
OpenStreetMap + Open-source AI + WhatsApp / SMS / USSD for low-data users.

Status
- Phase 1: WhatsApp pilot with drivers in Yaba and Ojota (in progress): (https://chat.whatsapp.com/CF755trKvDcEn0LnOuVwE6?s=cl&p=a&iam=2)
- Phase 2: App prototype
- Phase 3: Pilot with 1 LASTMA zone

Built in Lagos, for Lagos.
Contact: [kunleolatunbosun@yahoo.com]

https://chat.whatsapp.com/CF755trKvDcEn0LnOuVwE6?s=cl&p=a&iam=2


# SafeLagos
Community safety for Lagos — report accident, flood, traffic, robbery by voice in Pidgin, Yoruba, Igbo, Hausa. Works offline, low-data, + USSD for feature phones.

## Structure
- /app - PWA Android app (V1)
/ussd - USSD menu logic
/ai - Voice + verification logic

## How to use V1
1. Open app, tap 1 button
2. Speak your report
3. It saves offline, sends when network returns

4. <!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>SafeLagos</title><style>body{font-family:sans-serif;text-align:center;padding:20px;background:#f5f5f5}button{width:90%;padding:22px;margin:10px 0;font-size:22px;border:none;border-radius:14px;color:white} .a{background:#e74c3c}.f{background:#3498db}.t{background:#f39c12}.r{background:#8e44ad} select{padding:12px;font-size:18px;width:90%}</style></head><body>
<h1>SafeLagos</h1><p>Report wahala for Lagos</p>
<select id="lang"><option value="pcm">Pidgin</option><option value="yo">Yoruba</option><option value="ig">Igbo</option><option value="ha">Hausa</option></select>
<button class="a" onclick="report('Accident')">🚨 ACCIDENT</button>
<button class="f" onclick="report('Flood')">🌊 FLOOD</button>
<button class="t" onclick="report('Traffic')">🚗 TRAFFIC</button>
<button class="r" onclick="report('Robbery')">⚠️ ROBBERY</button>
<p id="msg">Tap one button, then talk.</p>
<script>
function report(type){
  let lang=document.getElementById('lang').value;
  let saved=JSON.parse(localStorage.getItem('reports')||'[]');
  saved.push({type:type,lang:lang,time:new Date().toISOString(),lat:0,lng:0});
  localStorage.setItem('reports',JSON.stringify(saved));
  document.getElementById('msg').innerText = type + " saved! E go send when network come. Reports saved: "+saved.length;
  if('geolocation' in navigator){navigator.geolocation.getCurrentPosition(p=>{saved[saved.length-1].lat=p.coords.latitude; saved[saved.length-1].lng=p.coords.longitude; localStorage.setItem('reports',JSON.stringify(saved));});}
}
</script></body></html>


# SafeLagos USSD - works with Africa's Talking / Termii
from flask import Flask, request
app = Flask(__name__)
reports = []

@app.route("/ussd", methods=["POST"])
def ussd():
    text = request.form.get("text", "")
    parts = text.split("*") if text else []
    if text == "":
        resp = "CON Welcome to SafeLagos\n1. Report Accident\n2. Report Flood\n3. Report Traffic\n4. Report Robbery\n5. Hear Alerts"
    elif len(parts) == 1:
        types = {"1":"Accident","2":"Flood","3":"Traffic","4":"Robbery"}
        if parts[0] == "5":
            resp = "END Alerts: Flood for Ikeja, avoid Allen Ave. Traffic for Lekki-Epe."
        else:
            resp = f"CON Where? Enter area\n e.g. Ikeja, Lekki, Yaba"
            # save type temporarily in real version use session
    elif len(parts) == 2:
        reports.append({"type": parts[0], "area": parts[1]})
        resp = "END Thank you! Report saved. SafeLagos go warn others. Stay safe."
    else:
        resp = "END Thank you!"
    return resp

if __name__ == "__main__":
    app.run(port=5000)
    <button onclick="startVoice()" style="background:#27ae60">🎤 TALK - Speak Your Report</button>
<p id="voiceText"></p>
<script>
function startVoice(){
  let Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if(!Rec){ document.getElementById('voiceText').innerText="Voice no work for this browser, use Chrome."; return; }
  let r = new Rec();
  let lang = document.getElementById('lang').value;
  r.lang = lang === 'yo' ? 'yo-NG' : lang === 'ig' ? 'ig-NG' : lang === 'ha' ? 'ha-NG' : 'en-NG';
  r.onresult = e => {
    let t = e.results[0][0].transcript;
    document.getElementById('voiceText').innerText = "You talk: " + t;
    let saved = JSON.parse(localStorage.getItem('reports')||'[]');
    if(saved.length>0){ saved[saved.length-1].voice = t; localStorage.setItem('reports', JSON.stringify(saved)); }
  };
  r.start();
  document.getElementById('voiceText').innerText = "I dey listen... talk now";
}
</script>
