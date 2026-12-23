# Dashboard Dynamic: Next.js and Flask workspace for uploading data, building drag-and-drop dashboards and asking an AI about your data

Dashboard Dynamic is a full-stack web app for small-team data analysis. You upload a file (CSV, Excel, JSON, SQLite, PDF, Word and more), clean and edit it in a table, run statistics and pivot tables, then drag charts, tables, stat cards and text boxes onto a React Flow canvas to build a dashboard you can save and export as images or PDF. You can also ask questions about a dataset in plain English (answered by the InsightAI agent library with Groq or OpenAI models) or about a PDF (answered with retrieval over a local vector index). Next.js 15 and TypeScript run the frontend with Clerk sign-in; a Flask backend with pandas, Plotly and SQLite does the data work. It is a working prototype, not a hosted product.

**Topics:** data visualization · dashboard builder · business intelligence · Next.js · React · TypeScript · React Flow · Recharts · ECharts · Plotly · Tailwind CSS · shadcn/ui · Clerk authentication · Python · Flask · pandas · SQLite · LangChain · RAG · Groq · OpenAI · LLM · ReportLab

## Demo

[![Demo: from spreadsheet to dashboard](docs/demo/demo.gif)](docs/demo/demo.mp4)

[Watch the full demo with sound (25 s, MP4)](docs/demo/demo.mp4). All data shown is synthetic. Music: Sascha Ende, [ende.app](https://ende.app/en) (CC BY 4.0).

| Dashboard canvas | Themes |
|---|---|
| ![Dashboard with stat cards, bar, line and pie charts](docs/demo/dashboard.jpg) | ![Dashboard canvas with the theme picker open](docs/demo/themes.jpg) |
| **Column analysis** | **Data table** |
| ![Box plot, histogram and Q-Q plot for a column](docs/demo/analysis.jpg) | ![Editable data table with column filters](docs/demo/data-table.jpg) |

## What it does

| Area | Features |
|---|---|
| Data upload | 13 file types: csv, tsv, xlsx, xls, json, xml, txt, pdf, doc, docx, db, sqlite, sqlite3. Multi-sheet Excel and multi-table SQLite files are split into separate tables |
| Data editing | Edit rows, add, rename, split and delete columns, filter, rename files, calculated columns |
| Statistics | Per-column and whole-dataset statistics computed in background tasks you can poll or cancel; pivot tables and a calculator |
| Dashboards | React Flow canvas with chart, table, stat card and text nodes; resize, drag, theme, layout templates; save and reload |
| Export | Dashboard to images, pre-rendered PDF (ReportLab) or MDX report |
| Ask your data | Natural-language questions about a table through the InsightAI agent library; history of past answers; generated reports and charts |
| Ask your documents | PDF text split into chunks, embedded with OpenAI, saved to a local index, then queried |
| AI dashboard | Describe a dashboard and a Groq model (DeepSeek R1 Distill Llama 70B) proposes charts and a layout |

## Architecture

```mermaid
flowchart LR
  user([User]) --> next
  subgraph next["Next.js 15 + TypeScript (port 3000)"]
    auth["Clerk sign-in<br/>middleware"]
    upload["/upload<br/>table editor, stats, pivots"]
    board["/board<br/>React Flow canvas"]
    chat["/Chat<br/>InsightAI and PDF questions"]
    aiapi["/api/ai/dashboard<br/>Groq"]
  end
  subgraph flask["Flask backend (port 5000), about 60 routes"]
    files["Upload, parse, edit"]
    stats["Background statistics tasks"]
    qa["InsightAI agent<br/>(Groq / OpenAI)"]
    doc["PDF QA<br/>LangChain"]
    exp["Graphs (Plotly), export<br/>images, PDF, MDX"]
  end
  db[("SQLite<br/>user_files.db")]
  vec[("Embedding<br/>index files")]
  upload --> files --> db
  upload --> stats --> db
  board --> exp
  board -->|save dashboard| db
  chat --> qa --> db
  chat --> doc --> vec
  aiapi --> groq[("Groq API")]
```

Every uploaded table lives in one SQLite file keyed by user ID and file ID, which keeps the prototype simple to run but means one database file for all users.

## Tech stack

| Layer | Tools |
|---|---|
| Frontend | Next.js 15 (App Router), React 18, TypeScript, Tailwind CSS, shadcn/ui |
| Canvas and charts | React Flow (@xyflow/react), Recharts, ECharts, Plotly.js |
| Auth | Clerk |
| Backend | Python, Flask, Flask-CORS, Flask-Caching |
| Data | pandas, NumPy, SciPy, SQLite |
| AI | InsightAI, LangChain, OpenAI embeddings, Groq SDK |
| Documents and reports | Unstructured, pypdf, ReportLab |

## Run it locally

```bash
git clone https://github.com/Muhammad-Hamza-Khan-03/dashboard_dynamic.git
cd dashboard_dynamic

# frontend
npm install
# create .env.local with the keys listed below
npm run dev                                       # http://localhost:3000

# backend, in a second terminal
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python backend.py                                 # http://localhost:5000
```

Keys you need: Clerk (`NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`, `CLERK_SECRET_KEY`), `GROQ_API_KEY`, and `OPENAI_API_KEY` for document embeddings. Image and PDF export also need wkhtmltopdf (wkhtmltoimage) installed on the machine.

Asking questions about PDFs also needs `pip install "unstructured[pdf]"` plus the Poppler and Tesseract system packages. It is not in `requirements.txt` because it pulls in PyTorch.

## Known limits

- `backend.py` is one file of about 7,000 lines; splitting it into Flask blueprints (files, stats, dashboards, AI, export) is the obvious next step.
- One shared SQLite file for all users; fine locally, not for concurrent production use.
- Only two small automated tests so far: `python -m unittest discover tests`.

## Side experiment: fine-tuning Llama 3 8B

`fine_tune_model/` holds a notebook that fine-tunes a 4-bit quantised Llama 3 8B with LoRA on the Alpaca-cleaned dataset, intended as a code model for the analysis agent, plus a HumanEval output file from that run (pass@1 59.8 recorded in the filename). It is not used by the app.

## Project layout

```
src/app/(dashboard)/upload/         upload, table editor, stats, pivots, calculator
src/app/(dashboard)/board/          React Flow canvas, nodes, themes, layouts, export
src/app/api/ai/dashboard/           AI dashboard generation (Groq)
src/features/sqlite/                file list, content and delete hooks
backend.py                          Flask app and routes
flask_utils/                        upload parsing, statistics, background tasks, PDF processing
pdf_layout.py                       report layout
fine_tune_model/                    Llama 3 LoRA fine-tuning experiment
```

## What this project shows

- Building a data product end to end: file parsing, editing, statistics, visualisation and export.
- A node-based dashboard editor with React Flow and several charting libraries.
- Adding LLM features (agentic data Q&A, document RAG, generated layouts) to a conventional app.
- Long-running work moved to background tasks with status polling.

## Author

Muhammad Hamza Khan, Full-Stack AI Engineer, Lahore, Pakistan · [Portfolio](https://muhammadhamzakhan.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/muhammadhamzakhan/) · [GitHub](https://github.com/Muhammad-Hamza-Khan-03)
