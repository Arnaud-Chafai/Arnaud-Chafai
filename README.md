<div align="center">

# Arnaud Chafai

**Data scientist que construye productos con IA, de los datos crudos a la pantalla.**

Agentes con herramientas · plataformas de datos · trading cuantitativo

📍 Madrid, España

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/arnaud-chafai-7423042b1/)
[![AlphaHelm](https://img.shields.io/badge/AlphaHelm-alpha--helm.com-D45A4A?style=flat)](https://alpha-helm.com)
[![Profile Views](https://komarev.com/ghpvc/?username=Arnaud-Chafai&color=D45A4A&style=flat)](https://github.com/Arnaud-Chafai)

</div>

---

## Lo que estoy construyendo

### ⛵ [AlphaHelm](https://alpha-helm.com) — Método, IA y datos. Trading de verdad.

Una plataforma de trading con IA de principio a fin: el mercado en directo y on-chain,
estrategias desde cero con trazabilidad completa, validación, paper trading y real.
La uso a diario y está en beta cerrada. El código es privado; esto es lo que hay debajo:

- **Un agente con herramientas**, no un chat con prompt: router de skills, tool-use sobre datos de mercado, memoria con pgvector y subagentes que generan código de estrategias dentro de un sandbox Docker.
- **Un motor de backtesting propio** en Python, multi-mercado (crypto y futuros CME), con validación fuera de muestra, Monte Carlo y walk-forward.
- **Una plataforma de datos por capas**: toda la cinta de Hyperliquid archivada en Parquet inmutable (bronce), velas y trades normalizados (plata) y fotos point-in-time (oro), con DuckDB y una única puerta de lectura.
- **Paper trading en vivo** que hace latir cada estrategia desplegada minuto a minuto.
- **Un servidor MCP** para usar AlphaHelm desde tu propio Claude o ChatGPT, con OAuth por usuario.

`Python` `FastAPI` `React 19` `TypeScript` `PostgreSQL + pgvector` `Redis` `Celery` `DuckDB` `Parquet` `Docker` `MCP`

---

## Proyectos

### 🗄️ [Agent Database Reader](https://github.com/Arnaud-Chafai/Agent-Database-Reader)
Agente que consulta SQL Server en lenguaje natural a través de MCP. Solo lecturas validadas
y un glosario de negocio configurable para que entienda el dominio de cada base de datos.
`Python` `MCP` `Claude` `SQL Server` `FastAPI` `Docker`

### 🎬 [Netflix Review Analyzer](https://github.com/Arnaud-Chafai/netflix-review-analyzer)
Recomendador de películas y series a partir de lo que opina la gente de verdad: más de 80.000
reseñas de IMDb extraídas con scraping, agrupación con KMeans y un LLM que resume el consenso,
los pros y los contras de cada título. Con interfaz web.
`Python` `Selenium` `NLP` `LLM` `Scikit-learn` `Flask`

### 🏦 [Bank Term Deposit Prediction](https://github.com/Arnaud-Chafai/bank-term-deposit-prediction)
Competición de Kaggle: ¿contratará el cliente un depósito a plazo? EDA, ingeniería de
variables y comparación de modelos de clasificación.
`Python` `Scikit-learn` `Pandas` `Jupyter`

### 🛢️ [EDA del petróleo](https://github.com/Arnaud-Chafai/EDA-CL) · ⚔️ [Campos de batalla de WoW](https://github.com/Arnaud-Chafai/wow-bgs-eda-predictive-analysis)
Dos análisis de datos de principio a fin: el crudo cruzado con el S&P 500, el EUR/USD,
el XLE, inventarios semanales y noticias de la AIE; y el rendimiento de jugadores por
clase, rol y facción, con modelos predictivos.
`Pandas` `Seaborn` `BeautifulSoup` `Scikit-learn`

<details>
<summary><b>Otros proyectos (privados)</b></summary>
<br>

- **Agente de Telegram**: cada día extrae promociones con scraping y del correo, un agente LLM decide cuáles valen la pena y solo esas llegan al móvil. `LangChain` `Selenium` `SQLite`
- **Pipeline de vídeos de música con IA**: monta vídeos largos para YouTube a partir de pistas generadas con IA, con crossfade y transiciones. `Python` `ffmpeg` `pydub`

</details>

---

## Con qué trabajo

**Lenguajes**
![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/-TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![SQL](https://img.shields.io/badge/-SQL-4479A1?style=flat&logo=postgresql&logoColor=white)

**IA y agentes**
![Claude](https://img.shields.io/badge/-Claude-191919?style=flat&logo=anthropic&logoColor=white)
![OpenAI](https://img.shields.io/badge/-OpenAI-412991?style=flat&logo=openai&logoColor=white)
![MCP](https://img.shields.io/badge/-MCP-191919?style=flat&logo=anthropic&logoColor=white)
![LangChain](https://img.shields.io/badge/-LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/-LangGraph-1C3C3C?style=flat&logo=langchain&logoColor=white)

**Backend y datos**
![FastAPI](https://img.shields.io/badge/-FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/-Redis-DC382D?style=flat&logo=redis&logoColor=white)
![Celery](https://img.shields.io/badge/-Celery-37814A?style=flat&logo=celery&logoColor=white)
![DuckDB](https://img.shields.io/badge/-DuckDB-FFF000?style=flat&logo=duckdb&logoColor=black)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat&logo=docker&logoColor=white)

**Frontend**
![React](https://img.shields.io/badge/-React-20232A?style=flat&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/-Vite-646CFF?style=flat&logo=vite&logoColor=white)
![Tailwind](https://img.shields.io/badge/-Tailwind-06B6D4?style=flat&logo=tailwindcss&logoColor=white)

**Data science**
![Pandas](https://img.shields.io/badge/-Pandas-150458?style=flat&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/-NumPy-013243?style=flat&logo=numpy&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/-Scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)
![Jupyter](https://img.shields.io/badge/-Jupyter-F37626?style=flat&logo=jupyter&logoColor=white)

---

<p align="center">
  <img src="https://streak-stats.demolab.com/?user=Arnaud-Chafai&hide_border=true&background=0D0D0D&ring=D45A4A&fire=D45A4A&currStreakLabel=D45A4A&sideLabels=C9C9C9&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=8A8A8A&locale=es" alt="Racha de contribuciones">
</p>
