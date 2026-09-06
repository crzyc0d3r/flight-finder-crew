"""Streamlit chat UI for the flight-finding crew."""

import streamlit as st

from src.crew import find_flights

st.set_page_config(page_title="Flight Finder", page_icon=":airplane:")
st.title("Multi-agent flight finder")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("e.g. SFO to JFK on 2026-09-21"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching flights..."):
            answer = find_flights(prompt)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
