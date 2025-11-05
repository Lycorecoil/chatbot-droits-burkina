import pdfplumber
import os

folder = "lois_burkina"
pdf_files = [f for f in os.listdir(folder) if f.lower().endswith('.pdf')]

for filename in pdf_files:
    path = os.path.join(folder, filename)
    print(f"Extraction du texte depuis : {filename}")
    with pdfplumber.open(path) as pdf:
        text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    # Sauvegarde le texte dans un fichier .txt pour chaque PDF
    txt_path = os.path.join(folder, filename.replace('.pdf', '.txt'))
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Texte extrait dans : {txt_path}")
