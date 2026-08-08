Deploying the Streamlit demo

Option A: Streamlit Cloud (quick)
1. Push this repo to GitHub (create a new public repo).
2. Go to https://share.streamlit.io and click 'New app' → connect your GitHub repo → select the branch and `app.py` as the entrypoint.
3. Optional: set Python requirements via requirements.txt. Streamlit Cloud will install them.

Option B: Run locally and share
1. python -m venv .venv && .\.venv\Scripts\pip install -r requirements.txt
2. streamlit run app.py
3. Record your screen (or use OBS) and upload a demo video to the repo (e.g., /docs/demo.mp4) or include a short GIF in the README.

Notes
- For quick demo results, run downloader once to cache data to data/prices.csv so the app starts quickly on each run.
- If deploying on Streamlit Cloud, ensure the requirements.txt is up-to-date and the repo is public or grant Streamlit access to private repo.
