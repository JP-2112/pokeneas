import os
S3_BUCKET = os.getenv("S3_BUCKET", "").strip()
S3_REGION = os.getenv("S3_REGION", "us-east-1").strip()
PLACEHOLDER = "https://via.placeholder.com/512x320.png?text=Pokenea"
def s3_url(key: str) -> str:
    if S3_BUCKET:
        if S3_REGION == "us-east-1":
            return f"https://{S3_BUCKET}.s3.amazonaws.com/{key}"
        return f"https://{S3_BUCKET}.s3.{S3_REGION}.amazonaws.com/{key}"
    return PLACEHOLDER

POKENEAS = [
    {"id": 1, "nombre": "Pikachu",    "altura": 0.4, "habilidad": "Static",
     "imagen_key": "pikachu.png",    "frase": "¡Pika pika! La chispa nunca falta."},

    {"id": 2, "nombre": "Charmander", "altura": 0.6, "habilidad": "Blaze",
     "imagen_key": "charmander.png", "frase": "La llama crece con la voluntad."},

    {"id": 3, "nombre": "Squirtle",   "altura": 0.5, "habilidad": "Torrent",
     "imagen_key": "squirtle.png",   "frase": "Fluye, adapta y vence."},

    {"id": 4, "nombre": "Bulbasaur",  "altura": 0.7, "habilidad": "Overgrow",
     "imagen_key": "bulbasaur.png",  "frase": "La raíz del éxito es la paciencia."},

    {"id": 5, "nombre": "Eevee",      "altura": 0.3, "habilidad": "Adaptability",
     "imagen_key": "eevee.png",      "frase": "Cambiar es la mejor estrategia."},

    {"id": 6, "nombre": "Jigglypuff", "altura": 0.5, "habilidad": "Cute Charm",
     "imagen_key": "jigglypuff.png", "frase": "Duerme hoy, brilla mañana."},

    {"id": 7, "nombre": "Gengar",     "altura": 1.5, "habilidad": "Cursed Body",
     "imagen_key": "gengar.png",     "frase": "En la sombra también hay poder."},

    {"id": 8, "nombre": "Snorlax",    "altura": 2.1, "habilidad": "Thick Fat",
     "imagen_key": "snorlax.png",    "frase": "La calma es una fortaleza."},
]

def with_image_url(p):
    p = p.copy()
    p["imagen"] = s3_url(p["imagen_key"])
    return p
