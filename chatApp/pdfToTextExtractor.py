import os
import PyPDF2

def extract_text_from_pdfs(source_folder):
    output_folder = 'uploadedFiles/pdf_text'
    valid_text_folder = 'uploadedFiles/pdf_text_valid'

    # Create the output folders if they don't exist
    for folder in [output_folder, valid_text_folder]:
        if not os.path.exists(folder):
            os.makedirs(folder)
        else:
            # Delete existing files in the output folders
            for file in os.listdir(folder):
                os.remove(os.path.join(folder, file))

    # Loop through PDF files in the source folder
    for filename in os.listdir(source_folder):
        if filename.endswith('.pdf'):
            pdf_path = os.path.join(source_folder, filename)

            # Check if the PDF file is not empty
            if os.path.getsize(pdf_path) > 0:
                try:
                    # Extract text from PDF
                    with open(pdf_path, 'rb') as pdf_file:
                        pdf_reader = PyPDF2.PdfReader(pdf_file)
                        pdf_text = ' '.join(page.extract_text() for page in pdf_reader.pages)

                        # Create a text file with the same name as the PDF
                        text_filename = os.path.splitext(filename)[0] + '.txt'
                        text_path = os.path.join(output_folder, text_filename)

                        # Write the extracted text to the text file if it's not empty
                        if pdf_text:
                            with open(text_path, 'w', encoding='utf-8') as text_file:
                                text_file.write(pdf_text)
                            # Move the PDF to the valid text folder
                            valid_pdf_path = os.path.join(valid_text_folder, filename)
                            os.rename(pdf_path, valid_pdf_path)
                except Exception as e:
                    print(f"Error processing PDF file {pdf_path}: {e}")
            else:
                print(f"Empty PDF file: {pdf_path}. Skipping...")

    # Return True after all file data is extracted
    return True
