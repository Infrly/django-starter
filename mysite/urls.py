from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.urls import path


def database_status() -> str:
    if connection.vendor == "sqlite":
        return "No database yet. Add PostgreSQL to this project and set DATABASE_URL."
    try:
        with connection.cursor() as cur:
            cur.execute("select version()")
            return f"Connected: {cur.fetchone()[0].split(',')[0]}"
    except Exception as e:  # show the reason instead of failing the page
        return f"Couldn't connect to the database: {type(e).__name__}"


def home(request):
    return HttpResponse(
        "<!doctype html><title>Django on Infrly</title>"
        "<body style='font-family:system-ui;max-width:560px;margin:80px auto;padding:0 24px'>"
        "<h1>Your Django app is live.</h1>"
        "<p>Edit <code>mysite/urls.py</code> and push. Infrly deploys every push.</p>"
        f"<p><small>{database_status()}</small></p></body>"
    )


def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("", home),
    path("health", health),
]
