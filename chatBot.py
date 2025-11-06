from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import TextLoader
import PyPDF2
import google.generativeai as genai

API_KEY = userdata.get('geminiKey')

genai.configure(api_key=API_KEY)
gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=API_KEY,
    temperature=0.3
)

def load_knowledge_base(file_path):
    try:
        leitor_pdf = PyPDF2.PdfReader(file_path)
        texto_total = ''
        for pagina in leitor_pdf.pages:
            texto_pagina = pagina.extract_text()
            texto_total += texto_pagina + '\n'
        return texto_total
    except FileNotFoundError:
        return """Base de exemplo sobre ciência de dados... (conteúdo padrão aqui)."""

# === CARREGA BASE DE CONHECIMENTO ===
knowledge_base_content = load_knowledge_base('cienciaDeDados.pdf')

# === HISTÓRICO DE CONVERSA ===
historico_conversa = ""

# === PROMPTS ===
prompt_base_conhecimento = PromptTemplate(
    input_variables=["context", "question"],
    template="""Use o seguinte contexto técnico para responder à pergunta sobre ciência de dados.
Responda apenas com base nas informações fornecidas na base de conhecimento.
Seja específico e técnico, mas mantenha a linguagem acessível.
Base de Conhecimento: {context}
Pergunta do Cliente: {question}
Resposta Técnica baseada na base de conhecimento:"""
)

prompt_historico_conversas = PromptTemplate(
    input_variables=["historico", "question"],
    template="""Analise o histórico da conversa para entender o contexto do problema.
Evite repetir informações já fornecidas e complemente a resposta.
Histórico da Conversa: {historico}
Pergunta Atual: {question}
Análise contextual:"""
)

prompt_final = PromptTemplate(
    input_variables=["resposta_base_conhecimento", "resposta_historico_conversas"],
    template="""Combine as informações técnicas e o contexto histórico para criar uma resposta completa e útil.
Mantenha o tom profissional e claro.

Informações Técnicas: {resposta_base_conhecimento}
Contexto da Conversa: {resposta_historico_conversas}

Resposta Final:"""
)

# === CONFIGURA CADEIAS ===
chain_base_conhecimento = prompt_base_conhecimento | gemini
chain_historico_conversas = prompt_historico_conversas | gemini
chain_final = prompt_final | gemini

print("== CHATBOT DE CIÊNCIA DE DADOS INICIADO ==")
print("Digite 'sair' para encerrar.\n")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() in ["sair", "exit", "quit"]:
        print("Assistente: Até logo! 👋")
        break

    # Monta entrada
    inputs = {
        "context": knowledge_base_content,
        "question": pergunta,
        "historico": historico_conversa
    }

    # Passo 1 - Consulta base de conhecimento
    resultado_base_conhecimento = chain_base_conhecimento.invoke({
        "context": inputs["context"],
        "question": inputs["question"]
    })

    # Passo 2 - Analisa histórico
    resultado_historico_conversas = chain_historico_conversas.invoke({
        "historico": inputs["historico"],
        "question": inputs["question"]
    })

    # Passo 3 - Combina respostas
    resultado_final = chain_final.invoke({
        "resposta_base_conhecimento": resultado_base_conhecimento.content,
        "resposta_historico_conversas": resultado_historico_conversas.content
    })

    # Exibe resposta final
    print("\nAssistente:", resultado_final.content.strip(), "\n")

    # Atualiza histórico
    historico_conversa += f"\nUsuário: {pergunta}\nAssistente: {resultado_final.content.strip()}\n"
