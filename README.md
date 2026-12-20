<div align="center">
  <!-- Troque URL_DO_GIF_DE_ROBO por um link direto (.gif/.webp) de uma fonte externa ou asset publicado -->
  <img src="https://raw.githubusercontent.com/SEU_USUARIO/Agent-RAG/main/assets/robot.gif" alt="Robô assistente IA animado" width="180" />

  <h1>Agent-RAG — Assistente de RH</h1>
  <p>
    <strong>Assistente virtual baseado em RAG (Retrieval-Augmented Generation) para consulta de políticas internas com foco em respostas fiéis ao contexto e redução de alucinações.</strong>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.13-3B3025?style=for-the-badge&logo=python&logoColor=D6B98C" alt="Python 3.13" />
    <img src="https://img.shields.io/badge/Streamlit-UI-3B3025?style=for-the-badge&logo=streamlit&logoColor=D6B98C" alt="Streamlit" />
    <img src="https://img.shields.io/badge/LangChain-LCEL-3B3025?style=for-the-badge" alt="LangChain LCEL" />
    <img src="https://img.shields.io/badge/Google_Gemini-LLM-3B3025?style=for-the-badge" alt="Google Gemini" />
    <img src="https://img.shields.io/badge/FAISS-Vector_DB-3B3025?style=for-the-badge" alt="FAISS" />
    <img src="https://img.shields.io/badge/Docker-Multi--stage-3B3025?style=for-the-badge&logo=docker&logoColor=D6B98C" alt="Docker" />
    <img src="https://img.shields.io/badge/uv-Env-3B3025?style=for-the-badge" alt="uv" />
  </p>
</div>

---

## Sobre o Projeto

O **Agent-RAG** é um assistente de Recursos Humanos desenvolvido para responder dúvidas sobre políticas internas (férias, home office e normas administrativas) utilizando **exclusivamente** os documentos indexados. O objetivo é demonstrar arquitetura RAG, prevenção de alucinações, busca vetorial e empacotamento em container para portfólio e vagas de estágio em Engenharia de Software.

## Técnicas Aplicadas

- **RAG (Retrieval-Augmented Generation):** separa recuperação de trechos relevantes da geração de resposta.
- **Controle de Alucinação:** prompt restrito ao contexto recuperado, orientando o modelo a informar explicitamente quando não há base suficiente.
- **Embeddings e Busca Vetorial:** `GoogleGenerativeAIEmbeddings` (`models/gemini-embedding-001`) com índice `FAISS` (`faiss-cpu`).
- **Pipeline Declarativo (LCEL):** composição com `ChatPromptTemplate`, `RunnablePassthrough`, `ChatGoogleGenerativeAI` e `StrOutputParser`.
- **Interface com Estado:** chat em `Streamlit` mantendo histórico em `st.session_state`.
- **Containerização Multi-stage:** build com `uv`, usuário não-root (`python`), `.dockerignore` para excluir `.env` e arquivos pesados, e porta dinâmica `${PORT:-8000}`.

## Fluxo

```mermaid
flowchart LR
    A[Pergunta] --> B[Streamlit]
    B --> C[Embedding da Consulta]
    C --> D[(FAISS)]
    D --> E[Contexto Recuperado]
    E --> F[Prompt + Regras]
    A --> F
    F --> G[Google Gemini]
    G --> H[Resposta Fundamentada]
