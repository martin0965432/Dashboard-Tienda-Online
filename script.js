// Función para leer el CSV
async function cargarDatos() {
  const response = await fetch("ventas_faker.csv");
  const data = await response.text();

  const filas = data.split("\n").slice(1); // quitamos encabezados
  let ventasPorMes = {};
  let clientesNuevos = {};
  let categorias = {};

  filas.forEach(fila => {
    if (!fila) return;
    const [fecha, categoria, venta, clienteNuevo] = fila.split(",");

    const mes = new Date(fecha).toLocaleString("es-MX", { month: "long" });

    // Ventas mensuales
    ventasPorMes[mes] = (ventasPorMes[mes] || 0) + parseFloat(venta);

    // Clientes nuevos
    if (clienteNuevo === "1") {
      clientesNuevos[mes] = (clientesNuevos[mes] || 0) + 1;
    }

    // Categorías
    categorias[categoria] = (categorias[categoria] || 0) + parseFloat(venta);
  });

  return { ventasPorMes, clientesNuevos, categorias };
}

async function generarGraficas() {
  const { ventasPorMes, clientesNuevos, categorias } = await cargarDatos();

  // 1. Ventas mensuales
  new Chart(document.getElementById("ventasMensuales"), {
    type: "line",
    data: {
      labels: Object.keys(ventasPorMes),
      datasets: [{
        label: "Ventas ($MXN)",
        data: Object.values(ventasPorMes),
        borderColor: "blue",
        backgroundColor: "lightblue",
        fill: true
      }]
    }
  });

  // 2. Clientes nuevos
  new Chart(document.getElementById("clientesNuevos"), {
    type: "bar",
    data: {
      labels: Object.keys(clientesNuevos),
      datasets: [{
        label: "Clientes Nuevos",
        data: Object.values(clientesNuevos),
        backgroundColor: "orange"
      }]
    }
  });

  // 3. Categorías
  new Chart(document.getElementById("categorias"), {
    type: "pie",
    data: {
      labels: Object.keys(categorias),
      datasets: [{
        label: "Ventas por Categoría",
        data: Object.values(categorias),
        backgroundColor: ["red", "blue", "green", "purple", "orange"]
      }]
    }
  });
}

generarGraficas();
