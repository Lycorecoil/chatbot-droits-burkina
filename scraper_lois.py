import requests
import os

# Liste de liens PDF directs
pdf_links = [
    "https://www.droit-afrique.com/upload/doc/burkina/Burkina-Code-travail-2008.pdf",
    
]
os.makedirs('lois_burkina', exist_ok=True)

for pdf_url in pdf_links:
    filename = os.path.join('lois_burkina', pdf_url.split('/')[-1])
    print('Téléchargement:', pdf_url)
    try:
        r = requests.get(pdf_url)
        with open(filename, 'wb') as f:
            f.write(r.content)
        print('Enregistré →', filename)
    except Exception as e:
        print('Erreur pour', pdf_url, ':', e)
