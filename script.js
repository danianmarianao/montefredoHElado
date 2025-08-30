// Variables globales
let data = [];
let charts = {};

// Colores para los gráficos
const colors = {
    primary: '#FF6B9D',
    secondary: '#4ECDC4',
    accent: '#FFE66D',
    chocolate: '#8B4513',
    vanilla: '#F5F5DC',
    strawberry: '#FF69B4',
    mint: '#98FB98',
    blueberry: '#4B0082',
    colors: [
        '#FF6B9D', '#4ECDC4', '#FFE66D', '#8B4513', 
        '#F5F5DC', '#FF69B4', '#98FB98', '#4B0082',
        '#FFA07A', '#87CEEB', '#DDA0DD', '#F0E68C'
    ]
};

// Función para cargar datos
async function loadData() {
    try {
        const response = await fetch('data.json');
        data = await response.json();
        console.log('Datos cargados:', data.length, 'productos');
        initializeDashboard();
    } catch (error) {
        console.error('Error al cargar datos:', error);
        // Usar datos de ejemplo si no se puede cargar el JSON
        data = generateSampleData();
        initializeDashboard();
    }
}

// Función para generar datos de ejemplo
function generateSampleData() {
    const sabores = ['Vainilla', 'Chocolate', 'Fresa', 'Menta', 'Arándano', 'Caramelo', 'Nuez', 'Café', 'Limón', 'Mango'];
    const categorias = ['Helado', 'Sorbete', 'Yogur helado', 'Paleta', 'Cono'];
    
    const sampleData = [];
    for (let i = 0; i < 50; i++) {
        const sabor = sabores[Math.floor(Math.random() * sabores.length)];
        const categoria = categorias[Math.floor(Math.random() * categorias.length)];
        const cantidad = Math.floor(Math.random() * 280) + 20;
        const precio = parseFloat((Math.random() * 10 + 2).toFixed(2));
        const ventas = Math.floor(Math.random() * 770) + 30;
        const stockMinimo = Math.floor(Math.random() * 85) + 15;
        
        sampleData.push({
            id: i + 1,
            sabor: sabor,
            categoria: categoria,
            cantidad: cantidad,
            precio: precio,
            ventas: ventas,
            stock_minimo: stockMinimo,
            valor_total: parseFloat((cantidad * precio).toFixed(2)),
            estado_stock: cantidad < stockMinimo ? 'Bajo' : cantidad < stockMinimo * 1.5 ? 'Normal' : 'Alto'
        });
    }
    
    return sampleData;
}

// Función para inicializar el dashboard
function initializeDashboard() {
    updateMetrics();
    createCharts();
    populateTable();
    setupEventListeners();
}

// Función para actualizar métricas
function updateMetrics() {
    const totalProducts = data.length;
    const totalValue = data.reduce((sum, item) => sum + (item.valor_total || 0), 0);
    const totalStock = data.reduce((sum, item) => sum + (item.cantidad || 0), 0);
    const totalSales = data.reduce((sum, item) => sum + (item.ventas || 0), 0);

    document.getElementById('total-products').textContent = totalProducts;
    document.getElementById('total-value').textContent = `$${totalValue.toLocaleString('es-ES', {minimumFractionDigits: 2})}`;
    document.getElementById('total-stock').textContent = totalStock.toLocaleString('es-ES');
    document.getElementById('total-sales').textContent = totalSales.toLocaleString('es-ES');
}

// Función para crear gráficos
function createCharts() {
    createSaborChart();
    createCategoriaChart();
    createPrecioVentasChart();
    createStockChart();
}

// Gráfico de distribución por sabor
function createSaborChart() {
    const ctx = document.getElementById('saborChart').getContext('2d');
    
    const saborData = {};
    data.forEach(item => {
        saborData[item.sabor] = (saborData[item.sabor] || 0) + 1;
    });

    charts.sabor = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(saborData),
            datasets: [{
                data: Object.values(saborData),
                backgroundColor: colors.colors.slice(0, Object.keys(saborData).length),
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        usePointStyle: true
                    }
                }
            }
        }
    });
}

