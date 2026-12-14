import sys
import streamlit as st
st.write("Secret found:", "GROQ_API_KEY" in st.secrets)
st.write("Secret keys:", list(st.secrets.keys()))
import streamlit.components.v1 as components
from groq import RateLimitError

sys.path.insert(0, "agent")
import agent as dsa_agent

import os
import knowledge

os.makedirs("frontend", exist_ok=True)

@st.cache_resource
def init_index():
    knowledge.build_index()

init_index()

st.set_page_config(page_title="All of DSA", page_icon="📚")
st.title("📚 All of DSA")
st.caption("Ask for explanations, code, or animations.")

if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.markdown(item["text"])
        if item.get("anim_html"):
            components.html(item["anim_html"], height=520)

question = st.chat_input("e.g. Explain bubble sort and show it on 5 3 8 1")

if question:
    st.session_state.history.append({"role": "user", "text": question})
    with st.chat_message("user"):
        st.markdown(question)

    dsa_agent.LAST_ANIMATION["path"] = None
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = dsa_agent.run_agent(question)
            except RateLimitError:
                answer = "Rate limit reached. Wait a minute and try again."
            except RuntimeError as e:
                answer = str(e)

        st.markdown(answer)

        anim_html = None
        path = dsa_agent.LAST_ANIMATION["path"]
        if path:
            with open(path, encoding="utf-8") as f:
                anim_html = f.read()
            components.html(anim_html, height=420)

    st.session_state.history.append(
        {"role": "assistant", "text": answer, "anim_html": anim_html}
    )