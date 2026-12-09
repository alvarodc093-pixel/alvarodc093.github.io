"""Genera el CV en PDF (español e inglés) a partir de los datos de este archivo.

Diseño pensado para los ATS (los programas que filtran candidaturas):
una sola columna, texto real (no imágenes), secciones con nombres estándar
y orden lógico de lectura. Se imprime con Microsoft Edge sin ventana.

Uso:  python cv/generar_cv.py
"""

import html
import subprocess
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
GH = "https://github.com/alvarodc093-pixel"

CONTACTO = {
    "telefono": "+34 642 783 118",
    "email": "alvarodc093@gmail.com",
    "linkedin": "linkedin.com/in/alvaro-domingo",
    "github": "github.com/alvarodc093-pixel",
    "web": "alvarodc093-pixel.github.io/alvarodc093.github.io",
}

ES = {
    "archivo": "CV_Alvaro_Domingo.pdf",
    "lang": "es",
    "titulo": "Data Analyst · IA aplicada · SQL · Python · Power BI · Machine Learning",
    "ubicacion": "Cádiz y Sevilla, España · Remoto o híbrido",
    "secciones": ["Perfil", "Habilidades", "Proyectos", "Experiencia", "Formación", "Idiomas"],
    "perfil": (
        "Data Analyst formado en el bootcamp de Data Analyst e IA de Upgrade Hub, con prácticas en empresa. "
        "Convierto datos en decisiones de negocio con SQL, Python y Power BI: análisis con funciones de ventana, "
        "dashboards con DAX, A/B testing, segmentación de clientes y modelos de machine learning. He puesto en "
        "producción una app con un asistente de IA generativa (RAG con LLM y embeddings). Mis proyectos usan datos "
        "reales, tienen tests automatizados y se pueden reproducir. Vengo del sector dental digital (CAD/CAM), de "
        "donde traigo rigor, control de calidad y trato con el cliente. Busco mi primer puesto como Data Analyst."
    ),
    "habilidades": [
        ("SQL", "CTEs, funciones de ventana, cohortes, controles de calidad de datos · DuckDB, SQLite, dbt"),
        ("Python", "Pandas, NumPy, SciPy, statsmodels, Matplotlib, Plotly, Streamlit"),
        ("Machine Learning", "scikit-learn, regresión, clasificación, validación temporal, métricas de evaluación"),
        ("IA generativa", "LLM (Claude, DeepSeek), RAG con citas a las fuentes, embeddings con Ollama, ChromaDB, prompt engineering"),
        ("Business Intelligence", "Power BI (modelo en estrella, DAX, Power Query), Microsoft Fabric, Excel, KPIs, data storytelling"),
        ("Estadística", "A/B testing, intervalos de confianza, bootstrap, inferencia bayesiana, regresión logística, CLV"),
        ("Datos y buenas prácticas", "ETL, APIs REST, Git y GitHub, GitHub Actions (CI), pytest"),
    ],
    "proyectos": [
        ("Steam Launch Radar: machine learning e IA generativa (proyecto final)", "Python · scikit-learn · LLM/RAG · Power BI",
         f"{GH}/steam-launch-radar", "https://steam-launch-radar.vercel.app", [
            "App web en producción que estima las reseñas de un juego a 30 días con las de sus primeros 3, 7 o 14 días. 3.019 lanzamientos reales, validado en 604 que el modelo no había visto.",
            "Precisión del 95 % cuando el día 7 avisa de que un lanzamiento va «por debajo». Incluye un asistente RAG (LLM y embeddings) que cita sus fuentes y un dashboard de Power BI.",
        ]),
        ("Olist: análisis SQL de un e-commerce real", "SQL · DuckDB", f"{GH}/Olist-SQL-Analysis", "https://alvarodc093-pixel.github.io/Olist-SQL-Analysis/", [
            "11 consultas sobre 97.905 pedidos: cohortes, recompra, Pareto de categorías, logística y vendedores. 13 controles de calidad de datos y 20 tests.",
            "Hallazgos: solo el 3 % de los clientes repite compra y un retraso de más de 7 días baja la valoración media de 4,3 a 1,7.",
        ]),
        ("Contoso Retail: dashboard de ventas", "Power BI · DAX · Power Query", f"{GH}/Contoso-Retail-PowerBI", "https://alvarodc093-pixel.github.io/Contoso-Retail-PowerBI/", [
            "Informe de 5 páginas sobre 224.000 ventas con modelo en estrella y 28 medidas DAX (año anterior, acumulado, objetivo, clientes nuevos).",
            "Medidas DAX validadas contra SQL en 10 años de datos. KPI de 2025: −7,5 % en ventas y 85,7 % del objetivo.",
        ]),
        ("Segmentación RFM y valor de vida del cliente (CLV)", "Python · Pandas · SciPy", f"{GH}/Customer-Segmentation-RFM", "https://alvarodc093-pixel.github.io/Customer-Segmentation-RFM/", [
            "10 segmentos con acciones de marketing para 5.852 clientes. Modelos BG/NBD y Gamma-Gamma programados desde cero.",
            "Validado en 6 meses no vistos: 2 % de error en las compras previstas. El 20 % de clientes con más valor previsto concentra el 73 % del gasto real.",
        ]),
        ("A/B test de una campaña publicitaria", "Python · SciPy · statsmodels", f"{GH}/Marketing-AB-Test", "https://alvarodc093-pixel.github.io/Marketing-AB-Test/", [
            "588.101 usuarios: +43 % de conversión (IC 95 %: +30 % a +58 %) con test z, bootstrap y enfoque bayesiano, ajustado con regresión logística.",
            "Solo el 30 % de las compras se debe a los anuncios y el efecto aparece a partir de 25 impresiones. Calculado el CPM máximo rentable.",
        ]),
    ],
    "experiencia": [
        ("Data Analyst (prácticas)", "ESTADRIN SEGUR SL · Rota", "jun. 2026 – sep. 2026", [
            "Consultas SQL (JOINs, agregaciones y subconsultas) y limpieza de datos con Python (Pandas) para preparar la información de negocio.",
            "Dashboards en Power BI para el seguimiento de KPIs, análisis exploratorio (EDA) e informes para apoyar la toma de decisiones.",
        ]),
        ("Empleado de supermercado", "Comercio minorista", "2025 – 2026", []),
        ("Administrador", "Negocio propio", "2022 – 2025", [
            "Gestión del negocio: administración, control de ingresos y gastos, y relación con clientes y proveedores.",
        ]),
        ("Diseñador CAD/CAM", "Sector dental · Sevilla", "may. 2022 – nov. 2022", [
            "Flujo digital de trabajos de clínicas con Exocad: diseño, preparación para fresado e impresión 3D, y control de calidad.",
        ]),
        ("Técnico de laboratorio dental", "Digital Dental Box · El Puerto de Santa María", "sep. 2020 – may. 2022", [
            "Fabricación de prótesis en todas sus fases con estándares estrictos de precisión y control de calidad.",
        ]),
        ("Hostelería y mudanzas", "Varios empleadores", "2015 – 2020", []),
        ("Higienista dental", "Clínica Dental Bahía · Cádiz", "dic. 2014 – jul. 2015", []),
    ],
    "formacion": [
        ("Bootcamp de Data Analyst e IA", "Upgrade Hub", "may. 2026 – oct. 2026",
         "Python, SQL, Power BI, Microsoft Fabric, Streamlit, EDA, machine learning, data storytelling, LLM y RAG."),
        ("Técnico Superior en Prótesis Dentales", "Escuela Esprohident", "2018 – 2020", ""),
        ("Técnico Superior en Higiene Bucodental", "Cesur", "2013 – 2014", ""),
    ],
    "idiomas": "español (nativo), inglés (bilingüe; nacionalidad estadounidense)",
    "portafolio": "Portafolio con proyectos y demos",
}

