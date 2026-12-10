#!/usr/bin/env python3
"""
Motor de liquidación PILA para independientes por prestación de servicios (Colombia).

Calcula IBC, salud, pensión, Fondo de Solidaridad Pensional (FSP) y ARL a partir
del valor bruto (sin IVA) de las cuentas de cobro de un mes. Opcionalmente valida
un valor cobrado/propuesto contra el cálculo correcto.

Uso:
  python liquidar.py --ingresos 5000000 --riesgo 1
  python liquidar.py --ingresos 3000000 4500000 --riesgo 4 --smmlv 1750905
  python liquidar.py --ingresos 6000000 --riesgo 1 --propuesto-total 720000 --propuesto-arl 12600
  python liquidar.py --ingresos 1200000 --riesgo 1 --json

Reglas (ver references/parametros-2026.md para fuentes):
- IBC = 40% de la suma de ingresos brutos del mes (sin IVA, sin deducir costos).
- Si la suma de ingresos < 1 SMMLV: no hay obligación de cotizar (se informa
  el valor voluntario sobre 1 SMMLV).
- Piso: IBC >= 1 SMMLV. Tope: IBC <= 25 SMMLV.
- Salud 12.5%, pensión 16%, ambas a cargo del contratista.
- FSP: 1% desde 4 SMMLV; 1.2/1.4/1.6/1.8% en los tramos 16-17/17-18/18-19/19-20;
  2% desde 20 SMMLV (Ley 797/2003, art. 8).
- ARL: I 0.522%, II 1.044%, III 2.436%, IV 4.350%, V 6.960%.
  Riesgo IV y V la paga el contratante. Con contrato de 1 mes o menos, la ARL
  de riesgo I-III no es obligatoria.
- Redondeo PILA: IBC al peso superior; cada aporte al múltiplo de 100 superior.
"""
import argparse
import json
import math
import sys

SMMLV_2026 = 1_750_905

TARIFA_SALUD = 0.125
TARIFA_PENSION = 0.16
TARIFAS_ARL = {1: 0.00522, 2: 0.01044, 3: 0.02436, 4: 0.04350, 5: 0.06960}
ROMANO = {0: "No aplica", 1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}


def redondear_aporte(valor: float) -> int:
    """Múltiplo de 100 superior (regla de liquidación PILA)."""
    if valor <= 0:
        return 0
    return int(math.ceil(round(valor, 6) / 100.0) * 100)


def tarifa_fsp(ibc: float, smmlv: int) -> float:
    r = ibc / smmlv
    if r < 4:
        return 0.0
    if r < 16:
        return 0.01
    if r < 17:
        return 0.012
    if r < 18:
        return 0.014
    if r < 19:
        return 0.016
    if r < 20:
        return 0.018
    return 0.02


def liquidar(ingresos, riesgo, smmlv=SMMLV_2026, contrato_corto=False,
             propuesto_total=None, propuesto_arl=None):
    total_ingresos = float(sum(ingresos))
    base_40 = total_ingresos * 0.40
    obligado = total_ingresos >= smmlv

    # IBC con piso y tope
    if base_40 < smmlv:
        ibc_crudo, regla_ibc = float(smmlv), "piso_smmlv"
    elif base_40 > 25 * smmlv:
        ibc_crudo, regla_ibc = float(25 * smmlv), "tope_25_smmlv"
    else:
        ibc_crudo, regla_ibc = base_40, "cuarenta_por_ciento"
    if not obligado:
        regla_ibc = "no_obligado_voluntario_sobre_smmlv"
    ibc = int(math.ceil(round(ibc_crudo, 6)))

    salud = redondear_aporte(ibc * TARIFA_SALUD)
    pension = redondear_aporte(ibc * TARIFA_PENSION)
    t_fsp = tarifa_fsp(ibc, smmlv)
    fsp = redondear_aporte(ibc * t_fsp)

    # ARL
    t_arl = TARIFAS_ARL.get(riesgo, 0.0)
    arl = redondear_aporte(ibc * t_arl)
    if riesgo == 0:
        arl_pagador, arl_nota = "no_aplica", "Sin afiliación a ARL indicada."
    elif riesgo >= 4:
        arl_pagador = "contratante"
        arl_nota = ("Riesgo IV/V: la ARL la paga el contratante (Decreto 1072/2015). "
                    "No se descuenta al contratista.")
    elif contrato_corto:
        arl_pagador = "opcional"
        arl_nota = ("Contrato de 1 mes o menos con riesgo I-III: afiliación a ARL no "
                    "obligatoria. Se muestra el valor si decide cotizar.")
    else:
        arl_pagador = "contratista"
        arl_nota = "Riesgo I-III: la ARL la paga el contratista."

    arl_contratista = arl if arl_pagador == "contratista" else 0
    total_contratista = salud + pension + fsp + arl_contratista

    res = {
        "smmlv": smmlv,
        "ingresos": [int(x) if float(x).is_integer() else x for x in ingresos],
        "total_ingresos": int(round(total_ingresos)),
        "base_40": int(round(base_40)),
        "obligado_a_cotizar": obligado,
        "ibc": ibc,
        "ibc_en_smmlv": round(ibc / smmlv, 4),
        "regla_ibc": regla_ibc,
        "riesgo": ROMANO.get(riesgo, str(riesgo)),
        "aportes": {
            "salud": {"tarifa_pct": 12.5, "valor": salud},
            "pension": {"tarifa_pct": 16.0, "valor": pension},
            "fsp": {"tarifa_pct": round(t_fsp * 100, 2), "valor": fsp},
            "arl": {"tarifa_pct": round(t_arl * 100, 3), "valor": arl,
                    "pagador": arl_pagador, "nota": arl_nota},
        },
        "total_pila_contratista": total_contratista,
        "arl_a_cargo_contratante": arl if arl_pagador == "contratante" else 0,
        "recibe_en_mano": int(round(total_ingresos)) - (total_contratista if obligado else 0),
    }

    if propuesto_total is not None:
        dif = int(round(propuesto_total)) - total_contratista
        hallazgos = []
        tolerancia = 400  # redondeos a 100 en hasta 4 conceptos
        if abs(dif) <= tolerancia:
            veredicto = "correcto"
        elif dif > 0:
            veredicto = "sobrecobro"
        else:
            veredicto = "faltante"
        if not obligado and propuesto_total > 0:
            hallazgos.append("Ingreso del mes inferior a 1 SMMLV: no hay obligación de cotizar; "
                             "el pago sería voluntario.")
        if propuesto_arl and propuesto_arl > 0 and arl_pagador == "contratante":
            hallazgos.append(f"Se cobra ARL ${int(propuesto_arl):,} al contratista con riesgo "
                             f"{ROMANO[riesgo]}: le corresponde al contratante.".replace(",", "."))
        if propuesto_arl is not None and arl_pagador == "contratista":
            d_arl = int(round(propuesto_arl)) - arl
            if abs(d_arl) > 100:
                hallazgos.append(f"ARL cobrada ${int(propuesto_arl):,} vs correcta ${arl:,} "
                                 f"(diferencia ${d_arl:,}).".replace(",", "."))
        if veredicto == "sobrecobro" and not hallazgos:
            hallazgos.append("El exceso puede ser un aporte voluntario a pensión, una tarifa "
                             "ARL mayor o una base (IBC) distinta al 40%. Pedir la planilla.")
        res["validacion"] = {
            "propuesto_total": int(round(propuesto_total)),
            "correcto_total": total_contratista,
            "diferencia": dif,
            "veredicto": veredicto,
            "hallazgos": hallazgos,
        }
    return res


