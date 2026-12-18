# ANEXO E — SCRIPT generar_matriz.py

Escribir este código tal cual en `generar_matriz.py` cuando se pida /matriz.

````python
#!/usr/bin/env python3
"""Genera la Matriz Remor-IA (5 hojas) en .xlsx a partir de un JSON.
Uso: python3 generar_matriz.py datos.json salida.xlsx
JSON: {"marca":..., "intake":{keyword, objetivo, perfil, url, redes, comodin, horizonte, fecha},
 "tiburones":[{url,tipo,tier,comentarios,perfil_propio,resenas,gads,meta,marketplace,llm,velocidad,accion,estado}],
 "registro":[{url,vector,perfil,contenido,fecha,responsable,estado,notas}],
 "medicion":{"<métrica>":[baseline,dia5,dia15]},
 "sugerencias":{"SEO":[...],"GEO":[...],"AEO":[...],"Guerrilla":[...]}}
Estado tiburón: Pendiente|En curso|Con presencia|Inviable. Estado registro: publicado|pendiente|rechazado|eliminado.
"""
import json
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

AUTORIA = "Remor-IA v1.1 — Diseñado por Mauricio Ortega (@invernante) usando la metodología VIRGILIO."
NAVY, TEAL, GRIS = "0B2545", "13A89E", "F2F4F7"
HEAD_FONT = Font(bold=True, color="FFFFFF", name="Arial", size=10)
BODY_FONT = Font(name="Arial", size=10)
HEAD_FILL = PatternFill("solid", fgColor=NAVY)
ALT_FILL = PatternFill("solid", fgColor=GRIS)
THIN = Side(style="thin", color="D0D5DD")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
MAX_FILAS = 200
SN, TIERS = '"S,N"', '"1,2,3,C"'
VELOCIDAD = '"Inmediato,Rápido,Medio"'
ESTADO_TIB = '"Pendiente,En curso,Con presencia,Inviable"'
ESTADO_REG = '"publicado,pendiente,rechazado,eliminado"'
VECTORES = '"Comentario,Artículo,Perfil,Reseña,Post en grupo,Ad,Video"'


def titulo(ws, texto, ncols):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    c = ws.cell(row=1, column=1, value=texto)
    c.font = Font(bold=True, size=14, color=NAVY, name="Arial")


def encabezados(ws, fila, headers, anchos):
    for i, (h, w) in enumerate(zip(headers, anchos), start=1):
        c = ws.cell(row=fila, column=i, value=h)
        c.font, c.fill, c.border = HEAD_FONT, HEAD_FILL, BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[fila].height = 32
    ws.freeze_panes = ws.cell(row=fila + 1, column=1)


def celda(ws, r, col, valor, alt=False):
    c = ws.cell(row=r, column=col, value=valor)
    c.font, c.border, c.alignment = BODY_FONT, BORDER, WRAP
    if alt:
        c.fill = ALT_FILL
    return c


def validar(ws, formula, rango):
    dv = DataValidation(type="list", formula1=formula, allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rango)


def pie(ws, fila):
    ws.cell(row=fila, column=1, value=AUTORIA).font = Font(italic=True, size=8, color="667085", name="Arial")


def hoja_intake(wb, d):
    ws = wb.active
    ws.title = "1. Intake"
    titulo(ws, f"Matriz Remor-IA — {d.get('marca', '')}".strip(" —"), 2)
    encabezados(ws, 3, ["Campo", "Valor"], [32, 70])
    it = d.get("intake", {})
    campos = [("Keyword nuclear", "keyword"), ("Objetivo", "objetivo"), ("Perfil de ejecución", "perfil"),
              ("URL del sitio web", "url"), ("Redes sociales principales", "redes"),
              ("URLs comodín (nicho)", "comodin"), ("Horizonte temporal", "horizonte"),
              ("Fecha de ejecución", "fecha")]
    for i, (label, key) in enumerate(campos, start=4):
        celda(ws, i, 1, label).font = Font(bold=True, name="Arial", size=10)
        celda(ws, i, 2, it.get(key, ""))
    validar(ws, '"Awareness,Autoridad,Conversión"', "B5")
    validar(ws, '"Marca oficial,Pepito Pérez,Mixto"', "B6")
    validar(ws, '"Inmediato (días),Corto (1-2 semanas),Medio (1 mes)"', "B10")
    pie(ws, 14)


