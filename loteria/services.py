import pandas as pd
import numpy as np
import os
from collections import Counter
from itertools import combinations
from django.conf import settings

# Configuración de cada juego
JUEGOS = {
    'melate-retro': {'max_num': 39, 'bolas': 6, 'archivo': 'melate_retro.csv', 'nombre': 'Melate Retro'},
    'melate': {'max_num': 56, 'bolas': 6, 'archivo': 'melate.csv', 'nombre': 'Melate'},
    'chispazo': {'max_num': 28, 'bolas': 5, 'archivo': 'chispazo.csv', 'nombre': 'Chispazo'}
}

def cargar_datos(juego_id):
    config = JUEGOS.get(juego_id)
    if not config: return None, None
    
    ruta = os.path.join(settings.BASE_DIR, 'data', config['archivo'])
    try:
        df = pd.read_csv(ruta)
        df.columns = [c.strip() for c in df.columns]
        return df.iloc[::-1].reset_index(drop=True), config
    except FileNotFoundError:
        return None, config

def analizar_datos(df, config):
    max_num = config['max_num']
    todos = df.values.flatten()
    todos = todos[~np.isnan(todos)].astype(int)
    conteo = Counter(todos)
    total_sorteos = len(df)
    
    atrasos = {}
    for n in range(1, max_num + 1):
        idx = df[df.apply(lambda r: n in r.values, axis=1)].index
        atrasos[n] = len(df) - 1 - idx.max() if len(idx) > 0 else len(df)

    tabla = pd.DataFrame({
        "numero": list(range(1, max_num + 1)),
        "frecuencia": [conteo.get(n, 0) for n in range(1, max_num + 1)],
        "atraso": [atrasos[n] for n in range(1, max_num + 1)]
    })
    tabla["probabilidad"] = (tabla["frecuencia"] / total_sorteos * 100).round(2)
    return tabla.sort_values("frecuencia", ascending=False).to_dict('records')

def predecir_markov(df, config):
    max_num = config['max_num']
    bolas = config['bolas']
    
    transiciones = np.zeros((max_num + 1, max_num + 1))
    for i in range(len(df) - 1):
        actual = df.iloc[i].values.astype(int)
        siguiente = df.iloc[i+1].values.astype(int)
        for a in actual:
            for s in siguiente:
                transiciones[a][s] += 1
                
    probabilidades = np.zeros((max_num + 1, max_num + 1))
    for i in range(1, max_num + 1):
        suma = transiciones[i].sum()
        if suma > 0:
            probabilidades[i] = transiciones[i] / suma

    ultimo = df.iloc[-1].values.astype(int)
    probs_sig = np.zeros(max_num + 1)
    for num in ultimo:
        probs_sig += probabilidades[num]
    probs_sig /= bolas
    
    pred = [{"numero": i, "prob": round(probs_sig[i] * 100, 3)} for i in range(1, max_num + 1)]
    return sorted(pred, key=lambda x: x['prob'], reverse=True)[:10], ultimo.tolist()

def obtener_companeros(df):
    pares_conteo = Counter()
    for _, row in df.iterrows():
        nums = sorted([int(x) for x in row.values if not pd.isna(x)])
        for par in combinations(nums, 2):
            pares_conteo[par] += 1
    return [{"n1": k[0], "n2": k[1], "veces": v} for k, v in pares_conteo.most_common(10)]

def generar_boletos_markov(df, config, cantidad, filtro_pares):
    max_num = config['max_num']
    bolas = config['bolas']
    
    # 1. Obtener probabilidades de Markov (igual que en la predicción)
    transiciones = np.zeros((max_num + 1, max_num + 1))
    for i in range(len(df) - 1):
        actual = df.iloc[i].values.astype(int)
        siguiente = df.iloc[i+1].values.astype(int)
        for a in actual:
            for s in siguiente:
                transiciones[a][s] += 1
                
    probabilidades = np.zeros((max_num + 1, max_num + 1))
    for i in range(1, max_num + 1):
        suma = transiciones[i].sum()
        if suma > 0:
            probabilidades[i] = transiciones[i] / suma

    ultimo = df.iloc[-1].values.astype(int)
    probs_sig = np.zeros(max_num + 1)
    for num in ultimo:
        probs_sig += probabilidades[num]
    probs_sig /= bolas
    
    # 2. Normalizar las probabilidades para np.random.choice
    probs_choice = probs_sig[1:] / probs_sig[1:].sum()
    numeros = np.arange(1, max_num + 1)
    
    boletos = []
    intentos = 0
    
    # 3. Generar boletos con filtro
    while len(boletos) < cantidad and intentos < 10000:
        boleto = np.random.choice(numeros, size=bolas, replace=False, p=probs_choice)
        boleto_ordenado = sorted(boleto.tolist())
        
        # Contar pares
        pares_en_boleto = sum(1 for x in boleto_ordenado if x % 2 == 0)
        
        # Aplicar filtro (si es que se seleccionó uno)
        if not filtro_pares or pares_en_boleto == int(filtro_pares):
            if boleto_ordenado not in boletos: # Evitar duplicados
                boletos.append(boleto_ordenado)
        
        intentos += 1
        
    return boletos