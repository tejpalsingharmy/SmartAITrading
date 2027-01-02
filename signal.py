import json, os, urllib.request
from datetime import datetime, timezone, timedelta
def price_lao(symbol):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/" + symbol + "?range=1y&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.load(urllib.request.urlopen(req))
    result = data["chart"]["result"][0]
    band = [x for x in result["indicators"]["quote"][0]["close"] if x]
    return band

def rsi(band):
    upar, neeche = 0, 0
    for i in range(-14, 0):
        fark = band[i] - band[i-1]
        if fark > 0:
            upar += fark
        else:
            neeche -= fark
    if neeche == 0:
        return 100
    return round(100 - 100 / (1 + upar / neeche))

line = []
nifty = price_lao("%5ENSEI")
n_aaj, n_kal = nifty[-1], nifty[-2]
n_badlav = round((n_aaj - n_kal) / n_kal * 100, 2)
mood = ("Bazaar UP" if n_badlav > 0 else "Bazaar DOWN") + ", " + ("Trend UP" if n_aaj > sum(nifty[-200:]) / len(nifty[-200:]) else "Trend DOWN"); salah = "Salah: Kharid sakte ho, bazaar majboot hai" if n_aaj > sum(nifty[-200:]) / len(nifty[-200:]) and n_aaj > sum(nifty[-50:]) / 50 else ("Salah: Sambhal kar, bazaar kamzor hai, naya paisa mat lagao" if n_aaj < sum(nifty[-200:]) / len(nifty[-200:]) else "Salah: Thoda ruk kar dekho, bazaar beech me hai")
line.append("Nifty: " + str(round(n_aaj, 2)) + " badlav " + str(n_badlav) + "%, " + mood); line.append(salah)
line.append("")
shares = [("SBIN", "SBIN.NS"), ("HDFC Bank", "HDFCBANK.NS"), ("Reliance", "RELIANCE.NS"), ("Infosys", "INFY.NS"), ("ITC", "ITC.NS"), ("ICICI Bank", "ICICIBANK.NS"), ("TCS", "TCS.NS"), ("Airtel", "BHARTIARTL.NS"), ("L&T", "LT.NS"), ("HUL", "HINDUNILVR.NS"), ("Bajaj Finance", "BAJFINANCE.NS"), ("Kotak Bank", "KOTAKBANK.NS"), ("Axis Bank", "AXISBANK.NS"), ("Sun Pharma", "SUNPHARMA.NS"), ("Maruti", "MARUTI.NS"), ("Titan", "TITAN.NS"), ("UltraTech", "ULTRACEMCO.NS"), ("NTPC", "NTPC.NS"), ("PowerGrid", "POWERGRID.NS"), ("Mahindra", "M%26M.NS")]
shares = shares + ["ADANIENT.NS","ADANIPORTS.NS","APOLLOHOSP.NS","BAJAJ-AUTO.NS","BAJAJFINSV.NS","BPCL.NS","BRITANNIA.NS","CIPLA.NS","COALINDIA.NS","DRREDDY.NS","EICHERMOT.NS","GRASIM.NS","HEROMOTOCO.NS","HINDALCO.NS","INDUSINDBK.NS","JSWSTEEL.NS","M&M.NS","NTPC.NS","NESTLEIND.NS","ONGC.NS","POWERGRID.NS","SHRIRAMFIN.NS","TATACONSUM.NS","TATAMOTORS.NS","TATASTEEL.NS","TECHM.NS","TRENT.NS","BEL.NS","JIOFIN.NS","ETERNAL.NS"]
shares = shares + ["ABB.NS","ADANIENSOL.NS","ADANIGREEN.NS","ADANIPOWER.NS","AMBUJACEM.NS","ATGL.NS","BANKBARODA.NS","BHEL.NS","BOSCHLTD.NS","CANBK.NS","CGPOWER.NS","CHOLAFIN.NS","COLPAL.NS","DLF.NS","DMART.NS","DIVISLAB.NS","GAIL.NS","GODREJCP.NS","HAL.NS","HAVELLS.NS","HPCL.NS","ICICIGI.NS","ICICIPRULI.NS","IOC.NS","IRCTC.NS","IRFC.NS","JINDALSTEL.NS","LICI.NS","LODHA.NS","LTIM.NS","MOTHERSON.NS","NAUKRI.NS","PFC.NS","PIDILITIND.NS","PNB.NS","RECLTD.NS","SBICARD.NS","SBILIFE.NS","SIEMENS.NS","SOLARINDS.NS","TATAPOWER.NS","TORNTPHARM.NS","TVSMOTOR.NS","UNIONBANK.NS","VBL.NS","VEDL.NS","ZYDUSLIFE.NS","DABUR.NS","MARICO.NS","MAXHEALTH.NS"]
shares = [x if isinstance(x, tuple) else (x.replace(".NS", ""), x) for x in shares]
shares = [x for x in shares if x[1] not in ("M&M.NS", "TATAMOTORS.NS")]
shares = list(dict.fromkeys(shares))
shares = list({x[1]: x for x in shares}.values())
ruko = []
majboot = []; kamzor = []; analysis = []; chart = []
for naam, symbol in shares or  [("SBIN", "SBIN.NS"), ("HDFC Bank", "HDFCBANK.NS"), ("Reliance", "RELIANCE.NS"), ("Infosys", "INFY.NS"), ("ITC", "ITC.NS")]:
    try: band = price_lao(symbol)
    except: continue
    aaj, kal = band[-1], band[-2]
    badlav = round((aaj - kal) / kal * 100, 2)
    r = rsi(band)
    ausat50 = sum(band[-50:]) / len(band[-50:])
    trend = "Trend UP" if aaj > ausat50 else "Trend DOWN"
    raftaar = round((aaj / band[-22] - 1) * 100, 1) if len(band) > 22 else 0
    number = (2 if trend == "Trend UP" else 0) + (2 if 40 <= r <= 65 else 0) + (2 if raftaar > 3 else 1 if raftaar > 0 else 0) + (1 if aaj >= max(band[-50:]) * 0.95 else 0)
    majboot.append((number, raftaar, naam, r, aaj, round((max(band)-aaj)/max(band)*100, 1), badlav)); kamzor.append((raftaar, naam, number, r, aaj, badlav)) if number <= 2 else None; analysis.append((number, raftaar, naam + " ka analysis:\nDaam " + str(round(aaj, 2)) + ", aaj " + str(badlav) + "%, 1 mahina " + str(raftaar) + "%\nTrend: 50 din average " + str(round(ausat50, 2)) + " se " + ("UPAR" if aaj > ausat50 else "NEECHE") + ", 200 din average " + str(round(sum(band[-200:])/len(band[-200:]), 2)) + " se " + ("UPAR" if aaj > sum(band[-200:])/len(band[-200:]) else "NEECHE") + "\nRSI " + str(r) + ", Support " + str(round(min(band[-20:]), 2)) + ", Resistance " + str(round(max(band[-20:]), 2)) + "\n52 hafte: unchai " + str(round(max(band), 2)) + ", nichai " + str(round(min(band), 2)) + "\nTarget 1: " + str(round(max(band[-20:]), 2)) + ", Target 2: " + str(round(aaj*1.08, 2)) + ", Stop Loss: " + str(round(min(band[-20:])*0.98, 2)))); chart.append((number, raftaar, naam, band[-90:]))
    if 40 <= r <= 65 and trend == "Trend UP": signal = "KHARIDO"
        
    elif r > 70 and trend == "Trend DOWN":
        signal = "BECHO"
    else:
        signal = "RUKO"
    if signal == "RUKO" or number < 7 or len(line) > 16: ruko.append(naam + " RSI " + str(r)) if signal == "RUKO" else None; continue
    line.append(naam + ": " + str(round(aaj, 2)) + " rupaye, badlav " + str(badlav) + "%, RSI " + str(r) + ", Signal: " + signal)
    line.append("  Target: " + str(round(aaj * 1.03, 2)) + ", Stop Loss: " + str(round(aaj * 0.98, 2)))
    line.append("  " + trend + ", 50 din ausat: " + str(round(ausat50, 2)))
    line.append("   10000 me " + str(int(10000 // aaj)) + " share aayenge, Stop Loss laga to loss lagbhag " + str(round(int(10000 // aaj) * aaj * 0.02)) + " rupaye" if signal == "KHARIDO" and aaj <= 10000 else ("   Share 10000 se mehnga hai, 1 share ke liye zyada paisa chahiye" if signal == "KHARIDO" else ""))
line.append("RUKO: " + str(len(ruko)) + " share")
majboot.sort(reverse=True)
line.append("")
line.append("1 Mahine ke Majboot Share:")
for number, raftaar2, naam2, r2, daam2, doori2, badlav2 in majboot[:5]:
    line.append(naam2 + " Number " + str(number) + "/7, 1 mahina " + str(raftaar2) + "%, aaj " + str(badlav2) + "%, RSI " + str(r2) + ", Daam " + str(round(daam2, 2)) + " rupaye, unchai se " + str(doori2) + "% neeche")
line.append("")
line.append("Top 3 ka Technical Analysis:")
analysis.sort(reverse=True)
for number4, raftaar4, text4 in analysis[:3]:
    line.append(text4); line.append("")
line.append("")
line.append("Kamzor share (bikri socho):")
kamzor.sort()
for raftaar3, naam3, number3, r3, daam3, badlav3 in kamzor[:5]:
    line.append(naam3 + " Number " + str(number3) + "/7, 1 mahina " + str(raftaar3) + "%, aaj " + str(badlav3) + "%, RSI " + str(r3) + ", Daam " + str(round(daam3, 2)) + " rupaye")
ghanta = (datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)).hour
sirshak = "Subah ka signal" if ghanta < 12 else "Dopahar ka signal"
if ghanta >= 17: sirshak = "Shaam ka signal"
message = "Subah ka signal\n" + "\n".join(line)
message = sirshak + "\n" + "\n".join(line)
url = "https://api.telegram.org/bot" + os.environ["BOT_TOKEN"] + "/sendMessage"
for hissa in [message[i:i+3500] for i in range(0, len(message), 3500)]: data = json.dumps({"chat_id": os.environ["CHAT_ID"], "text": hissa}).encode(); urllib.request.urlopen(urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}))
chart.sort(reverse=True)
for number5, raftaar5, naam5, band5 in chart[:3]:
    ma = [round(sum(band5[max(0, i-49):i+1]) / len(band5[max(0, i-49):i+1]), 2) for i in range(len(band5))]
    config = {"type": "line", "data": {"labels": list(range(len(band5))), "datasets": [{"label": naam5, "data": [round(x, 2) for x in band5], "borderColor": "blue", "fill": False, "pointRadius": 0}, {"label": "50 din average", "data": ma, "borderColor": "orange", "fill": False, "pointRadius": 0}]}, "options": {"title": {"display": True, "text": naam5 + " Chart (90 din)"}}}
    photo = "https://quickchart.io/chart?w=800&h=450&c=" + urllib.parse.quote(json.dumps(config))
    url2 = "https://api.telegram.org/bot" + os.environ["BOT_TOKEN"] + "/sendPhoto"
    data2 = json.dumps({"chat_id": os.environ["CHAT_ID"], "photo": photo, "caption": naam5 + " ka chart"}).encode()
    req2 = urllib.request.Request(url2, data=data2, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req2)
print(message)
