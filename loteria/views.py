from django.shortcuts import render
from . import services

def dashboard(request, juego_id='melate-retro'):
    """Dashboard dinámico para el juego seleccionado."""
    df, config = services.cargar_datos(juego_id)

    if config is None:
        return render(request, 'loteria/error.html', {
            'titulo': 'Sorteo no encontrado',
            'mensaje': f'El sorteo «{juego_id}» no existe.',
            'detalle': 'Vuelve al inicio y elige uno de los sorteos disponibles.',
        }, status=404)

    if df is None:
        return render(request, 'loteria/error.html', {
            'titulo': 'Datos no disponibles',
            'mensaje': f'No hay datos cargados para {config["nombre"]}.',
            'detalle': 'El archivo de resultados no está disponible en el servidor. Inténtalo más tarde.',
        }, status=503)

    stats = services.analizar_datos(df, config)
    predicciones, ultimo_sorteo = services.predecir_markov(df, config)
    companeros = services.obtener_companeros(df)
    
    # Variables para el generador
    boletos_generados = None
    cantidad_default = 3
    filtro_default = ""
    
    # Si el usuario presionó "Generar"
    if request.method == 'POST':
        cantidad = int(request.POST.get('cantidad', 3))
        filtro = request.POST.get('filtro_pares', '')
        cantidad_default = cantidad
        filtro_default = filtro
        
        boletos_generados = services.generar_boletos_markov(df, config, cantidad, filtro)
    
    context = {
        'juego_id': juego_id,
        'config': config,
        'total_sorteos': len(df),
        'ultimo_sorteo': ultimo_sorteo,
        'stats': stats[:5],
        'atrasos': sorted(stats, key=lambda x: x['atraso'], reverse=True)[:5],
        'predicciones': predicciones,
        'companeros': companeros,
        'boletos_generados': boletos_generados,
        'cantidad_default': cantidad_default,
        'filtro_default': filtro_default
    }
    return render(request, 'loteria/dashboard.html', context)