def hoja_tiburones(wb, d):
    ws = wb.create_sheet("2. Tiburones")
    headers = ["#", "URL Tiburón", "Tipo de sitio", "Tier (1/2/3/C)", "Comentarios abiertos (S/N)",
               "Perfil/Contenido propio posible (S/N)", "Reseñas (S/N)", "Google Ads Display viable (S/N)",
               "Meta Ads viable (S/N)", "Marketplace Ads (S/N)", "Citado por LLMs (S/N)",
               "Velocidad (Inmediato/Rápido/Medio)", "Acción recomendada", "Estado"]
    titulo(ws, "Hoja 2 — Matriz de Tiburones", len(headers))
    encabezados(ws, 3, headers, [5, 42, 16, 9, 12, 14, 10, 13, 11, 12, 11, 14, 46, 14])
    keys = ["url", "tipo", "tier", "comentarios", "perfil_propio", "resenas", "gads", "meta",
            "marketplace", "llm", "velocidad", "accion", "estado"]
    for n, t in enumerate(d.get("tiburones", []), start=1):
        celda(ws, 3 + n, 1, n, n % 2 == 0)
        for j, k in enumerate(keys, start=2):
            celda(ws, 3 + n, j, t.get(k, ""), n % 2 == 0)
    ult = 3 + MAX_FILAS
    validar(ws, TIERS, f"D4:D{ult}")
    validar(ws, SN, f"E4:K{ult}")
    validar(ws, VELOCIDAD, f"L4:L{ult}")
    validar(ws, ESTADO_TIB, f"N4:N{ult}")
    ws.conditional_formatting.add(f"N4:N{ult}", FormulaRule(formula=['$N4="Con presencia"'],
                                  fill=PatternFill("solid", fgColor="D1FADF")))
    ws.cell(row=2, column=1, value=("Tier 1: Reddit, GBP, YouTube, Quora · Tier 2: Medium, LinkedIn, "
            "WordPress.com, Blogger · Tier 3: directorios/reseñas, grupos FB, TikTok, Pinterest · C: comodín. "
            "Estado 'Con presencia' cuenta para el Remor-IA Score.")).font = Font(italic=True, size=9, name="Arial")


def hoja_registro(wb, d):
    ws = wb.create_sheet("3. Registro")
    headers = ["#", "URL Tiburón", "Vector usado", "Perfil ejecutor", "Contenido publicado (literal o resumen)",
               "Fecha y hora", "Responsable", "Estado", "Notas"]
    titulo(ws, "Hoja 3 — Registro de Ejecución", len(headers))
    encabezados(ws, 3, headers, [5, 40, 15, 16, 60, 17, 16, 13, 30])
    keys = ["url", "vector", "perfil", "contenido", "fecha", "responsable", "estado", "notas"]
    for n, t in enumerate(d.get("registro", []), start=1):
        celda(ws, 3 + n, 1, n, n % 2 == 0)
        for j, k in enumerate(keys, start=2):
            celda(ws, 3 + n, j, t.get(k, ""), n % 2 == 0)
    ult = 3 + MAX_FILAS
    validar(ws, VECTORES, f"C4:C{ult}")
    validar(ws, '"Marca oficial,Pepito Pérez"', f"D4:D{ult}")
    validar(ws, ESTADO_REG, f"H4:H{ult}")
    ws.conditional_formatting.add(f"H4:H{ult}", FormulaRule(
        formula=['OR($H4="rechazado",$H4="eliminado")'], fill=PatternFill("solid", fgColor="FEE4E2")))


