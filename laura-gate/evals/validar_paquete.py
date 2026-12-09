"""Simula la validación de Avalon Gate (F3 §2.0, parche P3). Uso: python3 validar_paquete.py *.json"""
import json,sys,glob
ESTADO={"dato","inferencia","hipotesis","pendiente"}
ENUMS=[("producto.modelo",{"B2C","B2B","D2C",None}),
("coordenadas_avalon.c3_publico_temperatura.temperatura",{"frio","tibio","caliente",None}),
("senales_para_marco_copy.conoce_el_problema",{"si","no","mixto",None}),
("senales_para_marco_copy.tipo_decision",{"emocional","racional","mixta",None}),
("senales_para_marco_copy.decisor",{"individuo","comite",None})]
KEYS={"contrato":0,"version_contrato":0,"producto":["nombre","que_vende","industria","modelo","precio_visible"],
"coordenadas_avalon":["c1_industria_negocio","c2_objetivo_conversion","c3_publico_temperatura","c4_canal_captacion","c5_marca","c6_nivel_medicion"],
"senales_para_marco_copy":["conoce_el_problema","tipo_decision","decisor"],"falla_cliente":["en_palabras_del_cliente","estado"],
"fuga_venta":["aplica","punto","estado"],"hallazgos":0,"banco_mensaje":["objeciones","expresiones_cliente","hipotesis_titular"],
"diferenciacion":["patrones_competidores","hueco_sostenible"],"evidencia":["existe","falta","no_inventar"],
"claims":["restricciones","requiere_validacion_legal"],"preguntas_busqueda":0,"alerta_producto":0,"pendientes_para_avalon":0}
def get(d,p):
    for k in p.split("."): d=d[k]
    return d
def validar(d):
    f=[]
    if d.get("contrato")!="laura-gate->avalon-gate" or d.get("version_contrato")!="1.1": f.append("1: contrato o version_contrato != 1.1")
    for k,sub in KEYS.items():
        if k not in d: f.append(f"2: falta llave {k}"); continue
        if sub:
            for s in sub:
                if s not in d[k]: f.append(f"2: falta llave {k}.{s}")
    try:
        for p,ok in ENUMS:
            if get(d,p) not in ok: f.append(f"3: enum inválido en {p}")
        for c,v in d["coordenadas_avalon"].items():
            if v["estado"] not in ESTADO: f.append(f"3: estado inválido en {c}")
        for h in d["hallazgos"]:
            if h["semaforo"] not in {"verde","amarillo","rojo"}: f.append(f"5: semáforo no está en palabras ({h['id']})")
    except (KeyError,TypeError): pass
    try:
        if d["evidencia"]["no_inventar"] is not True: f.append("4: no_inventar != true")
        for c in ("c1_industria_negocio","c2_objetivo_conversion"):
            if d["coordenadas_avalon"][c]["estado"]!="dato": f.append(f"extra: {c} debe ser dato")
    except (KeyError,TypeError): pass
    return f
for fn in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])):
    d=json.load(open(fn,encoding="utf-8")); f=validar(d)
    if f: print(f"{fn}: RUTA B (inválido) -> {f}"); continue
    if d.get("alerta_producto"): print(f"{fn}: válido, pero ALERTA -> Avalon se detiene antes de la Propuesta"); continue
    pend=[c for c,v in d["coordenadas_avalon"].items() if v["estado"]=="pendiente"]
    if d["coordenadas_avalon"]["c3_publico_temperatura"]["temperatura"] is None: pend.append("c3.temperatura")
    print(f"{fn}: RUTA A (válido) -> pregunta solo: {pend or 'nada, va directo a Propuesta'}")
