<div align="center">
  <img src="./assets/robot.svg" alt="Robô IA Animado" width="220" />

  <h1>Agent-RAG — Assistente de RH</h1>
  <p>
    <strong>Assistente virtual baseado em RAG (Retrieval-Augmented Generation) para consulta de políticas internas com foco em respostas fiéis ao contexto e redução de alucinações.</strong>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.13-3B3025?style=for-the-badge&logo=python&logoColor=D6B98C" alt="Python" />
    <img src="https://img.shields.io/badge/Streamlit-1.x-3B3025?style=for-the-badge&logo=streamlit&logoColor=D6B98C" alt="Streamlit" />
    <img src="https://img.shields.io/badge/LangChain-Core-3B3025?style=for-the-badge&logo=chainlink&logoColor=D6B98C" alt="LangChain" />
    <img src="https://img.shields.io/badge/Google_Gemini-API-3B3025?style=for-the-badge&logo=googlegemini&logoColor=D6B98C" alt="Google Gemini" />
    <img src="https://img.shields.io/badge/FAISS-Vector_Search-3B3025?style=for-the-badge&logo=meta&logoColor=D6B98C" alt="FAISS" />
    <img src="https://img.shields.io/badge/Docker-Multi--stage-3B3025?style=for-the-badge&logo=docker&logoColor=D6B98C" alt="Docker" />
    <img src="https://img.shields.io/badge/uv-Package_Manager-3B3025?style=for-the-badge&logo=astral&logoColor=D6B98C" alt="uv" />
  </p>
</div>

---

## 📌 Sobre o Projeto

O **Agent-RAG** é um assistente de Recursos Humanos desenvolvido para responder dúvidas sobre políticas internas da empresa (como férias, home office e regras administrativas) usando **exclusivamente** as informações presentes nos documentos indexados.

O projeto foi construído como parte do meu portfólio de **Engenharia de Software** para demonstrar na prática a integração entre **LLMs**, **busca semântica com vetores**, **engenharia de prompt restritiva** e **empacotamento em container** pronto para deploy.

---

## ✨ Técnicas e Arquitetura Aplicadas

- **RAG (Retrieval-Augmented Generation):** Separação entre a base de conhecimento (documentos indexados) e a geração de texto, permitindo respostas contextualizadas sem depender apenas do conhecimento pré-treinado do modelo.
- **Controle de Alucinação via Prompt Engineering:** O prompt do sistema instrui o modelo a responder de forma formal, objetiva e em PT-BR, declarando explicitamente que não sabe a resposta caso a informação não esteja no contexto recuperado.
- **Busca Semântica e Embeddings:** Uso de `GoogleGenerativeAIEmbeddings` para transformar textos em vetores e `FAISS` para indexação e recuperação eficiente de trechos relevantes.
- **Pipeline Declarativo com LangChain (LCEL):** Orquestração limpa com `RunnablePassthrough`, `ChatPromptTemplate`, `ChatGoogleGenerativeAI` e `StrOutputParser`.
- **Interface de Chat com Estado:** Construída em `Streamlit`, mantendo o histórico da conversa na sessão (`st.session_state`) com feedback visual durante o processamento.
- **Containerização Docker Multi-stage + `uv`:** Build em múltiplas etapas com `uv` para instalação reproduzível de dependências, execução com usuário não-root (`python`) e suporte à porta dinâmica via `${PORT:-8000}`.

---

## 🔄 Fluxo da Aplicação

```mermaid
flowchart LR
    A[Pergunta do Usuário] --> B[Streamlit UI]
    B --> C[Embedding da Pergunta]
    C --> D[(FAISS Vector Store)]
    D --> E[Contexto Recuperado]
    E --> F[Prompt Template + Regras]
    A --> F
    F --> G[Google Gemini LLM]
    G --> H[Resposta Fundamentada]
    H --> B
