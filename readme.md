# 🤖 Chatbot com IA em Tempo Real (Streamlit + OpenAI)

Projeto desenvolvido em Python com o objetivo de criar um **chatbot interativo em tempo real**, utilizando **Streamlit** para interface e **OpenAI API** para geração de respostas inteligentes.

---

## 🚀 Sobre o projeto

Este projeto simula uma conversa com inteligência artificial em tempo real, permitindo que o usuário envie mensagens e receba respostas dinâmicas.

A aplicação mantém o histórico da conversa, proporcionando uma experiência contínua e mais natural.

---

## 🧠 Funcionalidades

- Interface de chat interativa com Streamlit  
- Integração com API da OpenAI  
- Histórico de conversa com `session_state`  
- Respostas em tempo real  
- Estrutura simples e escalável  

---

## 🛠️ Tecnologias utilizadas

- Python  
- Streamlit  
- OpenAI API  
- python-dotenv  

---

## 📂 Estrutura do projeto

```
📁 projeto
 ┣ 📄 main.py
 ┣ 📄 .env
 ┣ 📄 .env_example
 ┣ 📄 .gitignore
 ┗ 📄 README.md
```

---

## ⚙️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/Thalysinho/Criacao-de-Chatbot-com-IA-em-Tempo-Real
```

2. Instale as dependências:

```bash
pip install streamlit openai python-dotenv
```

3. Configure a variável de ambiente:

Crie um arquivo `.env` na raiz do projeto:

```
OPENAI_API_KEY= sua_chave_aqui
```

4. Execute a aplicação:

```bash
python -m streamlit run main.py
```

---

## 🔐 Segurança

A chave da API não é exposta no código.

O projeto utiliza um arquivo `.env` para armazenar informações sensíveis, garantindo maior segurança e boas práticas de desenvolvimento.

---

## 💬 Exemplo de uso

- Usuário envia uma mensagem  
- A mensagem é enviada para a API da OpenAI  
- A resposta é exibida no chat em tempo real  

---

## 👨‍💻 Autor

**Thalys Cotta**

- GitHub: https://github.com/Thalysinho  
- LinkedIn: https://www.linkedin.com/in/thalys-cotta/

---

## 📢 Observação

Projeto desenvolvido com fins educacionais, com foco no aprendizado de integração com IA, interfaces interativas e boas práticas de desenvolvimento.