// Gráfico de distribución por categoría
function createCategoriaChart() {
    const ctx = document.getElementById('categoriaChart').getContext('2d');
    
    const categoriaData = {};
    data.forEach(item => {
        categoriaData[item.categoria] = (categoriaData[item.categoria] || 0) + 1;
    });

    charts.categoria = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(categoriaData),
            datasets: [{
                label: 'Cantidad de Productos',
                data: Object.values(categoriaData),
                backgroundColor: colors.colors.slice(0, Object.keys(categoriaData).length),
                borderColor: colors.colors.slice(0, Object.keys(categoriaData).length),
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

// Gráfico de precios vs ventas
function createPrecioVentasChart() {
    const ctx = document.getElementById('precioVentasChart').getContext('2d');
    
    const chartData = data.map(item => ({
        x: item.precio,
        y: item.ventas,
        sabor: item.sabor
    }));

    charts.precioVentas = new Chart(ctx, {
        type: 'scatter',
        data: {
            datasets: [{
                label: 'Productos',
                data: chartData,
                backgroundColor: colors.primary,
                borderColor: colors.strawberry,
                borderWidth: 1,
                pointRadius: 6,
                pointHoverRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const point = context.raw;
                            return `${point.sabor}: $${point.x} - ${point.y} ventas`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: 'Precio ($)'
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: 'Ventas'
                    }
                }
            }
        }
    });
}

// Gráfico de stock vs stock mínimo
function createStockChart() {
    const ctx = document.getElementById('stockChart').getContext('2d');
    
    const labels = data.slice(0, 10).map(item => item.sabor);
    const stockActual = data.slice(0, 10).map(item => item.cantidad);
    const stockMinimo = data.slice(0, 10).map(item => item.stock_minimo);

    charts.stock = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Stock Actual',
                    data: stockActual,
                    backgroundColor: colors.secondary,
                    borderColor: colors.secondary,
                    borderWidth: 1
                },
                {
                    label: 'Stock Mínimo',
                    data: stockMinimo,
                    backgroundColor: colors.primary,
                    borderColor: colors.primary,
                    borderWidth: 1
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top'
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

// Función para poblar la tabla
function populateTable() {
    const tableBody = document.getElementById('tableBody');
    const filterCategory = document.getElementById('filterCategory');
    
    // Limpiar tabla
    tableBody.innerHTML = '';
    
    // Obtener categorías únicas para el filtro
    const categorias = [...new Set(data.map(item => item.categoria))];
    filterCategory.innerHTML = '<option value="">Todas las categorías</option>';
    categorias.forEach(categoria => {
        filterCategory.innerHTML += `<option value="${categoria}">${categoria}</option>`;
    });
    
    // Poblar tabla
    data.forEach(item => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${item.id}</td>
            <td>${item.sabor}</td>
            <td>${item.categoria}</td>
            <td>${item.cantidad}</td>
            <td>$${item.precio}</td>
            <td>${item.ventas}</td>
            <td>${item.stock_minimo}</td>
            <td><span class="status-badge status-${item.estado_stock.toLowerCase()}">${item.estado_stock}</span></td>
        `;
        tableBody.appendChild(row);
    });
}

// Función para configurar event listeners
function setupEventListeners() {
    const searchInput = document.getElementById('searchInput');
    const filterCategory = document.getElementById('filterCategory');
    
    searchInput.addEventListener('input', filterTable);
    filterCategory.addEventListener('change', filterTable);
}

// Función para filtrar la tabla
function filterTable() {
    const searchTerm = document.getElementById('searchInput').value.toLowerCase();
    const selectedCategory = document.getElementById('filterCategory').value;
    const tableBody = document.getElementById('tableBody');
    
    // Limpiar tabla
    tableBody.innerHTML = '';
    
    // Filtrar datos
    const filteredData = data.filter(item => {
        const matchesSearch = item.sabor.toLowerCase().includes(searchTerm) || 
                             item.categoria.toLowerCase().includes(searchTerm);
        const matchesCategory = !selectedCategory || item.categoria === selectedCategory;
        return matchesSearch && matchesCategory;
    });
    
    // Poblar tabla filtrada
    filteredData.forEach(item => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${item.id}</td>
            <td>${item.sabor}</td>
            <td>${item.categoria}</td>
            <td>${item.cantidad}</td>
            <td>$${item.precio}</td>
            <td>${item.ventas}</td>
            <td>${item.stock_minimo}</td>
            <td><span class="status-badge status-${item.estado_stock.toLowerCase()}">${item.estado_stock}</span></td>
        `;
        tableBody.appendChild(row);
    });
}

// Función para actualizar gráficos cuando se filtran datos
function updateCharts(filteredData = data) {
    // Actualizar gráfico de sabores
    const saborData = {};
    filteredData.forEach(item => {
        saborData[item.sabor] = (saborData[item.sabor] || 0) + 1;
    });
    
    if (charts.sabor) {
        charts.sabor.data.labels = Object.keys(saborData);
        charts.sabor.data.datasets[0].data = Object.values(saborData);
        charts.sabor.update();
    }
    
    // Actualizar gráfico de categorías
    const categoriaData = {};
    filteredData.forEach(item => {
        categoriaData[item.categoria] = (categoriaData[item.categoria] || 0) + 1;
    });
    
    if (charts.categoria) {
        charts.categoria.data.labels = Object.keys(categoriaData);
        charts.categoria.data.datasets[0].data = Object.values(categoriaData);
        charts.categoria.update();
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    console.log('🍦 Iniciando Dashboard de Montefredo...');
    loadData();
});

// Función para exportar datos
function exportData() {
    const csvContent = "data:text/csv;charset=utf-8," 
        + "ID,Sabor,Categoría,Cantidad,Precio,Ventas,Stock Mínimo,Estado\n"
        + data.map(item => 
            `${item.id},${item.sabor},${item.categoria},${item.cantidad},${item.precio},${item.ventas},${item.stock_minimo},${item.estado_stock}`
        ).join("\n");
    
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "montefredo_inventario.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}
