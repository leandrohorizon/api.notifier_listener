Essas queries já dão MUITO poder pro seu projeto.

---

# Últimas notificações

```sql
SELECT created_at, package_name, title, content
FROM notifications
ORDER BY created_at DESC
LIMIT 100;
```

# Gastos

```sql
SELECT created_at, package_name, title, content
FROM notifications
WHERE
    package_name = 'com.itau'
    OR package_name = 'digital.vee.veepay'
    OR package_name = 'com.google.android.apps.walletnfcrel'
    AND strftime('%Y-%m', created_at) = '2026-05';
ORDER BY created_at DESC
```

---

# Apps que mais notificam

```sql
SELECT
    package_name,
    COUNT(*) AS total
FROM notifications
GROUP BY package_name
ORDER BY total DESC;
```

---

# Horários com mais atividade

```sql
SELECT
    strftime('%H', created_at) AS hour,
    COUNT(*) AS total
FROM notifications
GROUP BY hour
ORDER BY total DESC;
```

---

# Volume por dia

```sql
SELECT
    DATE(created_at) AS day,
    COUNT(*) AS total
FROM notifications
GROUP BY day
ORDER BY day DESC;
```

---

# Buscar produto específico

```sql
SELECT *
FROM notifications
WHERE
    LOWER(title) LIKE '%rtx%'
    OR LOWER(content) LIKE '%rtx%'
ORDER BY created_at DESC;
```

---

# Detectar promoções

```sql
SELECT *
FROM notifications
WHERE
    content LIKE '%R$%'
    OR content LIKE '%desconto%'
    OR content LIKE '%promo%'
ORDER BY created_at DESC;
```

---

# Top palavras mais frequentes

```sql
SELECT
    title,
    COUNT(*) AS total
FROM notifications
GROUP BY title
ORDER BY total DESC
LIMIT 50;
```

---

# Apps mais ativos por dia

```sql
SELECT
    DATE(created_at) AS day,
    package_name,
    COUNT(*) AS total
FROM notifications
GROUP BY day, package_name
ORDER BY day DESC, total DESC;
```

---

# Possíveis notificações financeiras

```sql
SELECT *
FROM notifications
WHERE
    LOWER(content) LIKE '%pix%'
    OR LOWER(content) LIKE '%cartão%'
    OR LOWER(content) LIKE '%compra%'
    OR LOWER(content) LIKE '%pagamento%'
ORDER BY created_at DESC;
```

---

# Detectar spam

```sql
SELECT
    title,
    COUNT(*) AS total
FROM notifications
GROUP BY title
HAVING total > 20
ORDER BY total DESC;
```

---

# Mensagens repetidas

```sql
SELECT
    content,
    COUNT(*) AS total
FROM notifications
GROUP BY content
HAVING total > 5
ORDER BY total DESC;
```

---

# Notificações madrugada

```sql
SELECT *
FROM notifications
WHERE
    CAST(strftime('%H', created_at) AS INTEGER) BETWEEN 0 AND 5
ORDER BY created_at DESC;
```

---

# Detectar picos de atividade

```sql
SELECT
    strftime('%Y-%m-%d %H', created_at) AS hour_block,
    COUNT(*) AS total
FROM notifications
GROUP BY hour_block
ORDER BY total DESC
LIMIT 20;
```

---

# Produtos mais mencionados

```sql
SELECT *
FROM notifications
WHERE
    LOWER(content) LIKE '%ssd%'
    OR LOWER(content) LIKE '%iphone%'
    OR LOWER(content) LIKE '%monitor%'
    OR LOWER(content) LIKE '%rtx%'
ORDER BY created_at DESC;
```

---

# Grupos/canais mais ativos

(se o nome vier no title)

```sql
SELECT
    title,
    COUNT(*) AS total
FROM notifications
WHERE package_name LIKE '%telegram%'
GROUP BY title
ORDER BY total DESC;
```

---

# Alertas recentes

```sql
SELECT *
FROM notifications
WHERE
    created_at >= datetime('now', '-1 hour')
ORDER BY created_at DESC;
```

---

# Volume por app nas últimas 24h

```sql
SELECT
    package_name,
    COUNT(*) AS total
FROM notifications
WHERE created_at >= datetime('now', '-1 day')
GROUP BY package_name
ORDER BY total DESC;
```

---

# Detectar possíveis oportunidades

```sql
SELECT *
FROM notifications
WHERE
    LOWER(content) LIKE '%abaixo%'
    OR LOWER(content) LIKE '%últimas unidades%'
    OR LOWER(content) LIKE '%estoque%'
    OR LOWER(content) LIKE '%cupom%'
ORDER BY created_at DESC;
```

---

# Melhor melhoria que você pode fazer AGORA

Criar índices.

```sql
CREATE INDEX idx_package_name
ON notifications(package_name);

CREATE INDEX idx_created_at
ON notifications(created_at);
```

---

# Query MUITO poderosa pra IA

## Resumo diário bruto

```sql
SELECT
    package_name,
    title,
    content,
    created_at
FROM notifications
WHERE created_at >= datetime('now', '-1 day')
ORDER BY created_at DESC;
```

Você manda isso pra IA e pede:

```text
- resumir
- detectar padrões
- agrupar assuntos
- detectar oportunidades
- extrair gastos
- identificar produtos
```

---

# Outra ideia MUITO boa

Criar uma tabela derivada:

```sql
processed_notifications
```

Com:

```sql
id
notification_id
category
sentiment
importance
price_detected
product_detected
ai_summary
```
