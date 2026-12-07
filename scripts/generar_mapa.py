"""Mapa de contribuciones del último año con los colores de GitHub (tema claro y oscuro).

Lee el calendario público del usuario (incluye las contribuciones privadas si el perfil las muestra).
Uso: GITHUB_TOKEN=<cualquier token> python generar_mapa.py <usuario> <carpeta_salida>
"""
import json, os, sys, urllib.request

PALETAS = {  # escala azul de GitHub (Primer)
    "claro":  {"fondo": "#ffffff", "texto": "#59636e", "NONE": "#eff2f5", "FIRST_QUARTILE": "#b6e3ff",
               "SECOND_QUARTILE": "#54aeff", "THIRD_QUARTILE": "#0969da", "FOURTH_QUARTILE": "#0a3069"},
    "oscuro": {"fondo": "#0d1117", "texto": "#9198a1", "NONE": "#151b23", "FIRST_QUARTILE": "#0c2d6b",
               "SECOND_QUARTILE": "#1158c7", "THIRD_QUARTILE": "#388bfd", "FOURTH_QUARTILE": "#79c0ff"},
}
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
CELDA, PASO, IZQ, ARRIBA = 10, 13, 30, 20


def calendario(usuario, token):
    q = {"query": 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionLevel}}}}}}',
         "variables": {"u": usuario}}
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps(q).encode(),
                                 headers={"Authorization": f"bearer {token}", "User-Agent": "mapa-perfil"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def svg(cal, p):
    semanas = cal["weeks"]
    ancho, alto = IZQ + len(semanas) * PASO + 10, ARRIBA + 7 * PASO + 28
    fam = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
    f = fam + ' font-size="10"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}">',
           f'<rect width="100%" height="100%" rx="6" fill="{p["fondo"]}"/>']
    mes_previo = None
    for i, s in enumerate(semanas):
        x = IZQ + i * PASO
        mes = int(s["contributionDays"][0]["date"][5:7])
        if mes != mes_previo and i < len(semanas) - 2:
            out.append(f'<text x="{x}" y="{ARRIBA - 6}" {f} fill="{p["texto"]}">{MESES[mes - 1]}</text>')
            mes_previo = mes
        for d in s["contributionDays"]:
            y = ARRIBA + d["weekday"] * PASO
            out.append(f'<rect x="{x}" y="{y}" width="{CELDA}" height="{CELDA}" rx="2" fill="{p[d["contributionLevel"]]}"/>')
    for dia, fila in (("lun", 1), ("mié", 3), ("vie", 5)):
        out.append(f'<text x="4" y="{ARRIBA + fila * PASO + 9}" {f} fill="{p["texto"]}">{dia}</text>')
    total = f'{cal["totalContributions"]:,}'.replace(",", ".")
    out.append(f'<text x="{IZQ}" y="{alto - 9}" {fam} font-size="12" fill="{p["texto"]}">{total} contribuciones en el último año</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    usuario, salida = sys.argv[1], sys.argv[2]
    cal = calendario(usuario, os.environ["GITHUB_TOKEN"])
    os.makedirs(salida, exist_ok=True)
    for tema, p in PALETAS.items():
        with open(os.path.join(salida, f"mapa-{tema}.svg"), "w", encoding="utf-8") as fh:
            fh.write(svg(cal, p))
    print(cal["totalContributions"])
