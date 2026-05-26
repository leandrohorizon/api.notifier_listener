import sqlite3
import json
from datetime import datetime
from flask import Flask, request, jsonify
from pathlib import Path

app = Flask(__name__)

# Configuração do banco de dados
DB_PATH = "notifications.db"

def init_db():
    """Inicializa o banco de dados com a tabela de notificações."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            package_name TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            received_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def validate_notification(item):
    """
    Valida se uma notificação possui todos os campos obrigatórios.

    Args:
        item: Dicionário com dados da notificação

    Returns:
        Tuple[bool, dict]: (is_valid, notification_dict)
    """

    # Verificar se é um dicionário
    if not isinstance(item, dict):
        return False, None

    # Converter timestamp em milissegundos para formato de data
    try:
        created_at = item["created_at"]

        # Se for um número (timestamp em ms), converter para datetime
        if isinstance(created_at, (int, float)):
            # Dividir por 1000 para converter de milissegundos para segundos
            timestamp_seconds = created_at / 1000
            formatted_date = datetime.fromtimestamp(timestamp_seconds).strftime('%Y-%m-%d %H:%M:%S')
        else:
            # Se já for uma string, manter como está
            formatted_date = created_at
    except Exception as e:
        print(f"Erro ao converter timestamp: {str(e)}")
        formatted_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    return True, {
        "package_name": item["package_name"],
        "title": item["title"],
        "content": item["content"],
        "created_at": formatted_date
    }

def save_notification(notification):
    """
    Salva uma notificação válida no banco de dados.

    Args:
        notification: Dicionário com dados da notificação

    Returns:
        bool: True se salvo com sucesso, False caso contrário
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        received_at = datetime.now().isoformat()

        cursor.execute("""
            INSERT INTO notifications
            (package_name, title, content, created_at, received_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            notification["package_name"],
            notification["title"],
            notification["content"],
            notification["created_at"],
            received_at
        ))

        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Erro ao salvar notificação: {str(e)}")
        return False

@app.route("/notifications", methods=["POST"])
def receive_notifications():
    """
    Endpoint para receber notificações do aplicativo Android.

    Espera um array JSON com objetos contendo:
    - package_name (string)
    - title (string)
    - content (string)
    - created_at (string)

    Returns:
        JSON com estatísticas de recebimento e salvamento
    """
    try:
        data = request.get_json(force=True)

        # Validar se o body é uma lista
        if not isinstance(data, list):
            return jsonify({
                "error": "Body deve ser um array JSON",
                "received": 0,
                "saved": 0,
                "ignored": 0
            }), 400

        received_count = len(data)
        saved_count = 0
        ignored_count = 0

        # Processar cada notificação
        for item in data:
            is_valid, notification = validate_notification(item)

            if is_valid:
                if save_notification(notification):
                    saved_count += 1
                else:
                    ignored_count += 1
            else:
                ignored_count += 1

        return jsonify({
            "received": received_count,
            "saved": saved_count,
            "ignored": ignored_count,
            "message": "Notificações processadas com sucesso"
        }), 200

    except json.JSONDecodeError:
        return jsonify({
            "error": "JSON inválido",
            "received": 0,
            "saved": 0,
            "ignored": 0
        }), 400
    except Exception as e:
        return jsonify({
            "error": f"Erro ao processar notificações: {str(e)}",
            "received": 0,
            "saved": 0,
            "ignored": 0
        }), 500

@app.route("/health", methods=["GET"])
def health_check():
    """Endpoint de verificação de saúde da API."""
    return jsonify({
        "status": "ok",
        "message": "API de notificações está funcionando"
    }), 200

if __name__ == "__main__":
    # Inicializar banco de dados
    init_db()

    # Executar aplicação
    print("🚀 Iniciando servidor de notificações...")
    print("📍 URL: http://localhost:5000")
    print("📨 Endpoint POST: http://localhost:5000/notifications")
    print("📖 Listar notificações: http://localhost:5000/notifications (GET)")
    print("❤️  Health check: http://localhost:5000/health")

    app.run(debug=True, host="0.0.0.0", port=5000)
