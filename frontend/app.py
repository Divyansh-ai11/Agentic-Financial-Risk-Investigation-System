import streamlit as st
import requests

st.set_page_config(
    page_title="Financial Risk Investigation",
    page_icon="🔍",
    layout="wide"
)

st.title("Agentic Financial Risk Investigation System")
st.write("Investigate transactions using RAG and Neo4j GraphRAG.")

transaction_id = st.text_input(
    "Enter Transaction ID",
    placeholder="TXN0022"
)

if st.button("Investigate"):
    if not transaction_id.strip():
        st.warning("Enter a transaction ID.")
    else:
        with st.spinner("Investigating..."):
            try:
                response = requests.get(
                    f"http://127.0.0.1:8000/investigate/{transaction_id}",
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    st.subheader("Graph Context")
                    st.json(result["graph_context"])

                    st.subheader("Retrieved Evidence")
                    st.json(result["similar_evidence"])

                else:
                    st.error(response.text)

            except requests.RequestException as error:
                st.error(f"API connection failed: {error}")