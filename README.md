# 🍦 Dashboard de Inventario - Montefredo

Un dashboard interactivo y moderno para visualizar el inventario de la heladería Montefredo, inspirado en las mejores heladerías del mundo.

## 🎨 Características

- **Tema Visual**: Diseño inspirado en heladerías famosas con colores pasteles y vibrantes
- **Gráficos Interactivos**: Visualizaciones dinámicas de los datos del inventario
- **Métricas en Tiempo Real**: KPIs importantes del negocio
- **Responsive**: Se adapta a diferentes tamaños de pantalla
- **Análisis Completo**: Distribución por sabores, categorías, precios y stock

## 📊 Gráficos Incluidos

1. **Distribución por Sabor** - Gráfico circular que muestra la popularidad de cada sabor
2. **Distribución por Categoría** - Gráfico de barras para tipos de productos
3. **Precios vs Ventas** - Análisis de correlación entre precio y rendimiento
4. **Stock vs Stock Mínimo** - Control de inventario y alertas
5. **Tabla de Datos** - Vista detallada de todos los productos

## 🚀 Instalación y Uso

### Prerrequisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Navegar a la carpeta del proyecto
   cd prueba
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```

4. **Abrir en el navegador**
   - Ve a: `http://127.0.0
   
   .1:8050`
   - La aplicación se abrirá automáticamente

## 📁 Estructura del Proyecto

```
prueba/
├── app.py                    # Aplicación principal
├── requirements.txt          # Dependencias de Python
├── README.md                # Este archivo
└── inventario helado montefredo.xlsx  # Datos del inventario
```

## 🎯 Funcionalidades

### Métricas Principales
- **Total de Productos**: Número total de productos en inventario
- **Valor Total**: Valor monetario total del inventario
- **Stock Total**: Cantidad total de unidades disponibles
- **Ventas Totales**: Total de ventas registradas

### Análisis de Datos
- **Distribución por Sabor**: Análisis de popularidad de sabores
- **Distribución por Categoría**: Análisis por tipo de producto
- **Análisis de Precios**: Relación entre precios y ventas
- **Control de Stock**: Monitoreo de niveles de inventario

## 🎨 Paleta de Colores

El dashboard utiliza una paleta de colores inspirada en heladerías:
- **Rosa Helado**: #FF6B9D (Color principal)
- **Turquesa**: #4ECDC4 (Color secundario)
- **Amarillo Crema**: #FFE66D (Acentos)
- **Marrón Chocolate**: #8B4513 (Elementos destacados)
- **Verde Menta**: #98FB98 (Elementos informativos)
- **Rosa Fresa**: #FF69B4 (Elementos de alerta)

## 🔧 Personalización

Puedes personalizar el dashboard modificando:
- **Colores**: Edita el diccionario `COLORS` en `app.py`
- **Gráficos**: Modifica las funciones de callback
- **Datos**: Reemplaza el archivo Excel con tus propios datos

## 📱 Compatibilidad

- ✅ Chrome
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Dispositivos móviles

## 🐛 Solución de Problemas

### Error al cargar datos
Si hay problemas con el archivo Excel, la aplicación generará datos de ejemplo automáticamente.

### Puerto ocupado
Si el puerto 8050 está ocupado, modifica la línea:
```python
app.run_server(debug=True, host='127.0.0.1', port=8050)
```

### Dependencias faltantes
Ejecuta nuevamente:
```bash
pip install -r requirements.txt
```

## 📞 Soporte

Para cualquier problema o sugerencia, revisa:
1. Que todas las dependencias estén instaladas
2. Que el archivo Excel esté en la misma carpeta
3. Que Python esté actualizado

---

**¡Disfruta explorando los datos de Montefredo! 🍦✨**
