from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.utils.html import escape

from core.models import Post, MusicSubmission
from core.artist_views import artist_signup,artist_login, artist_dashboard, artist_logout, artist_upload

def home(request):
    posts_html=''
    for p in Post.objects.all():
        posts_html+="<div style='background:#111;color:#fff;padding:15px;margin:15px;border-radius:12px;text-align:left'><h2 style='color:#f5c518'>"+escape(p.title)+"</h2><p>"+escape(p.content)+"</p></div>"
    releases_html=''
    for m in MusicSubmission . objects . filter(status='Approved') . order_by('-created_at')[:20]:
        cover="<img src='"+m . cover . url+"' style='width:100%;border-radius:10px'>" if m . cover else ""
        audio="<audio controls style='width:100%' src='"+m . audio . url+"'></audio>" if m . audio else ""
        releases_html+="<div style='background:#111;color:#fff;padding:15px;margin:15px;border-radius:12px;text-align:left'>"+cover+"<h2 style='color:#f5c518'>"+escape(m . title)+"</h2><p>"+escape(m . artist)+" - "+escape(m . genre)+"</p>"+audio+"</div>"
    html = """
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <title>Katapult Music - Distribute Your Music Worldwide</title>
    <style>
    body{font-family:sans-serif;margin:0;background:#000;color:#fff;text-align:center}
    .hero{padding:50px 20px;background:linear-gradient(180deg,#ff6a00,#000)}
    h1{font-size:36px;margin:10px}.btn{display:inline-block;background:#fff;color:#000;padding:15px 25px;border-radius:30px;text-decoration:none;font-weight:bold;margin:10px}
    .btn2{background:#ff6a00;color:#fff}.card{background:#111;margin:15px;padding:20px;border-radius:15px;text-align:left}
    .price{border:2px solid #ff6a00}
    </style></head><body>
    <div class='hero'>
    <h1>🚀 KATAPULT MUSIC</h1>
    <h1>Distribute Your Music Worldwide.</h1>
    <p>From Lagos to the World.</p>
    <a class='btn' href='/artist/signup/'>Submit Your Music</a><br>
    <a class='btn btn2' href='/artist/login/'>Artist Login</a>
    </div>
    <div class='card'><h2>🎵 Your Music Everywhere</h2><p>Spotify | Apple Music | Boomplay | Audiomack | YouTube Music | TikTok</p></div>
    <div class='card'><h2>How e work</h2><p>1. Chat us on WhatsApp<br>2. Send your song + cover art<br>3. We distribute, you get paid</p></div>
    <div class='card price'><h2>Starter - ₦20,000 ($13)</h2><p>1 Single • All major stores • 100% royalties</p></div>
    <div class='card price'><h2>Pro - ₦50,000 ($35)</h2><p>1 Album / EP • All stores + TikTok • Priority support</p></div>
    <div class='card price'><h2>Label - ₦75,000 ($50)</h2><p>Multi-artist • Multiple releases • Label support</p></div>
    <div class='card'><h2>Why Katapult?</h2><p>✅ Fast delivery<br>✅ You keep 100% royalties<br>✅ Built for Naija artists</p></div>
    <p>WhatsApp: 0905 233 2995<br>katapultmusic.com</p>
    <p><a href='/admin/' style='color:#ff6a00'>Admin</a> | <a href='/api/' style='color:#ff6a00'>API</a></p>
    </body></html>
    """
    return HttpResponse(html.replace('<p>WhatsApp:',posts_html+releases_html+'<p>WhatsApp:'))

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),

  path('artist/signup/', artist_signup),
    path('artist/login/', artist_login),
    path('artist/dashboard/', artist_dashboard),
    path('artist/logout/', artist_logout),
    path('artist/upload/', artist_upload),
]