import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.db import models
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect
from django.urls import path
from django.middleware.csrf import get_token
from django.utils.html import escape

# 1. Configuració mínima de Django
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="clau-secreta-webxat-classe",
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=["*"],
        INSTALLED_APPS=[
            "django.contrib.contenttypes",
            "django.contrib.sessions",
            "__main__",
        ],
        MIDDLEWARE=[
            "django.middleware.common.CommonMiddleware",
            "django.contrib.sessions.middleware.SessionMiddleware",
            "django.middleware.csrf.CsrfViewMiddleware",
        ],
        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": os.path.join(BASE_DIR, "xat_db.sqlite3"),
            }
        },
        TIME_ZONE="Europe/Madrid",
        USE_TZ=True,
    )

django.setup()

# 2. Model de la base de dades
class Missatge(models.Model):
    autor = models.CharField(max_length=50)
    text = models.TextField()
    sala = models.CharField(max_length=50, default="General")
    data_creacio = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "__main__"

# 3. Plantilla HTML integrada
HTML_PLANTILLA = """<!DOCTYPE html>
<html lang="ca">
<head>
    <meta charset="UTF-8">
    <title>WebXat Django - {sala}</title>
    <style>
        body {{ font-family: Arial, sans-serif; background-color: #e5ddd5; display: flex; justify-content: center; padding: 20px; margin: 0; }}
        .xat-contenidor {{ width: 100%; max-width: 600px; background: white; border-radius: 10px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); overflow: hidden; display: flex; flex-direction: column; height: 85vh; }}
        .capcalera {{ background: #075e54; color: white; padding: 15px; display: flex; justify-content: space-between; align-items: center; }}
        .sales a {{ color: #d9fdd3; text-decoration: none; margin-left: 10px; font-size: 14px; font-weight: bold; }}
        .missatges-llista {{ flex: 1; padding: 15px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; background: #efeae2; }}
        .bombolla {{ background: white; padding: 10px 14px; border-radius: 8px; max-width: 75%; box-shadow: 0 1px 2px rgba(0,0,0,0.1); }}
        .bombolla .autor {{ font-weight: bold; color: #075e54; font-size: 13px; }}
        .bombolla .hora {{ font-size: 11px; color: #888; float: right; margin-left: 10px; }}
        .formulari {{ display: flex; padding: 10px; background: #f0f0f0; gap: 8px; }}
        input[type="text"] {{ padding: 10px; border: 1px solid #ccc; border-radius: 20px; outline: none; }}
        #input-autor {{ width: 25%; }}
        #input-text {{ flex: 1; }}
        button {{ background: #075e54; color: white; border: none; padding: 10px 18px; border-radius: 20px; cursor: pointer; font-weight: bold; }}
        button:hover {{ background: #128c7e; }}
    </style>
</head>
<body>
    <div class="xat-contenidor">
        <div class="capcalera">
            <div><strong>WebXat</strong> — Sala: {sala}</div>
            <div class="sales">
                <a href="/?sala=General">General</a>
                <a href="/?sala=Classe">Classe</a>
                <a href="/?sala=Jocs">Jocs</a>
            </div>
        </div>

        <div class="missatges-llista" id="caixa-missatges">
            {missatges_html}
        </div>

        <form class="formulari" method="POST">
            <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
            <input type="hidden" name="sala" value="{sala}">
            <input type="text" id="input-autor" name="autor" placeholder="El teu nom..." required>
            <input type="text" id="input-text" name="text" placeholder="Escriu un missatge..." required autofocus>
            <button type="submit">Enviar</button>
        </form>
    </div>

    <script>
        const caixa = document.getElementById('caixa-missatges');
        const inputAutor = document.getElementById('input-autor');
        const salaActual = "{sala}";

        if (localStorage.getItem('nom_xat')) {{
            inputAutor.value = localStorage.getItem('nom_xat');
        }}
        inputAutor.addEventListener('change', () => {{
            localStorage.setItem('nom_xat', inputAutor.value);
        }});

        caixa.scrollTop = caixa.scrollHeight;

        setInterval(() => {{
            fetch(`/api/missatges/?sala=${{salaActual}}`)
                .then(res => res.json())
                .then(data => {{
                    caixa.innerHTML = '';
                    data.missatges.forEach(m => {{
                        caixa.innerHTML += `
                            <div class="bombolla">
                                <span class="autor">${{m.autor}}</span>
                                <span class="hora">${{m.hora}}</span>
                                <div>${{m.text}}</div>
                            </div>`;
                    }});
                }});
        }}, 2000);
    </script>
</body>
</html>"""

# 4. Vistes
def index(request):
    sala_actual = escape(request.GET.get("sala", "General"))

    if request.method == "POST":
        autor = request.POST.get("autor", "Anònim").strip()
        text = request.POST.get("text", "").strip()
        sala = request.POST.get("sala", "General").strip()

        if autor and text:
            Missatge.objects.create(autor=autor, text=text, sala=sala)
        return redirect(f"/?sala={sala}")

    missatges = Missatge.objects.filter(sala=sala_actual).order_by("data_creacio")
    if missatges:
        missatges_html = "".join(
            f'<div class="bombolla"><span class="autor">{escape(m.autor)}</span>'
            f'<span class="hora">{m.data_creacio.strftime("%H:%M")}</span>'
            f'<div>{escape(m.text)}</div></div>'
            for m in missatges
        )
    else:
        missatges_html = '<p style="text-align:center; color:#777;">Encara no hi ha missatges en aquesta sala.</p>'

    html = HTML_PLANTILLA.format(
        sala=sala_actual,
        missatges_html=missatges_html,
        csrf_token=get_token(request),
    )
    return HttpResponse(html)

def obtenir_missatges(request):
    sala_actual = request.GET.get("sala", "General")
    missatges = Missatge.objects.filter(sala=sala_actual).order_by("data_creacio")
    dades = [
        {
            "autor": escape(m.autor),
            "text": escape(m.text),
            "hora": m.data_creacio.strftime("%H:%M"),
        }
        for m in missatges
    ]
    return JsonResponse({"missatges": dades})

# 5. Rutes URL
urlpatterns = [
    path("", index, name="index"),
    path("api/missatges/", obtenir_missatges, name="obtenir_missatges"),
]

# 6. Execució automàtica de la base de dades i servidor
if __name__ == "__main__":
    if len(sys.argv) == 1:
        from django.db import connection
        with connection.schema_editor() as schema_editor:
            if Missatge._meta.db_table not in connection.introspection.table_names():
                schema_editor.create_model(Missatge)
        sys.argv.append("runserver")

    execute_from_command_line(sys.argv)
