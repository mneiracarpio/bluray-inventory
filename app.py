from flask import Flask, render_template, request, redirect, url_for
from models.video import get_all_videos, search_videos, add_video, delete_video, get_generos

app = Flask(__name__)

@app.route("/")
def index():
    videos = get_all_videos()
    return render_template("index.html", videos=videos)

@app.route("/buscar")
def buscar():
    titulo = request.args.get("titulo", "")
    genero_id = request.args.get("genero_id", "")
    videos = search_videos(titulo, genero_id if genero_id else None)
    generos = get_generos()
    return render_template("search.html", videos=videos, generos=generos,
                           titulo=titulo, genero_id=genero_id)

@app.route("/agregar", methods=["GET", "POST"])
def agregar():
    generos = get_generos()
    if request.method == "POST":
        add_video(
            request.form["titulo"],
            request.form.get("genero_id") or None,
            request.form["formato"],
            request.form.get("anio") or None,
            request.form["director"],
            request.form["ubicacion"]
        )
        return redirect(url_for("index"))
    return render_template("add.html", generos=generos)

@app.route("/eliminar/<int:video_id>")
def eliminar(video_id):
    delete_video(video_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    from waitress import serve
    print("🎬 Bluray Inventory corriendo en http://localhost:5000")
    serve(app, host="0.0.0.0", port=5000)