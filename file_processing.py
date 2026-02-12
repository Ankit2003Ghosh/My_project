
import PyPDF2
import os

def read_pdf(file_path):
    """
    Extracts text from a PDF file.
    """
    text = ""
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None
    return text

def read_txt(file_path):
    """
    Reads text from a TXT file.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"Error reading TXT: {e}")
        return None

def read_file(file_path):
    """
    Reads a file based on its extension.
    """
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    if ext == '.pdf':
        return read_pdf(file_path)
    elif ext == '.txt':
        return read_txt(file_path)
    else:
        return "Unsupported file format. Please upload a PDF or TXT file."
