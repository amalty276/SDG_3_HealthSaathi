"""HealthSaathi: multilingual AI health-awareness assistant (SDG 3).
Run with:  streamlit run app.py"""
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

from assistant import generate_answer
from i18n import LANG_NAMES, LANGS, UI
from rag import KnowledgeBase
from safety import check_red_flags

load_dotenv()

st.set_page_config(page_title="HealthSaathi", page_icon="🩺", layout="centered")


@st.cache_resource(show_spinner=False)
def load_backend():
    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not key:
        return None, None
    client = genai.Client(api_key=key)
    return client, KnowledgeBase(client)


def render_assistant(msg, t, show_alert=True):
    if show_alert and msg.get("alert"):
        st.error(msg["alert"])
    if msg.get("content"):
        st.markdown(msg["content"])
    if msg.get("sources"):
        with st.expander(t["sources"]):
            for title, section, reference, score in msg["sources"]:
                st.markdown(f"**{title}** - {section}  \n{reference}  \n*{t['relevance']}: {score:.2f}*")
    st.caption(t["disclaimer_short"])


# ---------------- sidebar ----------------
lang = st.sidebar.radio(UI["en"]["language"], list(LANGS), format_func=lambda k: LANGS[k])
t = UI[lang]
st.sidebar.info(t["disclaimer"])
st.sidebar.markdown(f"**{t['try_asking']}**")
for q in t["samples"]:
    if st.sidebar.button(q, use_container_width=True):
        st.session_state["pending"] = q
if st.sidebar.button(t["clear"], use_container_width=True):
    st.session_state["messages"] = []
st.sidebar.caption(t["privacy"])

# ---------------- main ----------------
st.title(f"🩺 {t['title']}")
st.caption(t["tagline"])

try:
    client, kb = load_backend()
except Exception:
    client, kb = None, None
    st.error(t["error"])
    st.stop()

if client is None:
    st.error(t["no_key"])
    st.stop()

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for m in st.session_state["messages"]:
    with st.chat_message(m["role"]):
        if m["role"] == "user":
            st.markdown(m["content"])
        else:
            render_assistant(m, t)

question = st.chat_input(t["placeholder"]) or st.session_state.pop("pending", None)

if question:
    st.session_state["messages"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        msg = {"role": "assistant", "content": "", "alert": None, "sources": []}

        # 1) Safety check first, independent of the AI model
        flag = check_red_flags(question)
        if flag:
            msg["alert"] = t["crisis"] if flag.category == "crisis" else t["emergency"]
            st.error(msg["alert"])

        # 2) For self-harm language we show support information only, no generated advice
        if not (flag and flag.category == "crisis"):
            try:
                with st.spinner(t["thinking"]):
                    hits = kb.search(question)
                    if hits:
                        msg["content"] = generate_answer(client, question, LANG_NAMES[lang], hits)
                        msg["sources"] = [(c.title, c.section, c.reference, s) for c, s in hits]
                    elif not flag:
                        msg["content"] = t["no_info"]
            except Exception:
                msg["content"] = t["error"]

        render_assistant(msg, t, show_alert=False)
    st.session_state["messages"].append(msg)
