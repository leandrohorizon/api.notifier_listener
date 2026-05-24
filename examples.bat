@echo off
REM Exemplos de uso da API de Notificações (Windows)

setlocal enabledelayedexpansion

set API_URL=http://localhost:5000

echo.
echo ================================
echo 1. Health Check
echo ================================
curl -X GET "%API_URL%/health"
echo.
echo.

echo ================================
echo 2. Enviar notificacoes validas
echo ================================
curl -X POST "%API_URL%/notifications" ^
  -H "Content-Type: application/json" ^
  -d "[ { \"package_name\": \"com.whatsapp\", \"title\": \"Joao\", \"content\": \"Oi, tudo bem?\", \"created_at\": \"2026-05-24T18:00:00\" }, { \"package_name\": \"com.telegram\", \"title\": \"Maria\", \"content\": \"Ola!\", \"created_at\": \"2026-05-24T18:05:00\" }, { \"package_name\": \"com.instagram\", \"title\": \"Pedro\", \"content\": \"Curtiu sua foto!\", \"created_at\": \"2026-05-24T18:10:00\" } ]"
echo.
echo.

echo ================================
echo 3. Enviar com notificacao invalida
echo ================================
curl -X POST "%API_URL%/notifications" ^
  -H "Content-Type: application/json" ^
  -d "[ { \"package_name\": \"com.whatsapp\", \"title\": \"Joao\", \"created_at\": \"2026-05-24T18:00:00\" }, { \"package_name\": \"com.telegram\", \"title\": \"Maria\", \"content\": \"Mensagem valida\", \"created_at\": \"2026-05-24T18:05:00\" } ]"
echo.
echo.

echo ================================
echo 4. Listar todas as notificacoes
echo ================================
curl -X GET "%API_URL%/notifications"
echo.
echo.

echo ================================
echo 5. Enviar body invalido
echo ================================
curl -X POST "%API_URL%/notifications" ^
  -H "Content-Type: application/json" ^
  -d "{ \"package_name\": \"com.whatsapp\", \"title\": \"Joao\", \"content\": \"Teste\", \"created_at\": \"2026-05-24T18:00:00\" }"
echo.
