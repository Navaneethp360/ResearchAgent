import streamlit as st
from agents.research_agent import ResearchAgent

st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🧠 AI Research Agent")
st.write("Ask anything. The agent will search, think, and answer.")

# Initialize agent
if "agent" not in st.session_state:
    st.session_state.agent = ResearchAgent()

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = []

# 🔴 Clear Memory Button
col1, col2 = st.columns([1, 5])

with col1:
    if st.button("🗑️ Clear Memory"):
        st.session_state.agent.memory.clear()
        st.success("Memory cleared!")

# Input
query = st.text_input("Enter your question:")

# Run agent
if st.button("Run Agent") and query:

    with st.spinner("Agent is thinking..."):
        result = st.session_state.agent.run(query)

        answer = result["answer"]
        steps = result["steps"]

        st.session_state.history.append((query, answer, steps))

# Display chat history
for q, a, steps in reversed(st.session_state.history):

    st.markdown(f"### ❓ {q}")

    with st.expander("🧠 Agent Thinking"):
        for step in steps:
            st.write(step)

    st.markdown(f"**Answer:** {a}")
