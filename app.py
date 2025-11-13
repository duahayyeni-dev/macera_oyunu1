from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "change_this_to_a_secure_random_key"

@app.route("/", methods=["GET", "POST"])
def index():
    if "player" not in session:
        if request.method == "POST":
            player = request.form.get("player", "").strip()
            if player == "":
                return render_template("index.html", step="get_name", message="Lütfen isim girin.", points=0, steps=0, player="")
            session.clear()
            session["player"] = player
            session["points"] = 0
            session["steps"] = 0
            session["inventory"] = []
            session["step"] = "baslangic"
            return redirect(url_for("index"))
        return render_template("index.html", step="get_name", message="Oyuncu adınızı girin:", points=0, steps=0, player="")

    if request.method == "POST" and request.form.get("action") == "restart":
        session.clear()
        return redirect(url_for("index"))

    step = session.get("step", "baslangic")
    choice = request.form.get("choice")

    if choice:
        session["steps"] += 1

        if step == "baslangic":
            if choice == "left":
                session["points"] += 10
                session["step"] = "nehir"
                session["message"] = "Bir nehirle karşılaştınız. Etrafından yürümek mi yoksa yüzmek mi?"
            elif choice == "right":
                session["points"] += 10
                session["step"] = "kopru"
                session["message"] = "Bir köprü gördünüz. Geçmek mi yoksa geri dönmek mi?"

        elif step == "nehir":
            if choice == "walk":
                session["points"] += 15
                session["inventory"].append("Harita")
                session["step"] = "dag"
                session["message"] = "Uzun yürüyüş sizi bir dağın eteğine getirdi. Mağaraya girmek mi, etrafından dolanmak mı?"
            elif choice == "swim":
                session["points"] += 5
                session["step"] = "son"
                session["message"] = "Nehirde yüzdünüz ama bir timsah tarafından yenildiniz."

        elif step == "dag":
            if choice == "enter":
                session["points"] += 25
                session["inventory"].append("Hazine")
                session["step"] = "son"
                session["message"] = "Mağaraya girdiniz ve hazine buldunuz! KAZANDINIZ!"
            elif choice == "around":
                session["step"] = "son"
                session["message"] = "Dağın etrafından dolanırken kayboldunuz. Kaybettiniz."

        elif step == "kopru":
            if choice == "cross":
                session["points"] += 15
                session["step"] = "yabanci"
                session["message"] = "Köprüyü geçtiniz ve bir yabancı ile karşılaştınız. Konuşmak ister misiniz?"
            else:
                session["step"] = "son"
                session["message"] = "Geri döndünüz ve kaybettiniz."

        elif step == "yabanci":
            if choice == "yes":
                session["points"] += 30
                session["inventory"].append("Altın")
                session["step"] = "son"
                session["message"] = "Yabancı ile konuştunuz ve altın kazandınız! KAZANDINIZ!"
            elif choice == "no":
                session["step"] = "son"
                session["message"] = "Yabancıyı görmezden geldiniz ve kaybettiniz."

    return render_template(
        "index.html",
        step=session.get("step", "baslangic"),
        message=session.get("message", ""),
        points=session.get("points", 0),
        steps=session.get("steps", 0),
        player=session.get("player", ""),
        inventory=session.get("inventory", [])
    )

if __name__ == "__main__":
    app.run(debug=True)
