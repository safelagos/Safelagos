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