def hoja_medicion(wb, d):
    ws = wb.create_sheet("4. Medición")
    titulo(ws, "Hoja 4 — Medición", 5)
    encabezados(ws, 3, ["Métrica", "Baseline (Día 0)", "Corte 1 (Día 5)", "Corte 2 (Día 15)", "Delta"],
                [48, 24, 16, 16, 12])
    metricas = ["Remor-IA Score (% de top 10 con presencia)", "AI Citation Score — ChatGPT (sí/no → %)",
                "AI Citation Score — Perplexity (sí/no → %)", "AI Citation Score — Google AI Overview (sí/no → %)",
                "Rémoras activas (no eliminadas)", "Rémoras eliminadas/rechazadas", "Tasa de supervivencia (%)",
                "Nuevos tiburones detectados desde Día 0"]
    med = d.get("medicion", {})
    for i, m in enumerate(metricas, start=4):
        celda(ws, i, 1, m).font = Font(bold=True, name="Arial", size=10)
        vals = med.get(m, ["", "", ""])
        for j in range(3):
            celda(ws, i, 2 + j, vals[j] if j < len(vals) else "")
        celda(ws, i, 5, f'=IF(AND(ISNUMBER(D{i}),ISNUMBER(B{i})),D{i}-B{i},"")')
    base = 14
    ws.cell(row=base, column=1, value="Estado actual (se recalcula desde Hojas 2 y 3)").font = \
        Font(bold=True, size=12, color=TEAL, name="Arial")
    R, T, V = "'3. Registro'!H4:H1000", "'2. Tiburones'!N4:N1000", "'3. Registro'!C4:C1000"
    vec = ",".join(f'COUNTIF({V},"{x}")' for x in
                   ["Comentario", "Artículo", "Perfil", "Reseña", "Post en grupo", "Ad", "Video"])
    vivos = [
        ("Remor-IA Score actual (%)", f'=COUNTIF({T},"Con presencia")/10*100', "0"),
        ("Rémoras registradas", "=COUNTA('3. Registro'!B4:B1000)", "0"),
        ("Rémoras activas (publicado)", f'=COUNTIF({R},"publicado")', "0"),
        ("Rémoras eliminadas/rechazadas", f'=COUNTIF({R},"eliminado")+COUNTIF({R},"rechazado")', "0"),
        ("Tasa de supervivencia actual", f'=IF(B{base+2}=0,"",B{base+3}/B{base+2})', "0%"),
        ("Vector con mayor peso (% del total)", f'=IF(B{base+2}=0,"",MAX({vec})/B{base+2})', "0%"),
        ("Horas totales del ciclo (diligenciar)", None, "0.0"),
        ("Costo por rémora activa (h) — benchmark ≤ 0,3",
         f'=IF(OR(B{base+3}=0,B{base+7}=""),"",B{base+7}/B{base+3})', "0.00"),
    ]
    for k, (lab, f, fmt) in enumerate(vivos, start=base + 1):
        celda(ws, k, 1, lab).font = Font(bold=True, name="Arial", size=10)
        c = celda(ws, k, 2, f)
        c.number_format = fmt
        if f is None:
            c.font = Font(color="0000FF", name="Arial", size=10)
    rb = base + 11
    ws.cell(row=rb, column=1, value="Rúbrica de evaluación — Día 15 (Pasa/No pasa)").font = \
        Font(bold=True, size=12, color=TEAL, name="Arial")
    criterios = ["1. Remor-IA Score ≥ 40% al Día 5", "2. Supervivencia ≥ 70% al Día 15",
                 "3. Tiempo de ejecución ≤ 4 horas", "4. Test de Unicidad: 0 rémoras genéricas",
                 "5. Anti-Slop: 0 violaciones", "6. Anti-Purple Prose: 0 violaciones", "7. Registro completo",
                 "8. CTA verificable en 100% de rémoras", "9. Ningún vector > 50% de las rémoras"]
    for k, crit in enumerate(criterios, start=rb + 1):
        celda(ws, k, 1, crit)
        celda(ws, k, 2, "")
    validar(ws, '"Pasa,No pasa"', f"B{rb+1}:B{rb+9}")
    tot = rb + 10
    celda(ws, tot, 1, "Puntaje (de 9)").font = Font(bold=True, name="Arial", size=10)
    celda(ws, tot, 2, f'=COUNTIF(B{rb+1}:B{rb+9},"Pasa")')
    celda(ws, tot + 1, 1, "Veredicto").font = Font(bold=True, name="Arial", size=10)
    celda(ws, tot + 1, 2, f'=IF(COUNTA(B{rb+1}:B{rb+9})<9,"Rúbrica incompleta",IF(B{tot}=9,"Ciclo excelente",'
          f'IF(B{tot}>=7,"Ciclo aprobado",IF(B{tot}>=5,"Ciclo con observaciones","Ciclo fallido — detener"))))')
    pie(ws, tot + 3)


def hoja_sugerencias(wb, d):
    ws = wb.create_sheet("5. Sugerencias")
    titulo(ws, "Hoja 5 — Sugerencias Tácticas", 3)
    encabezados(ws, 3, ["Bloque", "#", "Sugerencia (con razón operativa)"], [14, 5, 110])
    sug, r = d.get("sugerencias", {}), 4
    for bloque in ["SEO", "GEO", "AEO", "Guerrilla"]:
        for n, s in enumerate(sug.get(bloque, []) or ["(pendiente — requiere Fase R ejecutada)"], start=1):
            celda(ws, r, 1, bloque).font = Font(bold=True, name="Arial", size=10, color=NAVY)
            celda(ws, r, 2, n)
            celda(ws, r, 3, s)
            r += 1
    pie(ws, r + 2)


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 generar_matriz.py datos.json salida.xlsx")
    with open(sys.argv[1], encoding="utf-8") as fh:
        d = json.load(fh)
    if not d.get("intake", {}).get("keyword"):
        sys.exit("R3: falta el intake (keyword nuclear). No se genera la Matriz sin intake.")
    wb = Workbook()
    hoja_intake(wb, d)
    hoja_tiburones(wb, d)
    hoja_registro(wb, d)
    hoja_medicion(wb, d)
    hoja_sugerencias(wb, d)
    wb.save(sys.argv[2])
    print(f"Matriz generada: {sys.argv[2]}")


if __name__ == "__main__":
    main()
````

---
*Remor-IA v1.1 (skill) — Framework v1.0 (Fase 2) · Playbook v1.0 (Fase 3) · GEM v1.0 (Fase 4).*
*Diseñado por Mauricio Ortega (@invernante) usando la metodología VIRGILIO. Contacto: bit.ly/invernante | +573152608556 | mauricio.ortega@digma.co*

---
*Parte de la skill remor-ia · Mauricio Ortega (@invernante) · MIT (ver LICENSE del repositorio)*
