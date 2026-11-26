# 🎲 Pronos AI

**Plataforma web de análisis estadístico y modelado probabilístico con Machine Learning para los sorteos de Melate, Melate Retro y Chispazo.**

---

## 📋 Descripción

**Pronos AI** es una aplicación web desarrollada en **Python y Django** que centraliza el historial de resultados de los tres principales sorteos de Pronósticos (Lotería Nacional de México). A través de un pipeline de procesamiento de datos y modelos probabilísticos (Cadenas de Markov), el sistema identifica tendencias históricas, frecuencias, rezagos y correlaciones entre números para presentar métricas claras en un dashboard interactivo, responsivo y de alto rendimiento.

El proyecto incluye un **Generador de Jugadas con IA** que combina las probabilidades de transición de Markov con filtros estadísticos (como el equilibrio de números pares e impares) para sugerir combinaciones numéricas.

> ⚠️ **Nota técnica:** Este proyecto tiene fines estrictamente educativos, estadísticos y de demostración de ingeniería de software/ciencia de datos. Los sorteos son eventos aleatorios independientes y las métricas generadas no garantizan resultados futuros. **Juega con responsabilidad.**

---

## ✨ Características principales

* **Dashboard Unificado:** Interfaz con pestañas dinámicas para alternar entre los tres juegos sin recargar la página.
* **Soporte Multi-Sorteo:** Arquitectura unificada que adapta dinámicamente las reglas, rangos y métricas para:
  * **Melate** (6 números del 1 al 56)
  * **Melate Retro** (6 números del 1 al 39)
  * **Chispazo** (5 números del 1 al 28)
* **Predicción Probabilística (Cadenas de Markov):** Cálculo de probabilidades de transición basadas en secuencias históricas para estimar los 10 números con mayor peso estadístico para el próximo sorteo.
* **Análisis de Frecuencia y Rezagos:** Identificación en tiempo real de los números más recurrentes (*Top 5 Más Frecuentes*) y aquellos con mayor número de sorteos sin aparecer (*Top 5 Más Atrasados*).
* **Matriz de Co-ocurrencia (Números Compañeros):** Detección de pares de números que tienden a aparecer juntos con mayor frecuencia en un mismo sorteo.
* **Generador de Boletos:** Herramienta interactiva que utiliza las probabilidades de Markov para generar jugadas, permitiendo aplicar un filtro estricto de paridad (ej. forzar combinaciones con exactamente 3 números pares y 3 impares).
* **Interfaz Dark Mode (SEO Friendly):** Dashboard responsivo construido con Tailwind CSS. Al ser renderizado en el servidor (SSR), es 100% indexable por motores de búsqueda.

---

## 🛠️ Stack Tecnológico

* **Backend:** Python 3.11+, Django 5.x
* **Ciencia de Datos & IA:** NumPy, Pandas (Cálculo de matrices de Markov y frecuencias)
* **Frontend:** HTML5, Tailwind CSS, Django Templates
* **Base de Datos:** SQLite (Desarrollo)
* **Despliegue en Producción:** AlmaLinux 9

---

## 📂 Estructura del Proyecto

```text
pronos_ai/
├── data/                   # Datasets históricos en formato CSV
│   ├── chispazo.csv
│   ├── melate.csv
│   └── melate_retro.csv
├── loteria/                # App principal de Django
│   ├── templates/loteria/  # Vistas HTML (dashboard.html)
│   ├── services.py         # Lógica de IA (Markov, frecuencias, co-ocurrencia)
│   ├── urls.py             # Enrutamiento de la app
│   └── views.py            # Controladores dinámicos
├── pronos_ai/              # Configuración principal del proyecto
│   ├── settings.py
│   └── urls.py
├── manage.py
├── passenger_wsgi.py       # Punto de entrada para Apache en producción
└── requirements.txt