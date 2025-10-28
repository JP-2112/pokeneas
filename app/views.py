import random
from flask import Blueprint, jsonify, render_template_string
from .data import POKENEAS, with_image_url
from .util import get_container_id
bp = Blueprint("bp", __name__)
JSON_FIELDS = ["id","nombre","altura","habilidad"]
@bp.get("/api/pokenea")
def api_pokenea():
    p = random.choice(POKENEAS)
    base = {k: p[k] for k in JSON_FIELDS}
    base["container_id"] = get_container_id()
    return jsonify(base)
@bp.get("/")
@bp.get("/pokenea")
def view_pokenea():
    p = with_image_url(random.choice(POKENEAS))
    html = f"""
    <html><head><meta charset="utf-8"><title>Pokeneas</title>
    <style>
      body{{font-family:system-ui;margin:40px}}
      .card{{max-width:560px}}
      img{{max-width:100%;border-radius:12px;box-shadow:0 6px 20px #0001}}
      .muted{{color:#555}}
      .pill{{display:inline-block;background:#eef;padding:2px 8px;border-radius:12px;margin-right:4px}}
    </style>
    </head><body>
      <div class="card">
        <h1>{p["nombre"]}</h1>
        <p>
          <span class="pill"><b>Habilidad:</b> {p["habilidad"]}</span>
          <span class="pill"><b>Altura:</b> {p["altura"]} m</span>
        </p>
        <img src="{p["imagen"]}" alt="{p["nombre"]}">
        <p style="font-style:italic;margin-top:10px;">“{p["frase"]}”</p>
        <hr>
        <small class="muted">Container ID: {get_container_id()}</small>
      </div>
    </body></html>
    """
    return render_template_string(html)
