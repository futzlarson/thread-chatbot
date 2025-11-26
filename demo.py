import streamlit as st
from anthropic import Anthropic
from thread_context import THREAD_CONTEXT

# Initialize Anthropic client
client = Anthropic(api_key=st.secrets.get("ANTHROPIC_API_KEY", ""))

# Streamlit UI
st.title("🤖 Thread AI Assistant")
st.caption("Demo: Context-aware chatbot about Thread's AI Service Desk")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about Thread..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.write(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.messages.create(
                    model="claude-3-5-haiku-20241022",  # Cheapest model for demo
                    max_tokens=500,
                    system=f"""{THREAD_CONTEXT}

Answer questions helpfully and accurately based on the context above. If you're not sure or the information isn't in the context, say so politely.""",
                    messages=st.session_state.messages
                )
                
                assistant_message = response.content[0].text
                st.write(assistant_message)
                
                # Add assistant response to history
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": assistant_message
                })
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure to add your ANTHROPIC_API_KEY to Streamlit secrets")

# Sidebar with demo info
with st.sidebar:
    st.header("📋 Demo Info")
    st.write("This chatbot uses Claude API with context about Thread's AI Service Desk platform for MSPs.")
    
    st.subheader("Try asking:")
    st.code("What does Thread do?")
    st.code("How long does setup take?")
    st.code("What's Magic Agent?")
    st.code("How much time does it save?")
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    st.caption("Built with Streamlit + Claude API")
    st.caption("Context from getthread.com")