EN = {
    "archivo": "CV_Alvaro_Domingo_EN.pdf",
    "lang": "en",
    "titulo": "Data Analyst · Applied AI · SQL · Python · Power BI · Machine Learning",
    "ubicacion": "Cádiz & Seville, Spain · Remote or hybrid",
    "secciones": ["Summary", "Skills", "Projects", "Experience", "Education", "Languages"],
    "perfil": (
        "Data Analyst trained in the Upgrade Hub Data Analyst & AI bootcamp, with a company internship. I turn data "
        "into business decisions with SQL, Python and Power BI: window-function analysis, DAX dashboards, A/B testing, "
        "customer segmentation and machine learning models. I have shipped a production app with a generative AI "
        "assistant (RAG with LLMs and embeddings). My projects use real data, are covered by automated tests and are "
        "reproducible. I come from the digital dental sector (CAD/CAM), which taught me rigour, quality control and "
        "client focus. Looking for my first Data Analyst role."
    ),
    "habilidades": [
        ("SQL", "CTEs, window functions, cohorts, data quality checks · DuckDB, SQLite, dbt"),
        ("Python", "Pandas, NumPy, SciPy, statsmodels, Matplotlib, Plotly, Streamlit"),
        ("Machine Learning", "scikit-learn, regression, classification, time-based validation, evaluation metrics"),
        ("Generative AI", "LLMs (Claude, DeepSeek), RAG with source citations, embeddings with Ollama, ChromaDB, prompt engineering"),
        ("Business Intelligence", "Power BI (star schema, DAX, Power Query), Microsoft Fabric, Excel, KPIs, data storytelling"),
        ("Statistics", "A/B testing, confidence intervals, bootstrap, Bayesian inference, logistic regression, CLV"),
        ("Data and engineering practices", "ETL, REST APIs, Git and GitHub, GitHub Actions (CI), pytest"),
    ],
    "proyectos": [
        ("Steam Launch Radar: machine learning and generative AI (capstone)", "Python · scikit-learn · LLM/RAG · Power BI",
         f"{GH}/steam-launch-radar", "https://steam-launch-radar.vercel.app", [
            "Production web app that predicts a game's 30-day reviews from its first 3, 7 or 14 days. Trained on 3,019 real launches and validated on 604 the model had never seen.",
            "95 % precision when it flags a launch as \"below\" on day 7. Includes a RAG assistant (LLM and embeddings) that cites its sources and a Power BI dashboard.",
        ]),
        ("Olist: SQL analysis of a real e-commerce business", "SQL · DuckDB", f"{GH}/Olist-SQL-Analysis", "https://alvarodc093-pixel.github.io/Olist-SQL-Analysis/", [
            "11 queries on 97,905 orders: cohorts, repeat purchases, category Pareto, logistics and sellers. 13 data quality checks and 20 tests.",
            "Findings: only 3 % of customers buy again, and deliveries over 7 days late drop the average rating from 4.3 to 1.7.",
        ]),
        ("Contoso Retail: sales dashboard", "Power BI · DAX · Power Query", f"{GH}/Contoso-Retail-PowerBI", "https://alvarodc093-pixel.github.io/Contoso-Retail-PowerBI/", [
            "5-page report on 224,000 sales with a star schema and 28 DAX measures (prior year, YTD, budget, new customers).",
            "DAX measures validated against SQL across 10 years of data. 2025 KPIs: sales −7.5 % and 85.7 % of budget.",
        ]),
        ("RFM segmentation and customer lifetime value (CLV)", "Python · Pandas · SciPy", f"{GH}/Customer-Segmentation-RFM", "https://alvarodc093-pixel.github.io/Customer-Segmentation-RFM/", [
            "10 segments with marketing actions for 5,852 customers. BG/NBD and Gamma-Gamma models implemented from scratch.",
            "Validated on 6 unseen months: 2 % error on predicted purchases. The predicted top 20 % of customers captures 73 % of real spend.",
        ]),
        ("A/B test of an advertising campaign", "Python · SciPy · statsmodels", f"{GH}/Marketing-AB-Test", "https://alvarodc093-pixel.github.io/Marketing-AB-Test/", [
            "588,101 users: +43 % conversion (95 % CI +30 % to +58 %) with z-test, bootstrap and Bayesian analysis, adjusted with logistic regression.",
            "Only 30 % of purchases are driven by the ads and the effect appears from 25 impressions. Break-even CPM calculated.",
        ]),
    ],
    "experiencia": [
        ("Data Analyst Intern", "ESTADRIN SEGUR SL · Rota", "Jun 2026 – Sep 2026", [
            "SQL queries (JOINs, aggregations and subqueries) and data cleaning in Python (Pandas) to prepare business data.",
            "Power BI dashboards to track KPIs, exploratory data analysis (EDA) and reports to support decision-making.",
        ]),
        ("Supermarket Associate", "Retail", "2025 – 2026", []),
        ("Owner and Manager", "Own business", "2022 – 2025", [
            "Ran the business: administration, income and expense control, and client and supplier relations.",
        ]),
        ("CAD/CAM Designer", "Dental sector · Seville", "May 2022 – Nov 2022", [
            "Digital workflow for clinic orders in Exocad: design, preparation for milling and 3D printing, and quality control.",
        ]),
        ("Dental Laboratory Technician", "Digital Dental Box · El Puerto de Santa María", "Sep 2020 – May 2022", [
            "Manufactured dental prostheses through every stage to strict precision and quality standards.",
        ]),
        ("Hospitality and removals", "Various employers", "2015 – 2020", []),
        ("Dental Hygienist", "Clínica Dental Bahía · Cádiz", "Dec 2014 – Jul 2015", []),
    ],
    "formacion": [
        ("Data Analyst & AI Bootcamp", "Upgrade Hub", "May 2026 – Oct 2026",
         "Python, SQL, Power BI, Microsoft Fabric, Streamlit, EDA, machine learning, data storytelling, LLMs and RAG."),
        ("Higher Technician in Dental Prosthetics", "Escuela Esprohident", "2018 – 2020", ""),
        ("Higher Technician in Oral Hygiene", "Cesur", "2013 – 2014", ""),
    ],
    "idiomas": "Spanish (native), English (bilingual; US citizen)",
    "portafolio": "Portfolio with projects and demos",
}

