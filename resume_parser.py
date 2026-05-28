import fitz  # this reads PDF files

def extract_text_from_pdf(uploaded_file):
    # Save the uploaded file temporarily
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Open and read every page
    doc = fitz.open("temp_resume.pdf")
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()
    
    return full_text.strip()