"""Streamlit entry point for the self-contained Map relay workshop."""
import base64
import hashlib
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Map relay", layout="wide", initial_sidebar_state="collapsed")

# Only load our own static file. Never interpolate user-supplied HTML.
page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
def digest(html):
    script = html.split("<script>", 1)[1].split("</script>", 1)[0]
    return base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()


selected = st.query_params.get("map")
if selected in ("Task0", "Task1", "Task2", "Task3", "Task4"):
    old_hash = digest(page)
    page = page.replace(
        "const selected=new URLSearchParams(location.search).get('map');",
        f"const selected='{selected}';",
    )
    page = page.replace(old_hash, digest(page))

# Use a fixed height because the inner layout is sized against its viewport.
if hasattr(st, "iframe"):
    st.iframe(page, height=830)
else:
    from streamlit.components.v1 import html
    html(page, height=830, scrolling=True)

st.download_button(
    "Download the standalone HTML",
    data=page.encode("utf-8"),
    file_name="Map-relay-AI.html",
    mime="text/html",
    on_click="ignore",
)
