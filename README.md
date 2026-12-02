# 🎲 Pronos AI

**Plataforma web de análisis estadístico y modelado probabilístico para los sorteos de Melate, Melate Retro y Chispazo.**

---

## 📋 Descripción

**Pronos AI** es una aplicación web desarrollada en **Python y Django** que centraliza el historial de resultados de los tres principales sorteos de Pronósticos (Lotería Nacional de México). A partir de archivos CSV, el sistema calcula frecuencias, rezagos, co-ocurrencias y probabilidades de transición (Cadenas de Markov) para presentar las métricas en un dashboard server-side renderizado, responsivo y en modo oscuro.

Incluye un **Generador de Jugadas** que muestrea combinaciones ponderadas por las probabilidades de Markov y permite aplicar un filtro estricto de paridad.

> ⚠️ **Nota técnica:** Este proyecto tiene fines estrictamente educativos, estadísticos y de demostración de ingeniería de software/ciencia de datos. Los sorteos son eventos aleatorios e independientes y las métricas generadas no garantizan resultados futuros. **Juega con responsabilidad.**

---

## ✨ Funcionalidades

* **Dashboard unificado:** interfaz con pestañas para alternar entre los tres juegos. Cada pestaña es un enlace al servidor (`/juego/<id>/`), por lo que la página se recarga con el sorteo seleccionado.
* **Soporte multi-sorteo:** configuración centralizada por juego en `loteria/services.py`:
  * **Melate**: 6 números del 1 al 56.
  * **Melate Retro**: 6 números del 1 al 39.
  * **Chispazo**: 5 números del 1 al 28.
* **Último sorteo:** muestra la combinación más reciente del juego activo.
* **Top 5 más frecuentes:** números con mayor cantidad de apariciones y su porcentaje sobre el total de sorteos.
* **Top 5 más atrasados:** números con más sorteos consecutivos sin aparecer.
* **Predicción probabilística (Markov):** matriz de transición entre sorteos consecutivos y ranking de los 10 números con mayor peso estadístico para el siguiente sorteo.
* **Números compañeros:** top 10 de pares de números que más veces han aparecido juntos en un mismo sorteo.
* **Generador de boletos:** genera de 1 a 10 jugadas sin repetir, con muestreo ponderado por Markov y filtro opcional de paridad (exactamente 2, 3 o 4 números pares).
* **Manejo de errores amigable:** un sorteo inexistente responde `404` y un CSV faltante responde `503`, ambos con una página de error propia (`loteria/error.html`) y un enlace para volver al inicio.
* **Interfaz responsiva:** Tailwind CSS v4 y daisyUI, con CSS compilado versionado en el repositorio.

---

## 🛠️ Stack tecnológico

* **Backend:** Python 3.11+ (probado con Python 3.15.2) y Django 6.1.3.
* **Análisis de datos:** NumPy 2.5.5 y Pandas 3.1.1.
* **Frontend:** Django Templates, Tailwind CSS v4.3.3 (vía `django-tailwind` 4.6.0) y daisyUI.
* **Base de datos:** SQLite, usada solo por las apps internas de Django (la app `loteria` no define modelos ni migraciones).
* **Producción:** WSGI con Apache/Passenger mediante `passenger_wsgi.py`.

> ℹ️ `requirements.txt` es un listado del entorno completo e incluye paquetes que la aplicación web no usa directamente (por ejemplo `streamlit`, `matplotlib`, `seaborn`, `altair`, `uvicorn`).

---

## 📂 Estructura del proyecto

```text
pronos_ai/
├── data/                              # Datasets históricos (CSV, sin fechas)
│   ├── chispazo.csv                   # 12,396 sorteos · R1–R5
│   ├── melate.csv                     #  4,295 sorteos · R1–R6
│   └── melate_retro.csv               #  1,689 sorteos · F1–F6
├── loteria/                           # App principal
│   ├── templates/loteria/
│   │   ├── dashboard.html
│   │   └── error.html                 # Página de error amigable (404/503)
│   ├── services.py                    # Lectura de datos y cálculos (Markov, frecuencias)
│   ├── tests.py                       # Tests de vistas (dashboard y errores)
│   ├── urls.py
│   └── views.py
├── pronos_ai/                         # Configuración del proyecto
│   ├── settings/
│   │   ├── base.py                    # Configuración común + carga de .env
│   │   ├── local.py                   # Desarrollo (hereda de base.py)
│   │   └── production.example.py      # Opcional: módulo de producción
│   ├── asgi.py
│   ├── urls.py
│   └── wsgi.py
├── theme/                             # App de Tailwind/daisyUI
│   ├── static/css/dist/styles.css     # CSS compilado (versionado)
│   ├── static_src/src/styles.css      # Punto de entrada de Tailwind
│   ├── static_src/src/daisyui*.mjs    # Bundles vendorizados de daisyUI
│   └── templates/base.html
├── manage.py
├── passenger_wsgi.py                  # Entrada WSGI para Passenger
└── requirements.txt
```

> Las variables sensibles viven en `.env` (ignorado por Git). `.env.example` sí se versiona como plantilla.

---

## ⚙️ Puesta en marcha (local)

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt

# Crear el archivo de entorno local a partir de la plantilla
cp .env.example .env
# Generar una SECRET_KEY y pegarla en .env:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

