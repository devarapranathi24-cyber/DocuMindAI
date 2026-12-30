
from pypdf import PdfReader


def extract_text(uploaded_file):
    """
    Extract text from an uploaded PDF or TXT file.
    """

    filename = uploaded_file.name.lower()

    try:

        # Extract text from PDF
        if filename.endswith(".pdf"):

            reader = PdfReader(uploaded_file)

            extracted_text = ""

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        # Extract text from TXT
        elif filename.endswith(".txt"):

            content = uploaded_file.getvalue()
            extracted_text = content.decode(
                "utf-8",
                errors="replace"
            )

        else:
            raise ValueError(
                "Unsupported file format. Upload PDF or TXT."
            )

        # Check extracted content
        if not extracted_text.strip():
            raise ValueError(
                "The uploaded document contains no readable text."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:
        raise RuntimeError(
            f"Unable to read document: {error}"
        ) from error
