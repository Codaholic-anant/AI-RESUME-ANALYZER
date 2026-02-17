import tempfile
from pdfminer.high_level import extract_text

def extract_text_from_pdf(file_input):

    # CASE 1 → If UploadFile comes from FastAPI
    if hasattr(file_input, "file"):
        file_bytes = file_input.file.read()
    else:
        # CASE 2 → If bytes already provided
        file_bytes = file_input

    # save temporary PDF
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name

    # extract text
    text = extract_text(tmp_path)
    return text
