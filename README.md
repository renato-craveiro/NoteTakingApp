# NoteTakingApp ☁️📝

Um app simples de apontamento de notas, com backend Python + Flask, frontend HTML/JS, e banco de dados simulado na AWS usando **LocalStack**.
Ideal para mostrar **experiência com cloud, Terraform e AWS** sem precisar de recursos reais na nuvem.

---

## Estrutura do projeto

```
NoteTakingApp/
├── backend/
│   └── notes_handler.py      # API Flask
├── frontend/
│   ├── index.html
│   └── app.js                # JS do frontend
├── infrastructure/
│   └── main.tf               # Terraform para criar DynamoDB local
└── README.md
```

---

## Pré-requisitos

* Python 3.x
* Pip
* Terraform
* Docker (opcional, para rodar LocalStack)

**Dependências Python:**

```bash
pip install flask boto3 flask-cors
```

---

Três partes principais:

Frontend → Interface do usuário (browser, via Nginx).

Backend → API em Flask que gerencia notas no DynamoDB.

LocalStack → Simula os serviços da AWS localmente (DynamoDB, S3, etc).



---

## 1. Rodar LocalStack (simula AWS local)

Você pode rodar de duas formas:

### Opção A: Python

```bash
pip install localstack
localstack start
```

### Opção B: Docker (recomendado no Windows)

```bash
docker run --rm -it -p 4566:4566 -p 4571:4571 localstack/localstack
```

> LocalStack irá simular o DynamoDB na porta `4566`.

---

## 2. Criar tabela DynamoDB local com Terraform

1. Navegue para a pasta `infrastructure`:

```bash
cd infrastructure
```

2. Inicialize o Terraform:

```bash
terraform init
```

3. Crie a tabela:

```bash
.\terraform.exe apply
```

* Confirme digitando `yes`.
* A tabela `Notes` será criada no LocalStack.

⚠️ Certifique-se de que o LocalStack esteja rodando antes de aplicar o Terraform.

---

## 3. Rodar o backend (API Flask)

Na raiz do projeto:

```bash
python backend/notes_handler.py
```

* Backend roda na porta **5000**.
* Endpoints disponíveis:

  * `GET /notes` → Lista todas as notas
  * `POST /notes` → Cria uma nota (JSON: `{ "title": "...", "content": "..." }`)

> CORS já está habilitado para que o frontend possa acessar a API.

---

## 4. Rodar o frontend (HTML/JS)

1. Navegue para a pasta `frontend`:

```bash
cd frontend
```

2. Inicie um servidor local com Python:

```bash
python -m http.server 3000
```

3. Abra no navegador:

```
http://localhost:3000
```

* Agora você consegue adicionar e listar notas normalmente.

---

## 5. Fluxo completo

1. LocalStack simula o DynamoDB (AWS local)
2. Terraform cria tabela `Notes` no LocalStack
3. Backend Flask conecta ao DynamoDB local
4. Frontend JS consome a API do backend

---

## 6. Observações

* Todo o projeto roda **localmente**, sem usar recursos reais da AWS.
* Ideal para mostrar no GitHub conhecimento em:

  * Cloud computing (AWS simulada)
  * Infrastructure as Code (Terraform)
  * Backend + Frontend full-stack

---

## 7. Próximos passos / melhorias

* Adicionar **autenticação** simples (JWT)
* Adicionar **edição e remoção de notas**
* Implementar **armazenamento em S3 local** para arquivos anexos
* Criar **Docker Compose** para subir backend + frontend + LocalStack juntos

---
