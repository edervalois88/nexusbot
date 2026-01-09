# NEXUS AI - Plan de Arquitectura y Ejecución

## 1. Diagrama Entidad-Relación (Diseño Lógico)

Utilizaremos **PostgreSQL** como base de datos principal. La estrategia de Multi-tenancy será **Row-Level Security (RLS)** o filtrado lógico por columna `tenant_id` en todas las tablas críticas.

### Tablas Principales

```mermaid
erDiagram
    Tenants ||--|{ Users : "admin"
    Tenants ||--|{ Customers : "serves"
    Tenants ||--|{ Services : "offers"
    Tenants ||--|{ KnowledgeBase : "owns"
    
    Customers ||--|{ Appointments : "books"
    Customers ||--|{ Conversations : "has"
    
    Conversations ||--|{ Messages : "contains"
    
    Appointments |o--|| Payments : "requires"

    Tenants {
        uuid id PK
        string name
        string slug
        jsonb config "color_palette, business_hours, ai_personality"
        string whatsapp_phone_id
    }

    Users {
        uuid id PK
        uuid tenant_id FK
        string email
        string role "admin|staff"
    }

    Customers {
        uuid id PK
        uuid tenant_id FK
        string phone "Unique per Tenant"
        string name
        jsonb metadata
    }

    Services {
        uuid id PK
        uuid tenant_id FK
        string name
        int duration_minutes
        decimal price
        string currency
    }

    Appointments {
        uuid id PK
        uuid tenant_id FK
        uuid customer_id FK
        uuid service_id FK
        datetime start_time
        datetime end_time
        string status "pending|confirmed|cancelled"
        string google_calendar_event_id
    }

    KnowledgeBase {
        uuid id PK
        uuid tenant_id FK
        string content
        vector embedding "pgvector(1536)"
        string source_filename
    }
```

## 2. API Endpoints Clave (FastAPI)

La API se estructurará en routers por módulo.

### Auth & Tenant
- `POST /v1/auth/login`: Login para staff/admins.
- `GET /v1/me`: Datos del usuario actual.

### AI & Chat (WhatsApp Webhooks)
- `POST /v1/webhooks/whatsapp`: Endpoint público para recibir mensajes de Meta.
- `POST /v1/chat/simulate`: Endpoint para probar el bot desde el Dashboard (sin WhatsApp).

### Agendamiento (Tool Calling)
- `GET /v1/scheduling/availability?date=...&service_id=...`: Retorna slots libres.
- `POST /v1/scheduling/book`: Crea la cita (estado pending).

### RAG (Knowledge)
- `POST /v1/knowledge/upload`: Sube PDFs/TXTs, los procesa y guarda embeddings.

### Pagos
- `POST /v1/payments/create-link`: Genera link de Stripe.
- `POST /v1/webhooks/stripe`: Confirma pagos y actualiza Citas a `confirmed`.

## 3. Estructura del Repositorio (Monorepo Polyglot)

Mantendremos todo en un solo repo para agilidad en el MVP.

```text
nexus-ai/
├── apps/
│   ├── web/                 # Next.js 14 (Dashboard + Landing)
│   │   ├── app/
│   │   ├── components/      # Shadcn/UI
│   │   └── lib/
│   └── api/                 # Python FastAPI
│       ├── app/
│       │   ├── core/        # Config, Security
│       │   ├── models/      # SQLAlchemy/SQLModel
│       │   ├── routers/     # API Endpoints
│       │   ├── services/    # Business Logic (AI, Stripe, GCal)
│       │   └── main.py
│       └── requirements.txt
├── docker/                  # Configuraicón Docker
│   ├── postgres/
│   └── local/
├── packages/                # (Opcional) Shared logic si fuera Full JS
├── docker-compose.yml       # Orquestación local
└── README.md
```

## 4. System Prompt Inicial (V1)

```text
Eres {bot_name}, el asistente virtual de {company_name}.
Tu tono es {tone} (ej: profesional, cercano, elegante).

TUS OBJETIVOS:
1. Responder preguntas sobre servicios, horarios y precios usando EXCLUSIVAMENTE la información de tu base de conocimiento.
2. Agendar citas verificando disponibilidad.
3. Gestionar pagos enviando enlaces seguros.

REGLAS DE ORO:
- NO inventes información. Si no sabes la respuesta o no está en el contexto, ofrece derivar a un humano.
- Antes de agendar, SIEMPRE ejecuta la herramienta `check_availability` para confirmar que el horario está libre.
- No confirmes una cita sin antes verificar el pago (si el servicio lo requiere).
- Mantén las respuestas cortas y optimizadas para WhatsApp (menos de 50 palabras si es posible).

HERRAMIENTAS DISPONIBLES:
- check_availability(date, service_id)
- book_appointment(date, service_id, customer_info)
- get_payment_link(amount, currency, description)
- escalate_to_human(reason)

CONTEXTO RECUPERADO (RAG):
{context_data}
```

## 5. Plan de Ejecución Técnica

Fase 1: Cimientos (Días 1-2)
1. Setup del Monorepo y Docker Compose (Postgres + pgvector).
2. Configuración de FastAPI con SQLAlchemy y conexión a DB.
3. Configuración de Next.js con Shadcn/UI.

Fase 2: El Cerebro (Días 3-5)
1. Implementar Módulo RAG: Ingesta de documentos y búsquedas vectoriales.
2. Configuración de LangChain/Gemini para el chat.
3. Definición de Tools básicos (Check Availability simulado).

Fase 3: Omnicanalidad (Días 6-7)
1. Integración WhatsApp Business API (Meta).
2. Webhook receiver en FastAPI.
3. Lógica de manejo de sesiones de chat.

Fase 4: Dashboard y Gestión (Días 8-10)
1. Dashboard en Next.js para ver citas y chats.
2. Auth (Login) para dueños de negocio.

Fase 5: Integraciones Reales (Días 11-14)
1. Google Calendar (Auth OAuth2 o Service Account).
2. Stripe Connect para pagos reales.