CSS = """
@page { size: A4; margin: 8mm 12mm 6mm 12mm; }
* { box-sizing: border-box; }
body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; font-size: 9pt; line-height: 1.2; color: #111827; margin: 0; }
h1 { font-size: 20pt; margin: 0; letter-spacing: .2px; }
.titulo { font-size: 10.5pt; color: #1a56db; font-weight: 600; margin: 1px 0 3px; }
.contacto { font-size: 8.8pt; color: #374151; }
.contacto a { color: #374151; text-decoration: none; }
h2 { font-size: 10.5pt; text-transform: uppercase; letter-spacing: .6px; color: #1a56db;
     border-bottom: 1.2px solid #1a56db; padding-bottom: 1px; margin: 6px 0 3px; }
p { margin: 0 0 3px; }
.hab { margin: 0; padding: 0; list-style: none; }
.hab li { margin: 0 0 1px; }
.item { margin: 0 0 3px; page-break-inside: avoid; }
.cab { display: flex; justify-content: space-between; gap: 8px; }
.cab b { font-size: 9.7pt; }
.fecha { color: #4b5563; white-space: nowrap; font-size: 8.8pt; }
.sub { color: #4b5563; font-size: 8.8pt; }
.sub a { color: #1a56db; text-decoration: none; }
ul.b { margin: 1px 0 0; padding-left: 14px; }
ul.b li { margin: 0 0 1px; }
"""


