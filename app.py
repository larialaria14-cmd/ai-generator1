from flask import Flask, request, session
import random
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "secret123"

LIMIT = 5
AD_REWARD = 3

# ---------------- SMART AI ----------------
def generate_post(product, lang, audience, style):
    data = {
        "ar": {
            "hook": {
                "men": [f"🔥 منتج قوي ومناسب للرجال: {product}"],
                "women": [f"💄 منتج رائع ومميز للنساء: {product}"],
                "students": [f"📚 حل ذكي ومفيد للطلاب: {product}"],
                "general": [f"🔥 اكتشف الآن {product}"]
            },
            "features": [
                "جودة عالية",
                "سهل الاستخدام",
                "سعر مناسب",
                "نتائج فعالة",
                "تصميم جميل"
            ],
            "cta": "🚀 اطلب الآن قبل نفاد الكمية!",
            "tags": "#ترند #جودة #عرض"
        },
        "en": {
            "hook": {
                "men": [f"🔥 Perfect product for men: {product}"],
                "women": [f"💄 Amazing product for women: {product}"],
                "students": [f"📚 Smart solution for students: {product}"],
                "general": [f"🔥 Discover {product} now"]
            },
            "features": [
                "High quality",
                "Easy to use",
                "Affordable",
                "Effective results",
                "Modern design"
            ],
            "cta": "🚀 Order now before it's gone!",
            "tags": "#trending #quality #offer"
        },
        "fr": {
            "hook": {
                "men": [f"🔥 Produit idéal pour hommes: {product}"],
                "women": [f"💄 Produit parfait pour femmes: {product}"],
                "students": [f"📚 Solution pour étudiants: {product}"],
                "general": [f"🔥 Découvrez {product} maintenant"]
            },
            "features": [
                "Haute qualité",
                "Facile à utiliser",
                "Prix abordable",
                "Résultats efficaces",
                "Design moderne"
            ],
            "cta": "🚀 Commandez maintenant avant rupture!",
            "tags": "#tendance #qualite #offre"
        }
    }

    d = data[lang]
    hook = random.choice(d["hook"].get(audience, d["hook"]["general"]))
    f1, f2, f3 = random.sample(d["features"], 3)

    if style == "marketing":
        tone = "🔥 عرض قوي ومحدود"
    elif style == "luxury":
        tone = "💎 تجربة فاخرة"
    else:
        tone = "📌 منتج عملي وموثوق"

    return f"""
{hook}
💎 {product}
✔ {f1}
✔ {f2}
✔ {f3}
{tone}
{d["cta"]}
{d["tags"]}
"""

# ---------------- TEXTS ----------------
def texts(lang):
    if lang == "en":
        return {"title": "🔥 AI Generator", "button": "Generate", "placeholder": "Product name", "limit": "Daily limit", "msg": "🚫 Limit reached"}
    elif lang == "fr":
        return {"title": "🔥 Générateur IA", "button": "Générer", "placeholder": "Nom du produit", "limit": "Limite", "msg": "🚫 Limite atteinte"}
    else:
        return {"title": "🔥 مولد ذكي", "button": "توليد", "placeholder": "اسم المنتج", "limit": "الاستخدام", "msg": "🚫 وصلت للحد"}

# ---------------- APP ----------------
@app.route("/", methods=["GET", "POST"])
def home():

    if "lang" not in session:
        session["lang"] = "ar"

    lang = session["lang"]
    t = texts(lang)

    if "count" not in session:
        session["count"] = 0
        session["date"] = str(datetime.today().date())

    if session["date"] != str(datetime.today().date()):
        session["count"] = 0
        session["date"] = str(datetime.today().date())

    posts = []
    message = ""

    if request.method == "POST":
        if "lang_select" in request.form:
            session["lang"] = request.form["lang_select"]

    lang = session["lang"]
    t = texts(lang)

    if request.method == "POST" and "product" in request.form:
        if session["count"] >= LIMIT:
            message = t["msg"]
        else:
            product = request.form.get("product")
            audience = request.form.get("audience", "general")
            style = request.form.get("style", "marketing")

            posts = [
                generate_post(product, lang, audience, style)
                for _ in range(3)
            ]
            session["count"] += 1

    if request.method == "POST" and "watch_ad" in request.form:
        session["count"] = max(0, session["count"] - AD_REWARD)
        message = "🎁 +3 استخدامات تمت إضافتها!"

    # ---------------- HTML ----------------
    return f"""
    <html>
    <head>
    <title>{t['title']}</title>

    <!-- 🔥 TOP BANNER AD -->
    <script>
      atOptions = {{
        'key' : '5e194dff40876fa46d957a8e9ca0b355',
        'format' : 'iframe',
        'height' : 90,
        'width' : 728,
        'params' : {{}}
      }};
    </script>
    <script src="https://www.highperformanceformat.com/5e194dff40876fa46d957a8e9ca0b355/invoke.js"></script>

    <style>
        body {{
            margin:0;
            font-family:Arial;
            text-align:center;
            background: radial-gradient(circle, #000428, #004e92);
            color:white;
        }}
        .box {{
            width:520px;
            margin:auto;
            background:rgba(255,255,255,0.1);
            padding:20px;
            border-radius:15px;
        }}
        .post {{
            background:rgba(255,255,255,0.2);
            margin:10px;
            padding:10px;
            border-radius:10px;
            white-space:pre-line;
        }}
        input,select,button {{
            padding:10px;
            margin:5px;
            border:none;
            border-radius:8px;
        }}
        button {{
            background:#ff4d6d;
            color:white;
            cursor:pointer;
        }}
    </style>
    </head>

    <body>

    <h1>{t['title']}</h1>

    <div class="box">

    <form method="post">
        <select name="lang_select" onchange="this.form.submit()">
            <option value="ar" {"selected" if lang=="ar" else ""}>🇩🇿 عربي</option>
            <option value="fr" {"selected" if lang=="fr" else ""}>🇫🇷 Français</option>
            <option value="en" {"selected" if lang=="en" else ""}>🇬🇧 English</option>
        </select>
    </form>

    <p>{t['limit']}: {session.get("count",0)}/{LIMIT}</p>

    <form method="post">
        <input name="product" placeholder="{t['placeholder']}" required>
        <select name="audience">
            <option value="general">🌍 عام</option>
            <option value="men">👨 رجال</option>
            <option value="women">👩 نساء</option>
            <option value="students">🎓 طلاب</option>
        </select>
        <select name="style">
            <option value="marketing">🔥 تسويقي</option>
            <option value="luxury">💎 فخم</option>
            <option value="formal">📌 رسمي</option>
        </select>
        <button type="submit">{t['button']}</button>
    </form>

    <p style="color:red;">{message}</p>

    {""
    if session.get("count",0) < LIMIT else '''
    <form method="post">
        <button name="watch_ad">🎥 شاهد إعلان +3 استخدامات</button>
    </form>
    '''
    }

    <!-- 💰 MIDDLE AD -->
    <div style="margin:15px 0;">
        <script src="https://pl29205614.profitablecpmratenetwork.com/5e/0b/eb/5e0bebcb7f79f7d2c3d6e0b81b6d3a68.js"></script>
    </div>

    {"".join([f"<div class='post'>{p}</div>" for p in posts])}

    <!-- 🔥 BOTTOM AD -->
    <script src="https://pl29205613.profitablecpmratenetwork.com/fa/5c/d6/fa5cd61926606653900ae3cc8d43203f.js"></script>

    </div>

    </body>
    </html>
    """

# 🔥 RUN
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)