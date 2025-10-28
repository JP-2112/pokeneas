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
    {"id":1,"nombre":"Arequipeon","altura":1.2,"habilidad":"Dulce Pegajoso","imagen_key":"arequipeon.png","frase":"La dulzura siempre encuentra su camino."},
    {"id":2,"nombre":"Silleton","altura":1.7,"habilidad":"Carga Floral","imagen_key":"silleton.png","frase":"Las flores cuentan historias de resistencia."},
    {"id":3,"nombre":"Trovador","altura":1.5,"habilidad":"Rima Crit","imagen_key":"trovador.png","frase":"La mejor defensa es una buena copla."},
    {"id":4,"nombre":"Montanero","altura":1.8,"habilidad":"Pulmon de Altura","imagen_key":"montanero.png","frase":"Donde otros se cansan, yo apenas empiezo."},
    {"id":5,"nombre":"Guayabai","altura":0.9,"habilidad":"Aroma Vital","imagen_key":"guayabai.png","frase":"Un aroma que despierta el animo."},
    {"id":6,"nombre":"Cafetal","altura":1.1,"habilidad":"Shot Espresso","imagen_key":"cafetal.png","frase":"La energia del grano, directo al corazon."},
    {"id":7,"nombre":"Arrierox","altura":1.6,"habilidad":"Mula de Carga","imagen_key":"arrierox.png","frase":"Camino largo, paso firme."},
]
def with_image_url(p):
    p = p.copy()
    p["imagen"] = s3_url(p["imagen_key"])
    return p