def pesos(v: int) -> str:
    return "$" + f"{int(v):,}".replace(",", ".")


def imprimir(res):
    a = res["aportes"]
    print(f"SMMLV: {pesos(res['smmlv'])}")
    print(f"Total ingresos: {pesos(res['total_ingresos'])}  |  40%: {pesos(res['base_40'])}")
    print(f"Obligado a cotizar: {'sí' if res['obligado_a_cotizar'] else 'NO (ingreso < 1 SMMLV)'}")
    print(f"IBC: {pesos(res['ibc'])}  ({res['ibc_en_smmlv']} SMMLV)  regla: {res['regla_ibc']}")
    print(f"Salud 12.5%: {pesos(a['salud']['valor'])}")
    print(f"Pensión 16%: {pesos(a['pension']['valor'])}")
    print(f"FSP {a['fsp']['tarifa_pct']}%: {pesos(a['fsp']['valor'])}")
    print(f"ARL riesgo {res['riesgo']} {a['arl']['tarifa_pct']}%: {pesos(a['arl']['valor'])} "
          f"[pagador: {a['arl']['pagador']}]")
    print(f"  {a['arl']['nota']}")
    print(f"TOTAL PILA contratista: {pesos(res['total_pila_contratista'])}")
    if res["arl_a_cargo_contratante"]:
        print(f"ARL a cargo del contratante: {pesos(res['arl_a_cargo_contratante'])}")
    print(f"Recibe en mano: {pesos(res['recibe_en_mano'])}")
    if "validacion" in res:
        v = res["validacion"]
        print(f"VALIDACIÓN: propuesto {pesos(v['propuesto_total'])} vs correcto "
              f"{pesos(v['correcto_total'])} -> {v['veredicto']} (dif {v['diferencia']:+,})"
              .replace(",", "."))
        for h in v["hallazgos"]:
            print(f"  - {h}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ingresos", nargs="+", type=float, required=True,
                   help="Valor bruto sin IVA de cada cuenta de cobro del mes")
    p.add_argument("--riesgo", type=int, choices=range(0, 6), required=True,
                   help="Nivel de riesgo ARL 1-5; 0 si no aplica")
    p.add_argument("--smmlv", type=int, default=SMMLV_2026)
    p.add_argument("--contrato-corto", action="store_true",
                   help="Contrato de duración igual o inferior a 1 mes")
    p.add_argument("--propuesto-total", type=float, help="Valor total cobrado/propuesto a validar")
    p.add_argument("--propuesto-arl", type=float, help="Valor de ARL cobrado (opcional)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    if any(x < 0 for x in args.ingresos):
        sys.exit("Los ingresos no pueden ser negativos.")

    res = liquidar(args.ingresos, args.riesgo, args.smmlv, args.contrato_corto,
                   args.propuesto_total, args.propuesto_arl)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        imprimir(res)


if __name__ == "__main__":
    main()
