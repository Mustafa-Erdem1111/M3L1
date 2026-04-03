from flask import Flask
import random

app = Flask(__name__)

bilmece_listesi = ["Ben giderim o gider, ben dururum o durur. Nedir?",

                   "Dışı var içi yok, ortası boş delik çok. Nedir?",

                   "Ne kanı var ne canı, beş parmağı var ama insan değil. Nedir?",

                   "Yer altında sarı top, çıkardıkça olur çok. Nedir?",

                   "Uçarım ama kuş değilim, kanadım var ama tüyüm yok. Nedir?",

                   "Bir evim var ne kapısı var ne penceresi. Nedir?",

                   "Ne kadar alırsan o kadar büyür. Nedir?",

                   "Sabah dört ayak, öğlen iki ayak, akşam üç ayak. Nedir?",

                   "Ağzı var dili yok, konuşur ama sesi yok. Nedir?",

                   "Dalında durur, yere düşer, kimse dokunmadan yok olur. Nedir?",

                   "Küçükken dört ayaklı, büyüyünce iki ayaklı olur. Nedir?",

                   "Yeri deler su çıkarır, içeni serinletir. Nedir?",

                   "Gece ortaya çıkar, sabah kaybolur. Nedir?",

                   "Kendi gider izi kalır. Nedir?",

                   "Altı taş üstü taş, içinde başıboş dolaş. Nedir?"
]

@app.route("/")
def bilmece():
    return f'<p>{random.choice(bilmece_listesi)}</p>'

app.run(debug=True)