#!/bin/bash

# Exemplos de uso da API de Notificações

API_URL="http://localhost:5000"

echo "================================"
echo "1. Health Check"
echo "================================"
curl -X GET "$API_URL/health" | python -m json.tool
echo -e "\n\n"

echo "================================"
echo "2. Enviar notificações válidas"
echo "================================"
curl -X POST "$API_URL/notifications" \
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
    },
    {
      "package_name": "com.instagram",
      "title": "Pedro",
      "content": "Curtiu sua foto!",
      "created_at": "2026-05-24T18:10:00"
    }
  ]' | python -m json.tool
echo -e "\n\n"

echo "================================"
echo "3. Enviar com notificação inválida (falta content)"
echo "================================"
curl -X POST "$API_URL/notifications" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "package_name": "com.whatsapp",
      "title": "João",
      "created_at": "2026-05-24T18:00:00"
    },
    {
      "package_name": "com.telegram",
      "title": "Maria",
      "content": "Mensagem válida",
      "created_at": "2026-05-24T18:05:00"
    }
  ]' | python -m json.tool
echo -e "\n\n"

echo "================================"
echo "4. Listar todas as notificações"
echo "================================"
curl -X GET "$API_URL/notifications" | python -m json.tool
echo -e "\n\n"

echo "================================"
echo "5. Enviar body inválido (não é array)"
echo "================================"
curl -X POST "$API_URL/notifications" \
  -H "Content-Type: application/json" \
  -d '{
    "package_name": "com.whatsapp",
    "title": "João",
    "content": "Teste",
    "created_at": "2026-05-24T18:00:00"
  }' | python -m json.tool
echo -e "\n"
