# Notification Listener Backend

Backend simples em Flask para receber notificações de um aplicativo Android.

## 📋 Características

- ✅ Validação de payload JSON
- ✅ Armazenamento em SQLite
- ✅ Respostas estruturadas com estatísticas
- ✅ Ignora notificações inválidas automaticamente
- ✅ Endpoint para listar notificações
- ✅ Health check

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.8+
- pip

### Instalação

```bash
# Clonar/entrar no diretório
cd notification_listener

# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# No Windows:
venv\Scripts\activate
# No macOS/Linux:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### Executar o servidor

```bash
python app.py
```

O servidor iniciará em `http://localhost:5000`

## 📡 Endpoints

### POST /notifications

Recebe um array JSON de notificações.

**Request:**
```bash
curl -X POST http://localhost:5000/notifications \
  -H "Content-Type: application/json" \
  -d '[
    {
      "package_name": "com.whatsapp",
      "title": "João",
      "content": "Oi, tudo bem?",
      "created_at": "2026-05-24T18:00:00"
    },
    {
      "package_name": "com.telegram",
      "title": "Maria",
      "content": "Olá!",
      "created_at": "2026-05-24T18:05:00"
    }
  ]'
```

**Response (200 OK):**
```json
{
  "received": 2,
  "saved": 2,
  "ignored": 0,
  "message": "Notificações processadas com sucesso"
}
```

### GET /notifications

Lista as últimas 100 notificações salvas.

**Request:**
```bash
curl http://localhost:5000/notifications
```

**Response (200 OK):**
```json
{
  "count": 2,
  "notifications": [
    {
      "id": 1,
      "package_name": "com.whatsapp",
      "title": "João",
      "content": "Oi, tudo bem?",
      "created_at": "2026-05-24T18:00:00",
      "received_at": "2026-05-24T18:00:30.123456"
    },
    {
      "id": 2,
      "package_name": "com.telegram",
      "title": "Maria",
      "content": "Olá!",
      "created_at": "2026-05-24T18:05:00",
      "received_at": "2026-05-24T18:05:15.654321"
    }
  ]
}
```

### GET /health

Verifica se o servidor está funcionando.

**Request:**
```bash
curl http://localhost:5000/health
```

**Response (200 OK):**
```json
{
  "status": "ok",
  "message": "API de notificações está funcionando"
}
```

## 📝 Formato de Payload

Cada notificação deve conter:

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `package_name` | string | ✅ | Nome do pacote (ex: com.whatsapp) |
| `title` | string | ✅ | Título ou remetente da notificação |
| `content` | string | ✅ | Conteúdo da notificação |
| `created_at` | string | ✅ | Data/hora no formato ISO (ex: 2026-05-24T18:00:00) |

## 🗄️ Banco de Dados

O SQLite é criado automaticamente ao iniciar o servidor.

**Arquivo:** `notifications.db`

**Tabela:** `notifications`

```sql
CREATE TABLE notifications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    package_name TEXT NOT NULL,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL,
    received_at TEXT NOT NULL
)
```

## ⚙️ Validação e Tratamento de Erros

### Notificações Válidas
- Todas as notificações com campos obrigatórios são salvas
- Contagem incrementada em `saved`

### Notificações Inválidas
- Campos faltando → ignoradas
- Campos vazios → ignoradas
- Tipo incorreto → ignoradas
- Contagem incrementada em `ignored`

### Exemplos de Request Inválido

**Array vazio:**
```json
[]
```
Response: `received: 0, saved: 0, ignored: 0`

**Notificação sem campos obrigatórios:**
```json
[
  {
    "package_name": "com.whatsapp"
    // faltam: title, content, created_at
  }
]
```
Response: `received: 1, saved: 0, ignored: 1`

**Body não é array:**
```json
{
  "package_name": "com.whatsapp"
}
```
Response: HTTP 400 - "Body deve ser um array JSON"

## 📱 Exemplo com Python Requests

```python
import requests
import json

url = "http://localhost:5000/notifications"

notifications = [
    {
        "package_name": "com.whatsapp",
        "title": "João",
        "content": "Oi, tudo bem?",
        "created_at": "2026-05-24T18:00:00"
    },
    {
        "package_name": "com.telegram",
        "title": "Maria",
        "content": "Olá!",
        "created_at": "2026-05-24T18:05:00"
    }
]

response = requests.post(url, json=notifications)
print(response.json())
```

## 🔧 Troubleshooting

### Porta 5000 já está em uso
```bash
# Windows
netstat -ano | findstr :5000

# macOS/Linux
lsof -i :5000
```

Para usar outra porta, modifique a última linha do `app.py`:
```python
app.run(debug=True, host="0.0.0.0", port=8000)  # Mude 5000 para 8000
```

### Erro de permissão no banco de dados
Certifique-se de ter permissão de escrita no diretório onde o script está localizado.

## 📂 Estrutura do Projeto

```
notification_listener/
├── app.py              # Código principal da aplicação
├── requirements.txt    # Dependências do projeto
├── README.md          # Este arquivo
└── notifications.db   # Banco de dados SQLite (criado automaticamente)
```

## 🛑 Parar o servidor

Pressione `CTRL + C` no terminal.

---

**MVP desenvolvido com foco em simplicidade e eficiência!** 🎯
