# Streamlit deployment

## Streamlit Community Cloud

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with the GitHub account that can access this repository.
2. Select **Create app** and choose `vurs1/alpha-factor-pipeline`.
3. Set the branch to `main` and the entry point to `app.py`.
4. Deploy the application. Streamlit installs the packages in `requirements.txt`.

The application does not require secrets. Price data is downloaded from Yahoo Finance when the user refreshes the selected universe.

## Local production check

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Before redeploying, run:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```
