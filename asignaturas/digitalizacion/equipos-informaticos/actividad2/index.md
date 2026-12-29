---
layout: default
title: Actividad 2. Del bit al terabyte
description: Representación digital de la información (bits, bytes, binario de 8 bits), capacidad real de almacenamiento (GB vs GiB) y velocidades de descarga (Mbps vs MB/s) con LibreOffice Calc.
---

# 🔢 Actividad 2 – Del bit al terabyte: almacenamiento y velocidades reales

> [📊 **Presentación visual de hardware**](../../../../presentaciones/hardware/) · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

¿Por qué un SSD de **1 TB** solo muestra unos **931 GB** en el sistema operativo? ¿Por qué con una fibra de **600 Mbps** una descarga nunca baja a 600 MB/s? En esta práctica conectarás el hardware del tema con cómo representa y mide el ordenador los datos usando **LibreOffice Calc**.

---

## Mini-apuntes visuales

### 1. Bits, bytes y sistema binario (8 bits)

Un ordenador solo entiende dos estados eléctricos: **0** (apagado) y **1** (encendido). Cada uno es un **bit** (`b`). Un grupo de **8 bits** forma un **byte** (`B`), que permite representar **256 combinaciones** (`0` a `255`), suficientes para un carácter ASCII o un canal de color RGB (rojo, verde o azul).

| Posición (peso) | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | Decimal |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ejemplo: `01000001`** (letra `A`) | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `64 + 1 = 65` |

### 2. Unidades de almacenamiento: `GB` (decimal) vs `GiB` (binario)

- **Los fabricantes de discos** usan potencias de **1.000** (Sistema Internacional, SI): `1 TB = 1.000 GB = 1.000.000.000.000 bytes`.
- **Los sistemas operativos** (como Windows y algunas herramientas) suelen contar en potencias de **1.024** (unidades binarias IEC): `1 GiB = 1.024 MiB = 1.073.741.824 bytes`.
- Por eso un SSD anunciado de **1 TB** (`1.000.000.000.000 B`) equivale a:
  $$\frac{1.000.000.000.000}{1.024^3} \approx \mathbf{931{,}3\text{ GiB}}$$
  *(No te han «quitado» espacio: es la misma cantidad de bytes medida en otra unidad).*

### 3. Velocidades: `Mbps` vs `MB/s` (la regla del `÷ 8`)

- Las compañías de Internet y los puertos de red se expresan en **bits por segundo** (`Mbps`, `Gbps`, con **`b` minúscula**).
- Los tamaños de archivo y la velocidad de los SSD se expresan en **bytes por segundo** (`MB/s`, `GB/s`, con **`B` mayúscula**).
- Como `1 byte = 8 bits`:
  $$\text{Velocidad en MB/s} = \frac{\text{Velocidad en Mbps}}{8}$$
  $$\text{Tiempo estimado (s)} = \frac{\text{Tamaño del archivo (MB)}}{\text{Velocidad real (MB/s)}}$$

---

## Paso a paso en LibreOffice Calc

Crea una hoja de cálculo llamada **`unidades_digitales_tuapellido.ods`** con **3 hojas** (*pestañas* abajo). Usa **fórmulas** en todas las celdas de resultado (no escribas los números calculados a mano).

### Hoja 1 · `Binario_y_codificacion`

1. Crea una tabla de **8 bits** con los pesos **`128, 64, 32, 16, 8, 4, 2, 1`** en la primera fila.
2. En 4 filas distintas, escribe los siguientes números binarios (un bit por celda) y calcula su **valor decimal con una fórmula** (`SUMAPRODUCTO` o suma de multiplicaciones):
   - `01001000` (letra `H` en ASCII)
   - `01001001` (letra `I` en ASCII)
   - `11111111` (máximo de 1 byte — brillo máximo de un canal RGB)
   - Tu edad o número de lista convertido a binario de 8 bits.
3. Añade debajo un pequeño cálculo con fórmula del **tamaño sin comprimir (en bytes y en MB)** de una imagen Full HD (`1920 × 1080` píxeles) si cada píxel ocupa **3 bytes** (RGB: 1 byte rojo + 1 verde + 1 azul).

### Hoja 2 · `Almacenamiento`

Construye una tabla con estas 4 unidades del simulador de hardware:

