### Passo 1: Criar e ativar o ambiente virtual (`venv`)

* **No Linux / Mac:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

* **No Windows (Prompt de Comando / PowerShell):**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```

### Passo 2: Instalar as dependências
Com o `(venv)` ativo no terminal, instale as bibliotecas:
```bash
pip install -r requirements.txt
```
*(Caso o arquivo `requirements.txt` não esteja disponível, instale manualmente com: `pip install fastapi uvicorn pydantic requests`)*

### Passo 3: Iniciar o servidor da API
```bash
uvicorn main:app --reload
```

Com o servidor rodando, acesse no navegador:
* **App Visual (Tela de tradução):** `http://127.0.0.1:8000/`
* **Painel de Testes da API (Swagger):** `http://127.0.0.1:8000/docs`