python manage.py migrate        # Solo para las apps internas de Django (admin, sesiones…)
python manage.py runserver
```

Abrir:

* <http://127.0.0.1:8000/> → Melate Retro (ruta por defecto)
* <http://127.0.0.1:8000/juego/melate/>
* <http://127.0.0.1:8000/juego/chispazo/>
* <http://127.0.0.1:8000/admin/> → administración de Django (requiere `createsuperuser`)

`manage.py` usa `pronos_ai.settings.local` por defecto, que hereda de `base.py`. `base.py` carga el `.env` de la raíz con `python-dotenv` antes de leer cualquier variable, así que el mismo `.env` funciona en Windows y Linux.

### Estilos (Tailwind)

El CSS ya está compilado en `theme/static/css/dist/styles.css`, por lo que `runserver` funciona sin Node ni pasos adicionales. Si se modifican clases en las plantillas:

```bash
python manage.py tailwind build     # Compilación única
python manage.py tailwind start     # Modo watch durante el desarrollo
```

---

## 🔗 Rutas

| Ruta | Vista | Descripción |
| --- | --- | --- |
| `/` | `loteria.views.dashboard` | Dashboard de Melate Retro (juego por defecto) |
| `/juego/<juego_id>/` | `loteria.views.dashboard` | Dashboard del juego indicado (`melate-retro`, `melate`, `chispazo`) |
| `/admin/` | Django Admin | Administración interna de Django |

---

## 🧠 Cómo se calculan las métricas

Todo el procesamiento está en `loteria/services.py` y se ejecuta en cada petición, en memoria:

1. **Carga de datos (`cargar_datos`):** lee el CSV del juego, limpia los nombres de columnas e invierte el orden de las filas. El código asume que los archivos están ordenados del sorteo más reciente al más antiguo y los normaliza a orden cronológico ascendente.
2. **Frecuencia y rezago (`analizar_datos`):** cuenta apariciones por número, calcula el rezago como la cantidad de sorteos desde la última aparición y estima `probabilidad = frecuencia / total_sorteos × 100`.
3. **Cadena de Markov (`predecir_markov`):** acumula transiciones entre todos los números de un sorteo y todos los del siguiente, normaliza cada fila y promedia las filas correspondientes a los números del último sorteo. El resultado es una señal heurística, no una cadena de Markov completa de orden superior.
4. **Co-ocurrencia (`obtener_companeros`):** cuenta todos los pares posibles dentro de cada sorteo y devuelve los 10 más repetidos.
5. **Generador (`generar_boletos_markov`):** normaliza la señal de Markov y muestrea sin reemplazo (`np.random.choice`), descarta duplicados y aplica el filtro de paridad. Limita la búsqueda a 10,000 intentos por petición.

---

## 🗃️ Datasets

Los CSV no incluyen fecha ni identificador de sorteo; cada fila es una combinación ganadora:

| Archivo | Columnas | Rango numérico | Sorteos (filas) |
| --- | --- | --- | --- |
| `data/melate.csv` | `R1`–`R6` | 1–56 | 4,295 |
| `data/melate_retro.csv` | `F1`–`F6` | 1–39 | 1,689 |
| `data/chispazo.csv` | `R1`–`R5` | 1–28 | 12,396 |

Para agregar un sorteo nuevo basta con añadir su CSV en `data/` y registrar su configuración (`max_num`, `bolas`, `archivo`, `nombre`) en el diccionario `JUEGOS` de `loteria/services.py`.

---

## 🔧 Configuración y despliegue

Toda la configuración vive en `base.py` y se alimenta de variables de entorno cargadas desde el `.env` de la raíz (vía `python-dotenv`):

| Variable | Obligatoria | Default | Uso |
| --- | --- | --- | --- |
| `SECRET_KEY` | Sí | — (falla al iniciar) | Clave criptográfica de Django |
| `DEBUG` | No | `False` | `True`, `1`, `yes` u `on` activan el modo debug |
| `ALLOWED_HOSTS` | No | vacío | Lista separada por comas |

* `base.py`: configuración común y lectura de variables de entorno.
* `local.py`: desarrollo; solo hereda de `base.py` (sin valores hardcodeados).
* `production.example.py`: opcional, solo si necesitás un módulo de producción dedicado.

`wsgi.py`, `asgi.py` y `passenger_wsgi.py` usan `pronos_ai.settings.base` por defecto. Si preferís otro módulo, definí `DJANGO_SETTINGS_MODULE` en el entorno (tiene prioridad sobre el `.env`).

Los valores ya exportados en el entorno del proceso **no** son sobrescritos por `.env` (comportamiento por defecto de `python-dotenv`), lo que permite inyectar secretos desde Passenger o el panel del hosting.

Despliegue típico en el VPS:

```bash
pip install -r requirements.txt
cp .env.example .env
# Editar .env: SECRET_KEY, DEBUG=False, ALLOWED_HOSTS=tu-dominio.com
python manage.py migrate
python manage.py collectstatic --noinput
# Reiniciar Passenger (ver instrucciones en la documentación del hosting)
```

---

## ⚠️ Limitaciones y notas conocidas

* **Sin modelos propios:** `loteria` no define modelos ni migraciones; toda la lógica vive en servicios y vistas. Las vistas se cubren con tests en `loteria/tests.py`.
* **Sin fechas:** los datasets solo contienen números, por lo que no es posible filtrar por rango temporal ni mostrar la fecha de cada sorteo.
* **Cálculo en cada petición:** los cálculos se recalculan en cada carga del dashboard; para datasets grandes conviene cachearlos o precalcularlos.
* **`db.sqlite3` versionado:** el archivo está en `.gitignore` pero ya fue commiteado previamente.
* **Dependencias sobrantes:** `requirements.txt` incluye paquetes del entorno que no usa la aplicación web.

---

> ⚠️ **Recuerda:** las métricas son estadísticas, no certezas. Juega con responsabilidad.
