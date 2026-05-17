import streamlit as st
from rag_core import load_pdf_and_create_chain
import tempfile, os

st.set_page_config(page_title='AI PDF Chatbot', page_icon='🤖')
st.title('🤖 AI PDF Chatbot')
st.caption('Upload any PDF and ask questions from it!')

uploaded_file = st.file_uploader('Upload your PDF', type='pdf')

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False,
                                     suffix='.pdf') as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    with st.spinner('Reading your PDF... please wait'):
        chain = load_pdf_and_create_chain(tmp_path)

    st.success('PDF loaded! Ask me anything below.')

    if 'messages' not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        st.chat_message(msg['role']).write(msg['content'])

    if question := st.chat_input('Ask a question...'):
        st.chat_message('user').write(question)
        st.session_state.messages.append(
            {'role': 'user', 'content': question}
        )
        with st.spinner('Thinking...'):
            answer = chain(question)
        st.chat_message('assistant').write(answer)
        st.session_state.messages.append(
            {'role': 'assistant', 'content': answer}
        )
    os.unlink(tmp_path)