def e(t: str) -> str:
    return html.escape(t)


def construir(d: dict) -> str:
    c = CONTACTO
    s = d["secciones"]
    partes = [f"<!doctype html><html lang='{d['lang']}'><head><meta charset='utf-8'>",
              f"<title>Álvaro Domingo Cordón - CV</title><style>{CSS}</style></head><body>",
              "<h1>Álvaro Domingo Cordón</h1>",
              f"<div class='titulo'>{e(d['titulo'])}</div>",
              f"<div class='contacto'>{e(d['ubicacion'])} · {c['telefono']} · "
              f"<a href='mailto:{c['email']}'>{c['email']}</a><br>"
              f"<a href='https://{c['linkedin']}'>{c['linkedin']}</a> · "
              f"<a href='https://{c['github']}'>{c['github']}</a><br>"
              f"<a href='https://{c['web']}/'>{e(d['portafolio'])}: {c['web']}</a></div>",
              f"<h2>{s[0]}</h2><p>{e(d['perfil'])}</p>",
              f"<h2>{s[1]}</h2><ul class='hab'>"]
    partes += [f"<li><b>{e(k)}:</b> {e(v)}</li>" for k, v in d["habilidades"]]
    partes.append(f"<li><b>{s[5]}:</b> {e(d['idiomas'])}</li>")
    partes.append(f"</ul><h2>{s[2]}</h2>")
    for nombre, tec, url, demo, vinetas in d["proyectos"]:
        enlaces = f"<a href='{url}'>{url.replace('https://', '')}</a>"
        if demo:
            enlaces += f" · Demo: <a href='{demo}'>{demo.replace('https://', '')}</a>"
        partes.append(f"<div class='item'><div class='cab'><b>{e(nombre)}</b><span class='fecha'>{e(tec)}</span></div>"
                      f"<div class='sub'>{enlaces}</div>"
                      "<ul class='b'>" + "".join(f"<li>{e(v)}</li>" for v in vinetas) + "</ul></div>")
    partes.append(f"<h2>{s[3]}</h2>")
    for puesto, empresa, fechas, vinetas in d["experiencia"]:
        lista = ("<ul class='b'>" + "".join(f"<li>{e(v)}</li>" for v in vinetas) + "</ul>") if vinetas else ""
        partes.append(f"<div class='item'><div class='cab'><span><b>{e(puesto)}</b> <span class='sub'>· {e(empresa)}</span></span>"
                      f"<span class='fecha'>{e(fechas)}</span></div>{lista}</div>")
    partes.append(f"<h2>{s[4]}</h2>")
    for titulo, centro, fechas, detalle in d["formacion"]:
        extra = f"<div class='sub'>{e(detalle)}</div>" if detalle else ""
        partes.append(f"<div class='item'><div class='cab'><span><b>{e(titulo)}</b> <span class='sub'>· {e(centro)}</span></span>"
                      f"<span class='fecha'>{e(fechas)}</span></div>{extra}</div>")
    partes.append("</body></html>")
    return "".join(partes)


def imprimir(html_texto: str, destino: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / "cv.html"
        fuente.write_text(html_texto, encoding="utf-8")
        # Perfil propio: si Edge ya está abierto, sin esto la orden se la queda esa ventana y no imprime
        subprocess.run([str(EDGE), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={Path(tmp) / 'edge'}",
                        f"--print-to-pdf={destino}", fuente.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        # Edge puede volver antes de terminar de escribir el PDF: esperar a que exista y deje de crecer
        tamano = -1
        for _ in range(120):
            time.sleep(0.5)
            if destino.exists() and destino.stat().st_size == tamano > 0:
                return
            tamano = destino.stat().st_size if destino.exists() else -1
        raise RuntimeError(f"Edge no generó {destino}")


def main() -> None:
    for datos in (ES, EN):
        destino = RAIZ / datos["archivo"]
        destino.unlink(missing_ok=True)
        texto = construir(datos)
        (RAIZ / "cv" / (Path(datos["archivo"]).stem + ".html")).write_text(texto, encoding="utf-8")
        imprimir(texto, destino)
        print(f"{destino.name}: {destino.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
