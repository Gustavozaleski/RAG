<div align="center">

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 200" width="200" height="182" role="img" aria-label="Robô IA Animado">
  <defs>
    <linearGradient id="ragGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#D6B98C"/>
      <stop offset="100%" stop-color="#9A7A4C"/>
    </linearGradient>
    <linearGradient id="ragDark" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2E261E"/>
      <stop offset="100%" stop-color="#171512"/>
    </linearGradient>
  </defs>

  <ellipse cx="110" cy="182" rx="42" ry="6" fill="#000000" opacity="0.35">
    <animate attributeName="rx" values="42;34;42" dur="3s" repeatCount="indefinite"/>
  </ellipse>

  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-8; 0,0" dur="3s" repeatCount="indefinite"/>

    <line x1="110" y1="28" x2="110" y2="52" stroke="url(#ragGold)" stroke-width="5" stroke-linecap="round"/>
    <circle cx="110" cy="22" r="6" fill="#D6B98C">
      <animate attributeName="r" values="5;8;5" dur="1.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;1;0.7" dur="1.6s" repeatCount="indefinite"/>
    </circle>

    <rect x="44" y="82" width="12" height="32" rx="6" fill="url(#ragGold)"/>
    <rect x="164" y="82" width="12" height="32" rx="6" fill="url(#ragGold)"/>

    <rect x="54" y="52" width="112" height="84" rx="22" fill="url(#ragDark)" stroke="url(#ragGold)" stroke-width="4"/>
    <rect x="68" y="68" width="84" height="44" rx="12" fill="#0E0D0B" stroke="#3B3025" stroke-width="2"/>

    <rect x="82" y="82" width="18" height="16" rx="6" fill="#D6B98C">
      <animate attributeName="height" values="16;16;2;16;16" keyTimes="0;0.45;0.48;0.51;1" dur="4s" repeatCount="indefinite"/>
      <animate attributeName="y" values="82;82;89;82;82" keyTimes="0;0.45;0.48;0.51;1" dur="4s" repeatCount="indefinite"/>
    </rect>
    <rect x="120" y="82" width="18" height="16" rx="6" fill="#D6B98C">
      <animate attributeName="height" values="16;16;2;16;16" keyTimes="0;0.45;0.48;0.51;1" dur="4s" repeatCount="indefinite"/>
      <animate attributeName="y" values="82;82;89;82;82" keyTimes="0;0.45;0.48;0.51;1" dur="4s" repeatCount="indefinite"/>
    </rect>

    <path d="M 96 123 Q 110 130 124 123" fill="none" stroke="#D6B98C" stroke-width="3" stroke-linecap="round"/>

    <rect x="76" y="142" width="68" height="24" rx="10" fill="url(#ragDark)" stroke="url(#ragGold)" stroke-width="3"/>
    <circle cx="96" cy="154" r="3" fill="#D6B98C"/>
    <circle cx="110" cy="154" r="3" fill="#D6B98C"/>
    <circle cx="124" cy="154" r="3" fill="#D6B98C"/>
  </g>
</svg>

# Agent-RAG — Assistente de RH

Assistente de RH baseado em RAG construído com Python, Streamlit, LangChain, Google Gemini e FAISS. Responde perguntas sobre políticas internas usando exclusivamente os documentos indexados para evitar alucinações, com embeddings vetoriais, gerenciamento via uv e containerização Docker multi-stage.

[![Python](https://img.shields.io/badge/Python-3.13-3B3025?style=for-the-badge&logo=python&logoColor=D6B98C)](#)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-3B3025?style=for-the-badge&logo=streamlit&logoColor=D6B98C)](#)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL-3B3025?style=for-the-badge)](#)
[![Gemini](https://img.shields.io/badge/Google_Gemini-LLM-3B3025?style=for-the-badge)](#)
[![FAISS](https://img.shields.io/badge/FAISS-Vector_DB-3B3025?style=for-the-badge)](#)
[![Docker](https://img.shields.io/badge/Docker-Multi--stage-3B3025?style=for-the-badge&logo=docker&logoColor=D6B98C)](#)
[![uv](https://img.shields.io/badge/uv-Env-3B3025?style=for-the-badge)](#)

</div>

## Técnicas aplicadas
- **RAG (Retrieval-Augmented Generation):** separa recuperação de trechos relevantes da geração final.
- **Grounding e anti-alucinação:** prompt restrito ao contexto recuperado, respondendo que não sabe quando a informação não existe.
- **Embeddings + Busca Vetorial:** `GoogleGenerativeAIEmbeddings` e `FAISS` para similaridade semântica.
- **Pipeline LCEL:** composição declarativa com `ChatPromptTemplate`, `RunnablePassthrough`, `ChatGoogleGenerativeAI` e `StrOutputParser`.
- **Docker multi-stage com `uv`:** build enxuto, usuário não-root e porta dinâmica `${PORT:-8000}`.

## Como rodar
```bash
# Local
uv run streamlit run app_basic.py

# Docker
docker build -f ./Dockerfile -t dockerrag .
docker run -p 8000:8000 -e API_KEY=sua_chave dockerrag
