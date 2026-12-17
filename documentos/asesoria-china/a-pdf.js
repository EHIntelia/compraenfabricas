// Convierte la cotización HTML a documento imprimible (6 hojas verticales, formato celular).
// Uso: node a-pdf.js [entrada.html] [salida.pdf]   (requiere playwright)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const entrada = process.argv[2] || path.join(__dirname, 'cotizacion-asesoria.html');
  const salida = process.argv[3] || path.join(__dirname, 'Cotizacion_Asesoria_Importacion_China_Compra_en_Fabricas.pdf');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(entrada));
  await p.pdf({ path: salida, preferCSSPageSize: true, printBackground: true });
  await b.close();
  console.log('Listo:', salida);
})();
