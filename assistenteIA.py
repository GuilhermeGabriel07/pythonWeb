"""'  INSTALAÇÕES:
!pip install google-colab langchain-google-genai langchain-community PyPDF2 google-generativeai pyyaml
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import TextLoader
import PyPDF2
import google.generativeai as genai
import yaml
import streamlit as st

def load_api_key_from_yaml(path: str = 'key.yaml') -> str:
    """Carrega a API key do arquivo YAML."""


    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)

        # arquivo contendo apenas a string da chave
        if isinstance(data, str):
            return data.strip()

        # arquivo YAML como dicionário
        if isinstance(data, dict):
            for candidate in ('KEY', 'key', 'api_key', 'google_api_key', 'GOOGLE_API_KEY'):
                if candidate in data and isinstance(data[candidate], str):
                    return data[candidate].strip()
            # se nenhum dos nomes padrão existir, tenta retornar o primeiro valor string encontrado
            for v in data.values():
                if isinstance(v, str) and v.strip():
                    return v.strip()

        raise ValueError(f"Formato inesperado no YAML: {type(data)}. Verifique 'key.yaml'.")

    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo '{path}' não encontrado.")
    except yaml.YAMLError as e:
        raise ValueError(f"Erro ao parsear YAML: {e}")


# Carregar API key e configurar cliente
try:
    api_key = load_api_key_from_yaml('key.yaml')
except Exception as e:
    st.text(f"Erro ao carregar a API key: {e}")
    api_key = None

if not api_key:
    raise SystemExit("API key não carregada. Verifique o arquivo 'key.yaml' e seu formato.")

# Configurar a chave da API do Google Generative AI
genai.configure(api_key=api_key)
gemini = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0.3
)



# função para pegar o texto do pdf(base de dados)
def load_knowledge_base(file_path):
    """Carrega a base de conhecimento de um arquivo de texto"""
    try:
        leitor_pdf = PyPDF2.PdfReader(file_path)
        st.text(leitor_pdf)
        texto_total = ''
        # Iterando sobre cada página do PDF
        for pagina in leitor_pdf.pages:
         texto_pagina = pagina.extract_text()
         texto_total += texto_pagina + '\n'
        return texto_total

    except FileNotFoundError:
        # Retorna conteúdo de exemplo se arquivo não existir
        return """1. Introdução à Ciência de Dados

A Ciência de Dados (Data Science) é um campo interdisciplinar que combina estatística, matemática, programação e conhecimento de domínio para extrair insights e valor a partir de dados.
Seu objetivo é transformar dados brutos em informações úteis para tomada de decisão, automação de processos e previsões.

O processo de Ciência de Dados envolve várias etapas:

Coleta de dados

Limpeza e tratamento (data wrangling)

Exploração e visualização (EDA - Exploratory Data Analysis)

Modelagem estatística ou de aprendizado de máquina

Avaliação de modelos

Implantação e monitoramento em produção

2. Tipos de Dados

Dados estruturados: organizados em tabelas (SQL, planilhas).

Dados não estruturados: textos, imagens, áudios, vídeos.

Dados semi-estruturados: JSON, XML, logs de sistemas.

3. Estatística e Probabilidade

A estatística é a base da ciência de dados.
Conceitos fundamentais incluem:

Média, mediana, moda e desvio padrão

Distribuições de probabilidade (normal, binomial, Poisson, etc.)

Testes de hipótese e intervalos de confiança

Correlação e causalidade

Esses conceitos ajudam a entender o comportamento dos dados e a criar modelos mais robustos.

4. Programação e Ferramentas

As linguagens mais usadas são Python e R, com bibliotecas e frameworks como:

NumPy e Pandas (manipulação de dados)

Matplotlib e Seaborn (visualização)

Scikit-learn (machine learning clássico)

TensorFlow e PyTorch (deep learning)

SQL (bancos de dados)

Apache Spark (big data)

5. Aprendizado de Máquina (Machine Learning)

O machine learning (ML) é o coração da Ciência de Dados moderna.
Ele permite que sistemas aprendam com os dados e façam previsões ou classificações.

Tipos de aprendizado:

Supervisionado: aprende a partir de dados rotulados (ex: regressão linear, árvores de decisão, SVM, redes neurais).

Não supervisionado: encontra padrões ocultos (ex: K-means, PCA, clustering hierárquico).

Por reforço: aprende por tentativa e erro (usado em jogos, robótica e controle).

Pipeline de ML:

Pré-processamento

Divisão treino/teste

Treinamento do modelo

Avaliação (métricas: acurácia, precisão, recall, F1-score, AUC)

Deploy e monitoramento

6. Deep Learning e Redes Neurais

O Deep Learning é um subconjunto do ML que usa redes neurais artificiais para lidar com grandes volumes de dados e padrões complexos.

Aplicações comuns:

Reconhecimento de imagens (CNNs)

Processamento de linguagem natural (RNNs, Transformers)

Análise de séries temporais

Geração de texto, som e imagem

7. Engenharia de Dados

A Engenharia de Dados prepara a infraestrutura e os pipelines para coleta, armazenamento e processamento eficiente de dados.
Principais conceitos:

ETL (Extract, Transform, Load)

Data Warehouses e Data Lakes

Ferramentas: Apache Airflow, Kafka, Spark, BigQuery, AWS, Azure, Databricks

