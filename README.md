BDD Monitor
Sistema Web de Monitoreo de Infraestructura de Base de Datos

BDD Monitor es una aplicación web desarrollada con Django que permite visualizar reportes de salud de bases de datos PostgreSQL mediante un dashboard interactivo.

Los reportes son generados previamente por scripts de análisis que producen archivos en formato JSON, los cuales contienen información sobre conexiones, consultas pesadas y diferentes indicadores de estado del servidor.

La aplicación web carga estos archivos y presenta la información de forma clara mediante un panel web.

Características

Dashboard con resumen del estado del sistema

Tarjetas de estado de checks (OK, WARN, CRIT)

Tabla de checks de salud del sistema

Explicación de cada check mediante tooltips

Visualización de consultas con mayor tiempo de ejecución

Historial de reportes de monitoreo

Visualización de reportes individuales

Interfaz web limpia y simple

Arquitectura del sistema

El sistema separa la generación de datos de su visualización.

Script de análisis PostgreSQL
        │
        ▼
Generación de archivo JSON
        │
        ▼
Carpeta reports/
        │
        ▼
Aplicación Django
        │
        ▼
Views (procesamiento)
        │
        ▼
Templates HTML
        │
        ▼
Dashboard Web
Estructura del proyecto
bdd_monitor/
│
├── manage.py
├── db.sqlite3
│
├── bdd_monitor/
│   ├── settings.py
│   ├── urls.py
│
├── monitor/
│   ├── views.py
│   ├── urls.py
│
│   ├── templates/
│   │   └── monitor/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       └── reportes.html
│
│   └── static/
│       └── monitor/
│           └── css/
│               └── style.css
│
└── reports/
    └── archivos JSON de monitoreo
Ejemplo de archivo JSON

Los reportes utilizados por el sistema tienen una estructura similar a la siguiente:

{
  "database": "example_db",
  "server_version": "PostgreSQL 16",
  "timestamp_utc": "2026-03-04T20:55:35",
  "checks": [
    {
      "name": "connections_total",
      "value": 45,
      "status": "OK",
      "details": "Número total de conexiones activas"
    }
  ],
  "queries": {
    "top_total_exec_time": [
      {
        "calls": 120,
        "total_exec_time": 3200,
        "mean_exec_time": 26,
        "query": "SELECT ..."
      }
    ]
  }
}
Instalación

Clonar el repositorio:

git clone https://github.com/usuario/bdd_monitor.git

Entrar al proyecto:

cd bdd_monitor

Crear entorno virtual:

python -m venv venv

Activar entorno virtual:

Windows

venv\Scripts\activate

Instalar Django:

pip install django

Aplicar migraciones:

python manage.py migrate

Ejecutar servidor:

python manage.py runserver

Abrir en el navegador:

http://127.0.0.1:8000
Uso del sistema

Generar archivos JSON mediante scripts de análisis de base de datos.

Copiar los archivos en la carpeta:

reports/

Acceder al dashboard para visualizar el último reporte.

Acceder a Reportes para ver el historial completo.

Tecnologías utilizadas

Python

Django

HTML

CSS

JSON

Posibles mejoras futuras

integración directa con bases de datos en tiempo real

generación automática de reportes periódicos

visualización de métricas mediante gráficos

envío de alertas automáticas

integración con herramientas de observabilidad como Grafana

Autor

Dayanna Flores Flores

Proyecto desarrollado como parte del programa Talento Digital – Full Stack Python Trainee.