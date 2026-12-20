import os
import time

import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

API_KEY = os.getenv("API_KEY")


def carregar_pdf():
    CarregarArquivoPDF = PyPDFLoader("politica_rh.pdf")
    textoDoArquivo = CarregarArquivoPDF.load()
    return textoDoArquivo


texto_PDF = carregar_pdf()


def separar_em_blocos(conteudoDoTexto):
    separador = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    listaBlocos = separador.split_documents(conteudoDoTexto)
    return listaBlocos


lista_blocos = separar_em_blocos(texto_PDF)


def criar_banco_de_vetores(lista_blocos, tamanho_lote=20, pausa_apos_erro=60):
    FerramentaDeEmbedding = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001", google_api_key=API_KEY
    )

    bancoDeVetores = None

    for i in range(0, len(lista_blocos), tamanho_lote):
        lote = lista_blocos[i : i + tamanho_lote]

        while True:
            try:
                if bancoDeVetores is None:
                    bancoDeVetores = FAISS.from_documents(lote, FerramentaDeEmbedding)
                else:
                    bancoDeVetores.add_documents(lote)
                break
            except Exception as e:
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    time.sleep(pausa_apos_erro)
                else:
                    raise

        time.sleep(1)

    return bancoDeVetores


banco_vetores = criar_banco_de_vetores(lista_blocos)


def criar_cadeia_agente(BancoDeVetores):
    prompt_template = ChatPromptTemplate.from_template(
        """ 
    Você é um assistente de RH que responde as perguntas sobre a politica da enpresa
    Use APENAS as informações do contexto abaixo para responder.

    REGRAS PARA RESPOSTAS:
    Se Não encontrar a resposta informe que não sabe a resposta
    Responde de forma formal e objetiva.
    E obrigatoriamente em portugues(PT-BR)

    Responda as perguntas com base nesse contexto: {context}

    A pergunta: {pergunta}
    Resposta:"""
    )

    CacadorDoBancoDeVetores = BancoDeVetores.as_retriever()

    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=API_KEY)

    cadeia = (
        {"context": CacadorDoBancoDeVetores, "pergunta": RunnablePassthrough()}
        | prompt_template
        | llm
        | StrOutputParser()
    )

    return cadeia


# ============================================================
# INTERFACE
# ============================================================

st.title("Assistente RAG — Políticas Internas")

# carregar chain e vector store
cadeia = criar_cadeia_agente(banco_vetores)

# inicia a lista de mensagens
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# exibe as mensagens na tela
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Pergunte sobre as políticas da empresa...")
if prompt:
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Buscando..."):
            answer = cadeia.invoke(prompt)
            st.write(answer)

    st.session_state["messages"].append({"role": "assistant", "content": answer})
