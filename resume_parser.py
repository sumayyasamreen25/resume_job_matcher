
import io
import PyPDF2
from docx import Document


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    try:

        # PDF extraction
        if file_name.endswith(".pdf"):

            pdf_reader = PyPDF2.PdfReader(
                io.BytesIO(uploaded_file.getvalue())
            )

            text = ""

            for page in pdf_reader.pages:
                text += page.extract_text() or ""

            return text

        # DOCX extraction
        elif file_name.endswith(".docx"):

            document = Document(
                io.BytesIO(uploaded_file.getvalue())
            )

            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

            return text

        # TXT extraction
        elif file_name.endswith(".txt"):

            return uploaded_file.getvalue().decode(
                "utf-8", errors="ignore"
            )

        else:
            return "Unsupported file format."

    except Exception as e:

        return f"Error reading resume: {e}"
