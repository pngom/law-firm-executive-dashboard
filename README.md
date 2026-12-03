# Law Firm Data Visualization Template

A reusable Streamlit executive-dashboard template for a synthetic AmLaw-style firm. It includes leadership KPIs, practice economics, client and matter portfolio views, productivity and collections analytics, and a live collaboration network.

## VS Code Dev Container

Your host only needs Docker Desktop and VS Code with Dev Containers. Open this folder in VS Code and run **Dev Containers: Open Folder in Container**. VS Code automatically builds the versioned base image if it is absent; `./scripts/build-images.ps1` remains available when you want to build all three images explicitly. VS Code, tests, and the production image all use Python 3.12 and the same dependency inputs.

The image split is deliberate: `Dockerfile.base` holds stable OS tools, `Dockerfile.dev` holds editor/test tooling, and `Dockerfile.runtime` is a smaller non-root production image. Bump the meaningful `0.1.0` tag in both build scripts whenever that image contract changes.

## Modular layout

`src/law_firm_dashboard/` separates data access, business metrics, collaboration networking, and Streamlit composition. Unit tests exercise modules quickly; the integration test starts the production-shaped dashboard and checks its health endpoint.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud

1. Push this folder to GitHub and create an app at [share.streamlit.io](https://share.streamlit.io).
2. Set the main file to `app.py`; Community Cloud installs `requirements.txt` automatically.
3. Optionally add `POWERBI_EMBED_URL` in the app's **Secrets** settings to display a Power BI Service *Publish to web* or secure embed URL.

The dashboard uses only generated demo data by default. For production Databricks connectivity, store connection values in Streamlit Secrets and replace `load_demo_data()` with parameterized Databricks SQL queries.

## Test and release gate

CI follows build → vulnerability scan → unit tests → full multi-container test. It uses fixed synthetic data, readiness checks for services, and `down -v` cleanup so each integration run is isolated. A scan or test failure blocks publication.

## Power BI design map

Build a report against the same Databricks star schema and publish it to Power BI Service:

| Pattern | Recommended implementation |
| --- | --- |
| Drill-down | Fiscal year → quarter → month hierarchy on collections and revenue visuals |
| Drill-through | Firm overview → Practice Group Detail page; add practice group to drill-through filters |
| Report-page tooltip | Hover a client or practice point to show realization, AR aging, and top matters |
| Cross-filtering | Enable visual interactions between practice, office, partner, and client portfolio charts |

The Streamlit dashboard provides the executive experience and embeds the published report when the secure URL is supplied.
