from django.shortcuts import redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.middleware.csrf import get_token
from core.models import Profile

def page(request, title, body):
    return HttpResponse(f"""<html><head><meta name='viewport' content='width=device-width,initial-scale=1'>
    <style>body{{background:#000;color:#fff;font-family:Arial;padding:20px;text-align:center}}
    input{{width:90%;padding:14px;margin:8px;border-radius:10px;border:none}}
    button{{background:#ff6a00;color:#fff;padding:14px 30px;border:none;border-radius:30px;font-weight:bold}}
    a{{color:#ff6a00}}</style></head><body>
    <h1>🚀 KATAPULT</h1><h2>{title}</h2>{body}</body></html>""")

def artist_signup(request):
    error = ""
    if request.method == "POST":
        username = request.POST["username"].strip()
        email = request.POST["email"].strip()
        artist_name = request.POST["artist_name"].strip()
        password = request.POST["password"]
        if User.objects.filter(username=username).exists():
            error = "<p>Username don already exist</p>"
        else:
            user = User.objects.create_user(username=username, email=email, password=password,first_name=artist_name)
            Profile.objects.create(user=user,)
            login(request, user)
            return redirect("/artist/dashboard/")
    body = f"""{error}<form method='post'>
    <input type='hidden' name='csrfmiddlewaretoken' value='{get_token(request)}'>
    <input name='artist_name' placeholder='Artist Name' required><br>
    <input name='username' placeholder='Username' required><br>
    <input name='email' type='email' placeholder='Email' required><br>
    <input name='password' type='password' placeholder='Password' required><br>
    <button>Create Artist Account</button></form>
    <p>Already get account? <a href='/artist/login/'>Login</a></p>"""
    return page(request, "Artist Signup", body)

def artist_login(request):
    error = ""
    if request.method == "POST":
        user = authenticate(username=request.POST["username"], password=request.POST["password"])
        if user:
            login(request, user)
            return redirect("/artist/dashboard/")
        error = "<p>Wrong username or password</p>"
    body = f"""{error}<form method='post'>
    <input type='hidden' name='csrfmiddlewaretoken' value='{get_token(request)}'>
    <input name='username' placeholder='Username' required><br>
    <input name='password' type='password' placeholder='Password' required><br>
    <button>Login</button></form>
    <p>New artist? <a href='/artist/signup/'>Create account</a></p>"""
    return page(request, "Artist Login", body)

@login_required(login_url="/artist/login/")
def artist_dashboard(request):
    profile = Profile.objects.filter(user=request.user).first()
    from core.models import MusicSubmission
    songs = MusicSubmission.objects.filter(artist=request.user).order_by("-id")
    releases = ""
    for s in songs:
        releases += f"<p><b>{s.title}</b><br>Status: {s.status}<br>ISRC: {s.isrc or 'Pending'}<br>UPC: {s.upc or 'Pending'}</p><hr>"
    if not releases:
        releases = "<p>No releases yet.</p>"
    name =request.user.first_name or request.user.username
    body = f"""<p>Welcome, <b>{name}</b> 🎵</p>
    <p>{releases}go show here.</p>
    <p><a href='/artist/upload/'>Upload Song</a></p>
    <p><a href='/artist/logout/'>Logout</a></p>"""
    return page(request, "Artist Dashboard", body)

def artist_logout(request):
    logout(request)
    return redirect("/artist/login/")

@login_required(login_url="/artist/login/")
def artist_upload(request):
    from core.models import MusicSubmission
    if request.method == "POST":
        MusicSubmission.objects.create(artist=request.user, title=request.POST.get("title",""), genre=request.POST.get("genre",""), audio=request.FILES.get("audio"), cover=request.FILES.get("cover"), plan=request.POST.get("plan","FREE"))

        return redirect("/artist/dashboard/")
    return page(request, "Upload Music", f"<form method='post' enctype='multipart/form-data'><input type='hidden' name='csrfmiddlewaretoken' value='{get_token(request)}'><input name='title' placeholder='Song Title' required><input name='genre' placeholder='Genre'><p>Audio</p><input type='file' name='audio' accept='.mp3,.wav,.m4a,.ogg' required><p>Cover Art</p><input type='file' name='cover' accept='image/*'>  <p>Plan</p><select name='plan'><option value='FREE'>Free</option><option value='PRO'>Pro</option></select><br><button>Submit Music</button></form>")