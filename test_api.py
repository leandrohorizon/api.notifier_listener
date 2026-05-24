#!/usr/bin/env python3
"""
Script de teste para a API de Notificações
Simula o envio de notificações como se fosse um dispositivo Android
"""

import requests
import json
from datetime import datetime, timedelta

API_URL = "http://localhost:5000"

def test_health_check():
    """Testa o health check da API."""
    print("\n✅ Testando Health Check...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    return response.status_code == 200

def test_valid_notifications():
    """Testa envio de notificações válidas."""
    print("\n✅ Testando Notificações Válidas...")

    notifications = [
        {
            "package_name": "com.whatsapp",
            "title": "João",
            "content": "Oi, tudo bem?",
            "created_at": (datetime.now() - timedelta(minutes=5)).isoformat()
        },
        {
            "package_name": "com.telegram",
            "title": "Maria",
            "content": "Olá! Como vai?",
            "created_at": (datetime.now() - timedelta(minutes=3)).isoformat()
        },
        {
            "package_name": "com.instagram",
            "title": "Pedro",
            "content": "Curtiu sua foto!",
            "created_at": (datetime.now() - timedelta(minutes=1)).isoformat()
        },
        {
            "package_name": "com.facebook",
            "title": "Ana",
            "content": "Enviou uma amizade",
            "created_at": datetime.now().isoformat()
        }
    ]

    response = requests.post(f"{API_URL}/notifications", json=notifications)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    return response.status_code == 200 and response.json()["saved"] == 4

def test_mixed_notifications():
    """Testa envio com notificações válidas e inválidas."""
    print("\n✅ Testando Notificações Mistas (válidas + inválidas)...")

    notifications = [
        {
            "package_name": "com.whatsapp",
            "title": "João",
            "content": "Mensagem válida",
            "created_at": datetime.now().isoformat()
        },
        {
            "package_name": "com.telegram",
            "title": "Maria"
            # Falta 'content' e 'created_at'
        },
        {
            "package_name": "com.instagram",
            "title": "",  # Vazio
            "content": "Curtiu sua foto!",
            "created_at": datetime.now().isoformat()
        },
        {
            "package_name": "com.messenger",
            "title": "Carlos",
            "content": "Outra mensagem válida",
            "created_at": datetime.now().isoformat()
        }
    ]

    response = requests.post(f"{API_URL}/notifications", json=notifications)
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2, ensure_ascii=False)}")

    # Esperamos: 4 recebidas, 2 salvas, 2 ignoradas
    is_correct = (
        response.status_code == 200 and
        data["received"] == 4 and
        data["saved"] == 2 and
        data["ignored"] == 2
    )
    return is_correct

def test_invalid_body():
    """Testa envio com body inválido (não é array)."""
    print("\n✅ Testando Body Inválido (não é array)...")

    invalid_body = {
        "package_name": "com.whatsapp",
        "title": "João",
        "content": "Teste",
        "created_at": datetime.now().isoformat()
    }

    response = requests.post(f"{API_URL}/notifications", json=invalid_body)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    return response.status_code == 400

def test_empty_array():
    """Testa envio de array vazio."""
    print("\n✅ Testando Array Vazio...")

    response = requests.post(f"{API_URL}/notifications", json=[])
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2, ensure_ascii=False)}")
    return response.status_code == 200 and data["received"] == 0

def test_list_notifications():
    """Testa listagem de notificações."""
    print("\n✅ Testando Listagem de Notificações...")

    response = requests.get(f"{API_URL}/notifications")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Total de notificações: {data['count']}")

    if data["count"] > 0:
        print(f"Últimas notificações:")
        for notif in data["notifications"][:3]:
            print(f"  - [{notif['package_name']}] {notif['title']}: {notif['content']}")

    return response.status_code == 200

def run_all_tests():
    """Executa todos os testes."""
    print("=" * 60)
    print("🧪 INICIANDO TESTES DA API DE NOTIFICAÇÕES")
    print("=" * 60)

    tests = [
        ("Health Check", test_health_check),
        ("Notificações Válidas", test_valid_notifications),
        ("Notificações Mistas", test_mixed_notifications),
        ("Body Inválido", test_invalid_body),
        ("Array Vazio", test_empty_array),
        ("Listar Notificações", test_list_notifications),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Erro ao executar teste: {str(e)}")
            results.append((name, False))

    print("\n" + "=" * 60)
    print("📊 RESUMO DOS TESTES")
    print("=" * 60)

    for name, result in results:
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{status}: {name}")

    total_passed = sum(1 for _, result in results if result)
    total_tests = len(results)
    print(f"\nTotal: {total_passed}/{total_tests} testes passaram")
    print("=" * 60)

if __name__ == "__main__":
    try:
        run_all_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao servidor em http://localhost:5000")
        print("Certifique-se de que o servidor está rodando com: python app.py")
    except Exception as e:
        print(f"❌ Erro inesperado: {str(e)}")
