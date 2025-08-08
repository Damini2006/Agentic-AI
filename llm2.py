# pip install streamlit PyMuPDF requests googlesearch-python reportlab
import streamlit as st
import requests
import fitz  # PyMuPDF
import tempfile
from googlesearch import search
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
import base64
import streamlit.components.v1 as components
import ollama

# ---- Session & Config ----
st.set_page_config(page_title="📚 AI Summarizer & Research Assistant", layout="centered")
st.title("📚 AI PDF Summarizer & 🔍 Research Assistant")
st.write("✨ Upload your PDF or auto-fetch & summarize research papers from the web!")

convo = []

# ---- Ollama Summarization ----
def stream_summary(text):
    prompt = f"Summarize the following content in simple terms:\n\n{text}"
    convo.append({'role': 'user', 'content': prompt})
    response = ''
    stream = ollama.chat(model='llama3', messages=convo, stream=True)
    for chunk in stream:
        response += chunk['message']['content']
    convo.append({'role': 'assistant', 'content': response})
    return response

# ---- Text Extraction from PDF ----
def extract_text_from_pdf(uploaded_file):
    text = ""
    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text

# ---- Search & Download PDF from Google ----
def search_pdfs(topic):
    query = f"{topic} filetype:pdf"
    return [url for url in search(query, num_results=10) if url.endswith(".pdf")]

def get_valid_pdf(pdf_links, start_index=0):
    for i in range(start_index, len(pdf_links)):
        try:
            response = requests.get(pdf_links[i], timeout=20)
            if response.status_code == 200 and "application/pdf" in response.headers.get("Content-Type", ""):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                    tmp_file.write(response.content)
                    return tmp_file.name, pdf_links[i], i
        except Exception:
            continue
    return None, None, None

# ---- Create Summary PDF ----
def create_pdf(text, filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    x = 50
    y = height - 50
    for line in text.split('\n'):
        if y < 50:
            c.showPage()
            y = height - 50
        c.drawString(x, y, line[:110])
        y -= 15
    c.save()

# ---- Auto-Download PDF Helper ----
def auto_download_html(file_path, filename="summary.pdf"):
    with open(file_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    return f"""
        <html>
        <body>
        <a id="downloadLink" href="data:application/pdf;base64,{base64_pdf}" download="{filename}" style="display:none;"></a>
        <script>
            document.getElementById('downloadLink').click();
        </script>
        </body>
        </html>
    """, base64_pdf

# ---- INPUT SECTION ----
input_mode = st.radio("Choose Input Method:", ["📁 Upload PDF", "🌐 Search Research PDFs Online"])

if input_mode == "📁 Upload PDF":
    uploaded_pdf = st.file_uploader("Upload your PDF file", type=["pdf"])
    if uploaded_pdf:
        with st.spinner("Reading and extracting..."):
            extracted_text = extract_text_from_pdf(uploaded_pdf)
        st.text_area("📝 Extracted Text (editable)", value=extracted_text, height=300)

        if st.button("Summarize"):
            with st.spinner("Summarizing using AI..."):
                summary = stream_summary(extracted_text)
                st.subheader("🧠 Summary")
                st.write(summary)

elif input_mode == "🌐 Search Research PDFs Online":
    topic = st.text_input("Enter a topic to search for PDFs")
    next_pdf = st.button("Try Next PDF")

    if topic:
        if 'pdf_index' not in st.session_state or next_pdf:
            st.session_state.pdf_index = 0

        st.info("Searching and summarizing research papers...")
        pdf_links = search_pdfs(topic)

        if pdf_links:
            tmp_pdf_path, best_pdf_link, new_index = get_valid_pdf(pdf_links, start_index=st.session_state.pdf_index)

            if tmp_pdf_path:
                st.session_state.pdf_index = new_index + 1

                st.markdown(f"*PDF Selected:* [Click to View]({best_pdf_link})", unsafe_allow_html=True)
                try:
                    with fitz.open(tmp_pdf_path) as doc:
                        extracted_text = ""
                        for page in doc:
                            extracted_text += page.get_text()
                            if len(extracted_text) > 3000:
                                break

                    summary = stream_summary(extracted_text[:3000])
                    st.success("✅ Summary generated!")

                    st.subheader("🧠 Summary Preview:")
                    st.write(summary)

                    summary_pdf_path = os.path.join(tempfile.gettempdir(), "summary_output.pdf")
                    create_pdf(summary, summary_pdf_path)

                    html_str, base64_pdf = auto_download_html(summary_pdf_path)
                    components.html(html_str, height=0, width=0)

                    st.subheader("📄 Summary PDF Viewer:")
                    iframe = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="700" height="500" type="application/pdf"></iframe>'
                    st.markdown(iframe, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"⚠ Error summarizing PDF: {e}")
            else:
                st.warning("No valid PDFs found.")
        else:
            st.warning("No PDFs found. Try a more specific topic.")