8. Visualização e Comunicação de Dados

Visualizar e comunicar resultados é essencial.
Boas práticas:

Use gráficos adequados (barras, dispersão, linhas, mapas de calor)

Simplifique visualmente

Conte uma história com os dados (Data Storytelling)

Ferramentas: Power BI, Tableau, Plotly, Dash

9. Aplicações Reais de Ciência de Dados

A Ciência de Dados é aplicada em quase todos os setores:

Finanças: detecção de fraudes, análise de risco, precificação de ativos

Saúde: diagnóstico automatizado, descoberta de medicamentos, análise genética

Marketing: segmentação de clientes, recomendação de produtos

Indústria: manutenção preditiva, controle de qualidade

Agronegócio: previsão de safra, monitoramento climático

Cidades inteligentes: transporte, segurança pública, gestão de energia

10. Ética e Governança de Dados

Com o aumento do uso de dados, surgem desafios éticos e legais:

Privacidade e segurança de dados (LGPD, GDPR)

Vieses em modelos de IA

Transparência e explicabilidade dos algoritmos

Uso responsável da inteligência artificial

11. Futuro da Ciência de Dados

Tendências emergentes:

IA generativa aplicada a dados

AutoML e ferramentas sem código

Integração entre Data Science e Engenharia de MLOps

Edge Computing e IA em tempo real

Democratização do acesso aos dados

Conclusão

A Ciência de Dados é uma área dinâmica e interdisciplinar que combina ciência, engenharia e criatividade.
Treinar uma IA para entender e aplicar esses conceitos requer não apenas dados e modelos, mas também contexto, ética e propósito."""


# carregar base de conhecimento

knowledge_base_content = load_knowledge_base('cienciaDeDados.pdf')

# historico de conversas simulado

historico_conversa = '''Usuário: E na parte operacional, como a ciência de dados ajuda?
Assistente: Na produção e logística, ela pode prever quando uma máquina vai precisar de manutenção (antes que quebre), otimizar rotas de entrega e reduzir custos de transporte.
Isso é conhecido como manutenção preditiva e otimização logística — duas áreas com grande impacto financeiro.'''

# nova pergunta do cliente

pergunta = st.text_input("Digite sua pergunta sobre Ciência de Dados:")

inputs={
    "context" : knowledge_base_content,
    "question": pergunta,
    "historico": historico_conversa
}



#template para consulta na base de conhecimento

prompt_base_conhecimento = PromptTemplate(
    input_variables=["context","question"],
    template = """Use o seguinte contexto tecnico para responder a pergunta sobre ciencia de dados.
    Responda apenas com base nas informações fornecidas na base de conhecimento
    Seja especifico e tecnico, mas mantenha a linguagem acessivel.
    Não sugira procedimentos que não estejam documentados no contexto.
    Base de Conhecimento: {context}
    Pergunta do Cliete: {question}
    Resposta Tecnica baseada na base de conhecimento: """
)


# Template para análise do histórico
prompt_historico_conversas = PromptTemplate(
    input_variables=["historico", "question"],
    template="""Analise o histórico da conversa para entender o contexto do problema.
    Use essas informações para complementar sua resposta, evitando repetir soluções já tentadas.
    Considere a evolução do problema descrito pelo cliente.

    Histórico da Conversa: {historico}

    Pergunta Atual: {question}

    Análise contextual do histórico:"""
)


# Template para resposta final combinada
prompt_final = PromptTemplate(
    input_variables=["resposta_base_conhecimento", "resposta_historico_conversas"],
    template="""Combine as informações técnicas e o contexto histórico para criar uma resposta completa.
    Priorize soluções que ainda não foram tentadas pelo cliente.
    Se necessário, sugira escalonamento para técnico especializado.
    Mantenha tom profissional e prestativo.

    Informações Técnicas: {resposta_base_conhecimento}

    Contexto da Conversa: {resposta_historico_conversas}

    Resposta Final Integrada:"""
)


# st.text(f"Base de conhecimento carregada: {len(knowledge_base_content)} caracteres")
# st.text("Pergunta do cliente: {pergunta}")

chain_base_conhecimento = prompt_base_conhecimento | gemini
chain_historico_conversas = prompt_historico_conversas | gemini
chain_final = prompt_final | gemini

# executar primeiro chain da base de conhecimento

st.text("1. Consultando base de conhecimento...")
resultado_base_conhecimento = chain_base_conhecimento.invoke({
    "context" : inputs["context"],
    "question" : inputs["question"]
})

st.text("2. Analisando historico da conversa...")
resultado_historico_conversas = chain_historico_conversas.invoke({
    "historico" : inputs["historico"],
    "question" : inputs["question"]
})

# executar chain final - combinação

st.text("3. Gerando resposta integrada...")
resultado_final = chain_final.invoke({
    "resposta_base_conhecimento" : resultado_base_conhecimento.content,
    "resposta_historico_conversas" : resultado_historico_conversas.content
})

""" 
st.text("\n ANALISE DA BASE DE CONHECIMENTO:")
st.text("-" * 40)
st.text(resultado_base_conhecimento.content)

st.text('-_' * 60)

st.text("\n Resposta final para o cliente:")
st.text("-" * 40)
"""
st.text(resultado_final.content)