import os
from flask import Flask, request, redirect, session, render_template_string
import psycopg2
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "katapult-secret-123")
DATABASE_URL = os.environ.get("DATABASE_URL", "")

def get_db():
    return psycopg2.connect(DATABASE_URL)

def init_db():
    try:
        db = get_db(); c = db.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT, email TEXT UNIQUE, password TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS songs (id SERIAL PRIMARY KEY, user_id INT, title TEXT, artist TEXT, stores TEXT, status TEXT DEFAULT 'Pending')")
        db.commit(); db.close()
    except Exception as e:
        print(e)

init_db()

BASE = """
<html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
<style>body{font-family:sans-serif;max-width:500px;margin:20px auto;padding:15px}input,select{width:100%;padding:12px;margin:8px 0}button{background:#000;color:#fff;padding:12px;width:100%;border:none;border-radius:8px}.card{border:1px solid #ddd;padding:15px;border-radius:10px;margin:10px 0}</style></head>
<body><h1>🚀 KATAPULT</h1><p>Artist > Katapult > Spotify, Apple Music, Boomplay</p>{content}</body></html>
"""

@app.route("/")
def home():
    return render_template_string(BASE, content="""
    <a href='/signup'><button>Join as Artist</button></a><br><br>
    <a href='/login'><button>Login</button></a>
    <div class='card'><h3>How it works</h3><p>1. Upload your song<br>2. Katapult distributes to Spotify, Apple Music, Boomplay, Audiomack<br>3. You earn royalties</p></div>
    """)

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method=="POST":
        db=get_db(); c=db.cursor()
        try:
            c.execute("INSERT INTO users (name,email,password) VALUES (%s,%s,%s)", (request.form["name"], request.form["email"], generate_password_hash(request.form["password"])))
            db.commit(); db.close()
            return redirect("/login")
        except: return "Email already used <a href='/signup'>Back</a>"
    return render_template_string(BASE, content="<h2>Artist Signup</h2><form method='post'><input name='name' placeholder='Artist Name' required><input name='email' placeholder='Email' required><input type='password' name='password' placeholder='Password' required><button>Create Account</button></form>")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        db=get_db(); c=db.cursor()
        c.execute("SELECT id,password FROM users WHERE email=%s", (request.form["email"],))
        u=c.fetchone(); db.close()
        if u and check_password_hash(u[1], request.form["password"]):
            session["user_id"]=u[0]; return redirect("/dashboard")
        return "Wrong login <a href='/login'>Try again</a>"
    return render_template_string(BASE, content="<h2>Login</h2><form method='post'><input name='email' placeholder='Email' required><input type='password' name='password' placeholder='Password' required><button>Login</button></form>")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session: return redirect("/login")
    db=get_db(); c=db.cursor()
    c.execute("SELECT title,artist,stores,status FROM songs WHERE user_id=%s", (session["user_id"],))
    songs=c.fetchall(); db.close()
    html="<h2>Your Dashboard</h2><a href='/upload'><button>+ Upload New Song</button></a><br><br><h3>Your Releases</h3>"
    if not songs: html+="<p>No songs yet. Upload your first hit!</p>"
    for s in songs:
        html+=f"<div class='card'><b>{s[0]}</b> - {s[1]}<br>Stores: {s[2]}<br>Status: {s[3]}</div>"
    html+="<br><a href='/logout'>Logout</a>"
    return render_template_string(BASE, content=html)

@app.route("/upload", methods=["GET","POST"])
def upload():
    if "user_id" not in session: return redirect("/login")
    if request.method=="POST":
        stores=", ".join(request.form.getlist("stores"))
        db=get_db(); c=db.cursor()
        c.execute("INSERT INTO songs (user_id,title,artist,stores) VALUES (%s,%s,%s,%s)", (session["user_id"], request.form["title"], request.form["artist"], stores))
        db.commit(); db.close()
        return redirect("/dashboard")
    return render_template_string(BASE, content="""<h2>Upload Song for Distribution</h2><form method='post'>
    <input name='title' placeholder='Song Title' required>
    <input name='artist' placeholder='Artist Name' required>
    <p>Select Stores:</p>
    <label><input type='checkbox' name='stores' value='Spotify' checked> Spotify</label><br>
    <label><input type='checkbox' name='stores' value='Apple Music' checked> Apple Music</label><br>
    <label><input type='checkbox' name='stores' value='Boomplay' checked> Boomplay</label><br>
    <label><input type='checkbox' name='stores' value='Audiomack' checked> Audiomack</label><br><br>
    <button>Submit for Distribution</button></form>""")

@app.route("/logout")
def logout():
    session.clear(); return redirect("/")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT",5000)))