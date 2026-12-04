## Run the Streamlit app on Windows

Open PowerShell in this folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501
```

Open the app at `http://127.0.0.1:8501`. Upload a JPG or PNG to compare it with
`../Code/pan_card_tampering/image/orginal.jpeg`. The displayed score measures
visual similarity to that sample; it does not verify whether a PAN card is genuine.

Use `streamlit_app.py` for Streamlit. `app.py` is the older Flask entry point
and should not be run with Streamlit.
