"""Prueba 12: ¿encuentra el buscador nuevo una tabla para la carta?

Uso:  python3 -I analisis/prueba_buscar_tabla.py . calibrar | comprobar

La nota mide cuánto se parece a castellano lo que sale. Con textos de control se sabe qué nota da una tabla bien encontrada y cuál un texto sin sentido (signos barajados). La tabla que salga para el pasaje A se
guarda para la prueba 13; no es una lectura mientras no funcione en el pasaje reservado.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador as bu
import cifra_comun as cc

SEED = 20280012
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_buscar_tabla"
CASOS = [("S2", 14), ("S3", 6), ("barajado", 6)]
N_B = 298                                   # signos del pasaje reservado


def caso(clase, i, pal):
    """Control i de una clase: los 865 primeros signos para buscar y los 298 siguientes, reservados como en la carta."""
    rng = np.random.default_rng([SEED, [c for c, _ in CASOS].index(clase), i])
    s, verdad = cc.control(rng, pal, "S2" if clase == "barajado" else clase, cc.N_A + N_B)
    ids = {v: k for k, v in enumerate(dict.fromkeys(s.tolist()))}      # los números bajos salen en la primera parte
    x = np.array([ids[v] for v in s.tolist()])
    if clase == "barajado":
        x[:cc.N_A] = rng.permutation(x[:cc.N_A])
    return x, verdad


if __name__ == "__main__":
    L, p1 = bu.modelo(cc.palabras(ROOT, 2))
    if sys.argv[2] == "calibrar":
        pal, filas, tablas = cc.palabras(ROOT, 1), [], []
        for clase, n in CASOS:
            for i in range(n):
                x, verdad = caso(clase, i, pal)
                a = x[:cc.N_A]
                v, t = bu.buscar(a, L, p1, 1000 * i + 7, 16)
                ok = bu.acierto(a, t[0], bu.verdadera(a, verdad[:cc.N_A])) if clase != "barajado" else ""
                filas.append([clase, i, int(a.max()) + 1, round(float(v[0]), 4), round(bu.acuerdo(a, t), 4), round(ok, 4) if ok != "" else ""])
                tablas.append([clase, i, " ".join(map(str, t[0]))])
                print(*filas[-1], sep=" | ", flush=True)
        cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "caso", "signos_distintos", "nota", "acuerdo_dos_mejores", "acierto"], filas)
        cc.escribir(RES / f"{PRE}_tablas_control.csv", ["clase", "caso", "tabla"], tablas)
        malas = [f[3] for f in filas if f[0] == "barajado" or f[5] < 0.3]
        umbral = max(malas) + 0.05
        buenas = [f for f in filas if f[0] in ("S2", "S3") and f[5] >= 0.6]
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 12, "medida_principal": "nota de la mejor tabla de 16 arranques en el pasaje A (base y raya, lector 1)",
            "umbral": round(umbral, 4), "como_se_fija": "la nota más alta de los controles barajados o mal resueltos (acierto menor del 30 %), más 0,05",
            "controles_bien_resueltos_S2_S3": f"{len(buenas)} de {sum(f[0] in ('S2', 'S3') for f in filas)}, y {sum(f[3] > umbral for f in buenas)} de ellos superan el umbral",
            "P1": "la nota de la carta supera el umbral", "P2": "sus dos mejores tablas leen igual al menos la mitad del texto",
            "lectura": "superarlo es señal fuerte; no superarlo dice poco, porque el buscador tampoco resuelve una buena parte de los controles",
            "ya_visto": "pruebas 2 a 11; con el buscador antiguo la carta dio -4,50 y barajada -4,71"})
    else:
        import json
        umbral = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["umbral"]
        S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
        nombres, x = sorted(set(S)), cc.a_enteros(S)
        v, t = bu.buscar(x, L, p1, SEED, 16)
        w = [float(bu.buscar(np.random.default_rng([SEED, 99, i]).permutation(x), L, p1, SEED + 100 * i, 16)[0][0]) for i in (1, 2, 3)]
        fila = [len(x), round(float(v[0]), 4), umbral, int(v[0] > umbral), round(bu.acuerdo(x, t), 4), round(max(w), 4), " ".join(f"{n:.3f}" for n in v)]
        print(*fila, sep=" | ")
        cc.escribir(RES / f"{PRE}.csv", ["signos", "nota", "umbral", "supera", "acuerdo_dos_mejores", "mejor_barajada", "notas_de_los_16"], [fila])
        cc.escribir(RES / f"{PRE}_tabla_provisional.csv", ["signo", "veces", "valor_provisional"], [[s, int((x == i).sum()), bu.UNIDADES[t[0][i]]] for i, s in enumerate(nombres)])
