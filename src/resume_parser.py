import PyPDF2
import docx


def extract_text_from_pdf(file):
    """
    Extract text from uploaded PDF file.
    """

    text = ""

    pdf_reader = PyPDF2.PdfReader(file)

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text.strip()


def extract_text_from_docx(file):
    """
    Extract text from uploaded DOCX file.
    """

    document = docx.Document(file)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text.strip()


def extract_resume_text(uploaded_file):
    """
    Detect file type and extract text.
    """

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    elif file_name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)

    else:
        raise ValueError("Only PDF and DOCX files are supported")