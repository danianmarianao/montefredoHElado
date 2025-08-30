# 🍦 Dashboard Web - Montefredo

Una aplicación web moderna y responsive para visualizar el inventario de la heladería Montefredo, desarrollada con HTML, CSS y JavaScript puro.

## 🎨 Características

- **Diseño Moderno**: Tema inspirado en heladerías premium con colores pasteles
- **Totalmente Responsive**: Se adapta perfectamente a cualquier dispositivo
- **Gráficos Interactivos**: Visualizaciones dinámicas con Chart.js
- **Filtros y Búsqueda**: Funcionalidades avanzadas de filtrado
- **Sin Dependencias Externas**: Solo HTML, CSS y JavaScript
- **Carga Rápida**: Optimizado para rendimiento

## 📊 Gráficos Incluidos

1. **Distribución por Sabor** - Gráfico de dona que muestra la popularidad de cada sabor
2. **Distribución por Categoría** - Gráfico de barras para tipos de productos
3. **Precios vs Ventas** - Gráfico de dispersión para análisis de correlación
4. **Stock vs Stock Mínimo** - Gráfico de barras comparativo
5. **Tabla Interactiva** - Vista detallada con filtros y búsqueda

## 🚀 Instalación y Uso

### Opción 1: Abrir Directamente
1. **Descarga todos los archivos** en una carpeta
2. **Abre `index.html`** en tu navegador web
3. **¡Listo!** La aplicación se ejecutará automáticamente

### Opción 2: Servidor Local (Recomendado)
1. **Instala un servidor local** (opcional, pero recomendado)
   ```bash
   # Con Python 3
   python -m http.server 8000
   
   # Con Node.js
   npx serve .
   
   # Con PHP
   php -S localhost:8000
   ```

2. **Abre en el navegador**: `http://localhost:8000`

## 📁 Estructura del Proyecto

```
prueba/
├── index.html              # Página principal
├── styles.css              # Estilos CSS
├── script.js               # Lógica JavaScript
├── data.json               # Datos del inventario (generado automáticamente)
├── convert_data.py         # Script para convertir Excel a JSON
├── README_WEB.md           # Esta documentación
└── inventario helado montefredo.xlsx  # Datos originales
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

### Funcionalidades Interactivas
- **Búsqueda en Tiempo Real**: Filtra productos por nombre
- **Filtro por Categoría**: Filtra por tipo de producto
- **Gráficos Responsivos**: Se adaptan al tamaño de pantalla
- **Estados de Stock**: Indicadores visuales de nivel de inventario

## 🎨 Paleta de Colores

El dashboard utiliza una paleta inspirada en heladerías:
- **Rosa Helado**: #FF6B9D (Color principal)
- **Turquesa**: #4ECDC4 (Color secundario)
- **Amarillo Crema**: #FFE66D (Acentos)
- **Marrón Chocolate**: #8B4513 (Elementos destacados)
- **Verde Menta**: #98FB98 (Elementos informativos)
- **Rosa Fresa**: #FF69B4 (Elementos de alerta)

## 📱 Compatibilidad

### Navegadores Soportados
- ✅ Chrome (recomendado)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Opera

### Dispositivos
- ✅ Desktop
- ✅ Tablet
- ✅ Móvil
- ✅ Pantallas táctiles

## 🔧 Personalización

### Cambiar Colores
Edita las variables CSS en `styles.css`:
```css
:root {
    --primary: #FF6B9D;      /* Color principal */
    --secondary: #4ECDC4;    /* Color secundario */
    /* ... más colores */
}
```

### Agregar Nuevos Gráficos
1. Agrega el canvas en `index.html`
2. Crea la función en `script.js`
3. Llámala en `createCharts()`

### Modificar Datos
- Edita `data.json` directamente
- O modifica `convert_data.py` para procesar tu archivo Excel

## 🐛 Solución de Problemas

### Los gráficos no se muestran
- Verifica que Chart.js esté cargado correctamente
- Revisa la consola del navegador para errores

### Los datos no se cargan
- Asegúrate de que `data.json` esté en la misma carpeta
- Verifica que el servidor web esté funcionando

### Problemas de estilo
- Limpia la caché del navegador
- Verifica que `styles.css` esté enlazado correctamente

## 📊 Análisis de Datos

### Interpretación de Gráficos

**Distribución por Sabor:**
- Muestra qué sabores son más populares
- Ayuda a planificar la producción

**Distribución por Categoría:**
- Identifica qué tipos de productos venden mejor
- Útil para decisiones de inventario

**Precios vs Ventas:**
- Revela la relación entre precio y demanda
- Ayuda a optimizar precios

**Stock vs Stock Mínimo:**
- Identifica productos con stock bajo
- Alerta para reabastecimiento

## 🚀 Próximas Mejoras

- [ ] Exportación a PDF
- [ ] Gráficos de tendencias temporales
- [ ] Dashboard en tiempo real
- [ ] Notificaciones de stock bajo
- [ ] Modo oscuro
- [ ] Más tipos de gráficos

## 📞 Soporte

Para cualquier problema:
1. Revisa la consola del navegador (F12)
2. Verifica que todos los archivos estén presentes
3. Asegúrate de usar un navegador moderno

---

**¡Disfruta explorando los datos de Montefredo! 🍦✨**

*Desarrollado con ❤️ para heladerías que quieren crecer*
