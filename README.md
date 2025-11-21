# Function Python Simples para Deploy Gratuito (PaaS)

Este repositório contém uma Function simples desenvolvida em Python com o framework Flask, pronta para ser implantada em serviços de Plataforma como Serviço (PaaS) que oferecem um *tier* gratuito, como **Render**, **Railway** ou **Heroku**.

A Function simula um processamento de dados, invertendo e colocando em maiúsculas o texto fornecido.

## Estrutura do Projeto

```
.
├── app.py              # O código principal da Function (Flask)
├── requirements.txt    # Dependências do Python (Flask e Gunicorn)
└── Procfile            # Arquivo de configuração para o PaaS (define o comando de inicialização)
```

## Como Usar Localmente

1.  **Clone o repositório** (após subir para o GitHub).
2.  **Crie um ambiente virtual** e ative-o:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Execute a aplicação:**
    ```bash
    python app.py
    ```
    A Function estará rodando em `http://127.0.0.1:5000`.

## Como Testar a Function

A Function expõe dois *endpoints*:

1.  **Endpoint de Saúde (`/`):**
    *   URL: `http://127.0.0.1:5000/`
    *   Retorno: `{"message": "A Function Python está rodando...", "status": "online"}`

2.  **Endpoint de Processamento (`/processar`):**
    *   URL: `http://127.0.0.1:5000/processar?input=SEU_DADO`
    *   Exemplo: `http://127.0.0.1:5000/processar?input=hello_world`
    *   Retorno: `{"input_received": "hello_world", "processed_result": "DLROW_OLLEH", "status": "success"}`

## Implantação Gratuita (PaaS)

O arquivo `Procfile` já está configurado para o deploy em plataformas PaaS.

1.  **Crie uma conta** em um serviço como Render, Railway ou Heroku.
2.  **Crie um novo serviço web** e conecte-o a este repositório GitHub.
3.  O serviço irá detectar o `Procfile` e o `requirements.txt` e usará o comando `web: gunicorn app:app` para iniciar a Function.
4.  A plataforma irá automaticamente expor a Function em uma URL pública.

**Comando de Inicialização (Gunicorn):**

O `Procfile` usa o Gunicorn para servir a aplicação de forma robusta:

```bash
web: gunicorn app:app
```

Onde:
*   `app`: refere-se ao arquivo `app.py`.
*   `app`: refere-se ao objeto `app = Flask(__name__)` dentro do arquivo.
*   O Gunicorn irá automaticamente usar a variável de ambiente `PORT` fornecida pela plataforma.
