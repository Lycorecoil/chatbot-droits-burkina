from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
import os

# 1. Charger le texte
folder = "lois_burkina"
txt_files = [f for f in os.listdir(folder) if f.endswith('.txt')]

all_text = ""
for txt_file in txt_files:
    with open(os.path.join(folder, txt_file), 'r', encoding='utf-8') as f:
        all_text += f.read() + "\n"

print(f"Texte chargé : {len(all_text)} caractères")

# 2. Découper en chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_text(all_text)
print(f"Nombre de chunks : {len(chunks)}")

# 3. Créer embeddings et indexer
print("Création des embeddings...")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/distiluse-base-multilingual-cased-v2")
vectorstore = Chroma.from_texts(chunks, embeddings, persist_directory="./chroma_db")
print("Base vectorielle créée !")

# 4. LLM Ollama
llm = Ollama(model="llama3", temperature=0.1)

# 5. Chatbot simple
print("\n🤖 Assistant IA - Droits du Travail au Burkina Faso")
print("Tape 'exit' pour quitter\n")

while True:
    question = input("Toi : ")
    if question.lower() == 'exit':
        break
    
    # Recherche les documents pertinents
    docs = vectorstore.similarity_search(question, k=3)
    context = "\n".join([doc.page_content for doc in docs])
    
    # Crée le prompt
    prompt = f"""Tu es un assistant expert sur les droits du travail au Burkina Faso.
Réponds à la question en te basant UNIQUEMENT sur le texte fourni.

Contexte:
{context}

Question: {question}

Réponse:"""
    
    print("⏳ En train de réfléchir...")
    response = llm.invoke(prompt)
    print(f"\n🤖 Assistant : {response}\n")
