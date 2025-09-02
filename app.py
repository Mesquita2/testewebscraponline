import streamlit as st
from playwright.sync_api import sync_playwright
import os, subprocess

# garante instalação do chromium
if not os.path.exists(os.path.expanduser("~/.cache/ms-playwright")):
    subprocess.run(["playwright", "install", "chromium"], check=True)

st.title("Teste Playwright no Streamlit Cloud")

def rodar():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://httpbin.org/headers")
        texto = page.text_content("body")
        browser.close()
        return texto

if st.button("Rodar Playwright"):
    st.code(rodar(), language="json")
