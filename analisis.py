import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

def analyze_data(csv_path):
    """
    Lee un CSV, calcula estadísticas y genera un gráfico.
    Retorna un diccionario con estadísticas y la imagen en base64.
    """
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        return {"error": f"No se pudo leer el archivo: {e}"}

    results = {}
    
    # Estadísticas básicas
    cols = ['col1', 'col2']
    stats = {}
    for col in cols:
        if col in df.columns:
            stats[col] = {
                'media': df[col].mean(),
                'mediana': df[col].median(),
                'std': df[col].std()
            }
    results['stats'] = stats

    # Generar gráfico
    try:
        plt.figure(figsize=(6, 4))
        plt.scatter(df['col1'], df['col2'], c='blue', alpha=0.5)
        plt.title('Dispersión: Col1 vs Col2')
        plt.xlabel('Col1')
        plt.ylabel('Col2')
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()

        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)
        results['plot_url'] = base64.b64encode(img.getvalue()).decode()
        plt.close()
    except Exception as e:
        results['plot_error'] = f"Error generando gráfico: {e}"

    return results
