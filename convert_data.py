import pandas as pd
import json
import numpy as np

def create_sample_data():
    """Crear datos de ejemplo para el dashboard"""
    np.random.seed(42)
    
    sabores = ['Vainilla', 'Chocolate', 'Fresa', 'Menta', 'Arándano', 'Caramelo', 'Nuez', 'Café', 'Limón', 'Mango']
    categorias = ['Helado', 'Sorbete', 'Yogur helado', 'Paleta', 'Cono']
    
    data = []
    for i in range(50):
        sabor = np.random.choice(sabores)
        categoria = np.random.choice(categorias)
        cantidad = np.random.randint(20, 300)
        precio = round(np.random.uniform(2.0, 12.0), 2)
        ventas = np.random.randint(30, 800)
        stock_minimo = np.random.randint(15, 100)
        
        data.append({
            'id': i + 1,
            'sabor': sabor,
            'categoria': categoria,
            'cantidad': cantidad,
            'precio': precio,
            'ventas': ventas,
            'stock_minimo': stock_minimo,
            'valor_total': round(cantidad * precio, 2),
            'estado_stock': 'Bajo' if cantidad < stock_minimo else 'Normal' if cantidad < stock_minimo * 1.5 else 'Alto'
        })
    
    return data

def save_data_to_json():
    """Guardar datos en formato JSON"""
    try:
        # Intentar cargar el archivo Excel
        df = pd.read_excel('inventario helado montefredo.xlsx')
        df = df.dropna(how='all')
        
        # Convertir a formato JSON
        data = []
        for index, row in df.iterrows():
            item = {}
            for col in df.columns:
                if pd.notna(row[col]):
                    item[col.lower().replace(' ', '_')] = row[col]
            if item:
                data.append(item)
        
        print(f"Datos cargados del Excel: {len(data)} registros")
        
    except Exception as e:
        print(f"Error al cargar Excel: {e}")
        print("Generando datos de ejemplo...")
        data = create_sample_data()
    
    # Guardar en archivo JSON
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("✅ Datos guardados en data.json")
    return data

if __name__ == "__main__":
    data = save_data_to_json()
    print(f"📊 Total de productos: {len(data)}")