| Unidad | Capacidad anunciada (TB) | Capacidad anunciada (GB) | Capacidad exacta (bytes) | Capacidad real aprox. (GiB) | «Diferencia» aparente (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| SSD 500 GB | `0,5` | *(fórmula)* | *(fórmula)* | *(fórmula)* | *(fórmula)* |
| SSD 1 TB | `1` | *(fórmula)* | *(fórmula)* | *(fórmula)* | *(fórmula)* |
| SSD 2 TB | `2` | *(fórmula)* | *(fórmula)* | *(fórmula)* | *(fórmula)* |
| HDD 4 TB | `4` | *(fórmula)* | *(fórmula)* | *(fórmula)* | *(fórmula)* |

- Usa `1.000` para convertir TB → GB → bytes y `1024^3` para pasar bytes → GiB.
- Añade una **frase de respuesta** explicando con tus palabras por qué un disco de 4 TB parece tener menos capacidad que la de la caja (y cuál es el porcentaje aparente).

### Hoja 3 · `Velocidades_y_descargas`

Crea una tabla con estas conexiones:

- Fibra doméstica básica: **`300 Mbps`**
- Fibra doméstica estándar: **`600 Mbps`**
- Fibra doméstica 1 Gbps / Ethernet 1 Gbps: **`1.000 Mbps`**
- Red Ethernet rápida 2,5 Gbps: **`2.500 Mbps`**

Calcula con fórmulas para cada conexión:
1. **Velocidad teórica en `MB/s`** (`Mbps / 8`).
2. **Tiempo de descarga (en segundos y en minutos)** de:
   - Una imagen ISO de **LliureX** (`4 GB` = `4.000 MB`).
   - Un vídeo de clase en alta calidad (`8 GB` = `8.000 MB`).
   - Un videojuego moderno (`80 GB` = `80.000 MB`).
3. Inserta un **gráfico de barras** comparando la velocidad en `MB/s` de las cuatro conexiones y añade **2 frases finales**: ¿por qué una descarga real suele tardar algo más que el tiempo teórico?

---

## 📤 Entrega en Aules

Entrega **`unidades_digitales_tuapellido.ods`** (y su exportación en **`unidades_digitales_tuapellido.pdf`**) en la tarea de Aules.

> **Trabajo individual:** puedes usar los mini-apuntes de esta página. Se evaluará que **todas las celdas de resultado contengan fórmulas reales**, no solo los valores.
{: .alert-warning}

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Binario y codificación en 8 bits** (máx. 3 puntos) | **0 puntos:** No realiza la hoja 1 o no incluye conversiones válidas. | **1 punto:** Convierte algún binario sin usar fórmulas o con errores importantes. | **2 puntos:** Realiza las conversiones y el tamaño de la imagen, con algún error menor en fórmulas o unidades. | **3 puntos:** Todas las conversiones binarias y el cálculo de la imagen Full HD son exactos y están hechos con fórmulas de Calc. |
| **Capacidad real de discos (GB vs GiB)** (máx. 3 puntos) | **0 puntos:** No realiza la hoja 2 o faltan la mayoría de cálculos. | **1 punto:** Calcula alguna capacidad sin diferenciar potencias de 1.000 y 1.024 o sin fórmulas. | **2 puntos:** Tabla correcta en GB/GiB, pero falta el porcentaje o la explicación es incompleta. | **3 puntos:** Tabla completa con fórmulas exactas (TB, GB, bytes, GiB y %) y explicación clara con sus palabras. |
| **Velocidades y tiempos de descarga** (máx. 2 puntos) | **0 puntos:** No realiza la hoja 3 o confunde sistemáticamente bits y bytes. | **0,5 puntos:** Convierte alguna velocidad pero falla en los tiempos de descarga o no usa fórmulas. | **1 punto:** Cálculos correctos en su mayoría, aunque falta el gráfico o la reflexión final. | **2 puntos:** Conversiones `Mbps → MB/s` y tiempos exactos con fórmulas, gráfico claro y reflexión sobre límites reales de red. |
| **Presentación, formato y entrega** (máx. 2 puntos) | **0 puntos:** No entrega archivos utilizables. | **0,5 puntos:** Hojas desordenadas o falta el archivo PDF. | **1 punto:** Libro legible y con ambas entregas, aunque formato o encabezados mejorables. | **2 puntos:** Entrega limpia en `.ods` y `.pdf`, hojas bien nombradas, unidades claras y formato profesional. |
| **Entrega en plazo** (máx. 0 puntos) | **-2 puntos:** No entrega o entrega con retraso grave injustificado. | **-1,5 puntos:** Entrega con retraso importante. | **-1 punto:** Entrega con pequeño retraso. | **0 puntos:** Entrega dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **1.1:** Diseñar ordenadores personales tomando decisiones razonadas sobre la base de sus requisitos, así como la sostenibilidad y el consumo responsable.
- **5.4:** Resolver problemas técnicos sencillos analizando componentes y funciones de los dispositivos digitales, evaluando las soluciones de manera crítica y reformulando el procedimiento utilizado en caso necesario.
