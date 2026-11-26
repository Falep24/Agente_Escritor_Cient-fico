# Resumen Técnico del Proyecto (`datos_proyecto.md`)

**Título:** Estimación temprana de la incidencia semanal de dengue mediante un modelo predictivo CNN-1D multivariado para la vigilancia epidemiológica en la región Piura frente al Fenómeno El Niño  
**Equipo:** Borromeo Quispe Allimson Jullisa, Lozano Villalobos Alex Jhoan, Pacheco Antón Fátima De los Angeles, Fabrizzio Alejandro Pauca Muñoz  
**Docente:** Ciro Rodríguez Rodríguez  
**Institución:** Universidad Nacional Federico Villarreal — Facultad de Ingeniería Electrónica e Informática (Escuela Profesional de Ingeniería Informática), Lima, Perú (2026)  
**Fuentes de extracción:** Artículo científico del proyecto (`Articulo_Cientifico_Dengue_Piura_CNN1D.docx` / PDF) y cuaderno de modelado [`notebooks/casos_dengue_piura_CNN_1D.ipynb`](notebooks/casos_dengue_piura_CNN_1D.ipynb).

---

## 1. Objetivo

### Objetivo General
Desarrollar y evaluar un modelo predictivo basado en una **Red Neuronal Convolucional Unidimensional (CNN-1D) causal multivariada** para la estimación temprana de la incidencia semanal de casos confirmados de dengue en la región Piura durante el periodo **2000–2025**, integrando variables epidemiológicas, meteorológicas locales e indicadores oceánicos del Fenómeno El Niño.

### Objetivos Específicos
* **OE1 (Integración y alineación epidemiológica):** Consolidar un conjunto de datos maestro semanal continuo y sin nulos (`df_final.csv`) para Piura (2000–2025) integrando MINSA, Open-Meteo y NOAA bajo el calendario de semanas epidemiológicas (domingo a sábado), preservando las semanas 53.
* **OE2 (Ingeniería de características y prevención de fuga de datos):** Implementar codificación cíclica estacional (`seno`/`coseno`), transformación logarítmica (`log1p`), componente autorregresivo y escalado estándar ajustado exclusivamente en entrenamiento antes de construir los tensores 3D.
* **OE3 (Diseño y optimización de la CNN-1D):** Diseñar y ajustar una CNN-1D causal con regularización `L2` y reducción adaptativa de tasa de aprendizaje, cuantificando su mejora respecto a una CNN-1D inicial con `MaxPooling1D` y `Dropout`.
* **OE4 (Evaluación empírica en escala real):** Evaluar el desempeño sobre el bloque inédito 2020–2025 mediante **MAE**, **RMSE** y **$R^2$** en escala original de casos, contrastando frente a una línea base de persistencia ($\hat{y}_t = y_{t-1}$).

---

## 2. Arquitectura y Metodología Aplicada

### Enfoque y Diseño
* **Enfoque:** Cuantitativo, de tipo aplicado y nivel explicativo-predictivo.
* **Diseño:** No experimental, longitudinal retrospectivo y computacional (serie temporal semanal de 26 años).

### Pipeline ETL y Preprocesamiento (Fases 1 y 2)
1. **Integración de tres fuentes oficiales** alineadas por `(ano, semana)` en calendario epidemiológico MINSA/OPS (domingo a sábado, asignando el año y número de semana según el miércoles central de cada semana):
   * **MINSA (PNDA):** Filtrado `departamento == 'PIURA'` y `tipo_dx == 'C'`; unión externa (`how='outer'`) sobre el calendario base de 52 semanas para conservar las semanas 53 registradas (21 casos en 2008, 2009, 2014 y 2025); semanas sin reporte imputadas con `0`.
   * **Open-Meteo Archive API (ERA5):** Descarga diaria en la Estación Miraflores de la UNP (`-5.1783, -80.6169`), agregada semanalmente (`Precipitacion` sumada; `Temp_Max` y `Temp_Min` promediadas).
   * **NOAA CPC (`wksst9120.for`):** Parseo mediante expresión regular del archivo Fortran de ancho fijo para la región **Niño 1+2** (`0–10°S, 90°W–80°W`), extrayendo `TSM_Nino12` y `Anomalia_Nino12`.
   * **Imputación ambiental:** `ffill().bfill()` exclusivamente para eventuales lecturas climáticas/satelitales puntuales ausentes (`0` valores nulos finales).
2. **Ingeniería de características (8 variables predictoras):**
   * Estacionalidad cíclica: `semana_sin = sin(2π · semana / 52.18)` y `semana_cos = cos(2π · semana / 52.18)`.
   * Estabilización del target: `Casos_Log = np.log1p(Casos_Confirmados)` (comprime el rango `[0, 8149]` a `[0.00, 9.01]` y reduce la asimetría de `7.57` a `0.59`).
   * Separación del objetivo: `Target_Log = Casos_Log` (variable objetivo en escala `log1p` pura, evitando que el escalador sobrescriba las etiquetas).
   * Vector de entrada (`FEATURES`, 8 columnas): `['Casos_Log', 'Precipitacion', 'Temp_Max', 'Temp_Min', 'TSM_Nino12', 'Anomalia_Nino12', 'semana_sin', 'semana_cos']`.
3. **Partición cronológica sin fuga de datos (*data leakage*) y tensores 3D:**
   * Corte cronológico **80/20** previo al escalado: `df_train` (`1,084` filas, índices `0–1083`) y `df_test` (`276` filas, índices `1080–1355`, incluyendo las últimas 4 filas de `df_train` únicamente como contexto de arranque de `X_test[0]`).
   * `StandardScaler` ajustado **exclusivamente** con `fit_transform` sobre `df_train[FEATURES]` y aplicado con `transform` sobre `df_test[FEATURES]`.
   * Ventana deslizante (`transformar_a_tensor_3d`) con `VENTANA_TIEMPO = 4` semanas (horizonte de predicción $h = 1$ semana):
     * `X_train`: `(1080, 4, 8)` | `y_train`: `(1080,)`
     * `X_test`: `(272, 4, 8)` | `y_test`: `(272,)`

### Arquitectura de la Red CNN-1D Causal Ajustada (Fase 3)
* **Reproducibilidad:** `tf.keras.utils.set_random_seed(13)`.
* **Tipo de modelo:** `tf.keras.models.Sequential` (sin `MaxPooling1D` para preservar la señal de la semana $t-1$ y sin `Dropout` antes de la salida lineal para evitar sesgo al retransformar con `expm1`).

| Capa (Tipo) | Configuración | Forma de salida | Parámetros |
| :--- | :--- | :---: | :---: |
| `Input` | Ventana `4 × 8` | `(None, 4, 8)` | `0` |
| `conv1d` (`Conv1D`) | `filters=32`, `kernel_size=2`, `padding='causal'`, `activation='relu'`, `kernel_regularizer=l2(1e-3)` | `(None, 4, 32)` | `544` |
| `conv1d_1` (`Conv1D`) | `filters=16`, `kernel_size=2`, `padding='causal'`, `activation='relu'`, `kernel_regularizer=l2(1e-3)` | `(None, 4, 16)` | `1,040` |
| `flatten` (`Flatten`) | Aplanamiento 1D | `(None, 64)` | `0` |
| `dense` (`Dense`) | `32` neuronas, `activation='relu'`, `kernel_regularizer=l2(1e-3)` | `(None, 32)` | `2,080` |
| `dense_1` (`Dense`) | `1` neurona, `activation='linear'` (`Target_Log`) | `(None, 1)` | `33` |
| **Total** | **100 % entrenables (14.44 KB)** | — | **3,697** |

### Configuración de Entrenamiento y Evaluación (Fases 3 y 4)
* **Compilación:** Optimizador `Adam(learning_rate=0.001)`, pérdida `mse`, métrica `mae`.
* **Entrenamiento:** `epochs=150`, `batch_size=32`, `validation_split=0.1` (retiene el brote del Niño Costero 2017 dentro del 90 % de entrenamiento efectivo).
* **Callbacks:**
  * `EarlyStopping(monitor='val_loss', patience=20, restore_best_weights=True)`
  * `ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=7, min_lr=1e-5)`
* **Retransformación a escala real:** `y_pred_casos = np.clip(np.expm1(y_pred_log), 0, None)` y `y_test_casos = np.expm1(y_test)`.

---

## 3. Tamaño del Dataset

### Volumen por Etapa del Pipeline
| Etapa / Archivo | Filas | Columnas | Descripción |
| :--- | :---: | :---: | :--- |
| Base cruda nacional MINSA (`Datasets_PNDA/datos_abiertos_vigilancia_dengue_2000_2025_0.csv`) | `1,065,274` | `15` | Registros individuales nacionales (2000–2025; ~117.9 MB) |
| Filtrado Piura confirmados (`tipo_dx == 'C'`) | `217,048` | `15` | 20.4 % del histórico nacional |
| Serie semanal de dengue (`Datasets/casos_dengue_piura_2000_2025_semanal.csv`) | `1,356` | `3` | Semanas epidemiológicas 2000-SE01 a 2025-SE53 (incluye 4 semanas 53 con 21 casos) |
| Serie semanal climática (`Datasets/clima_piura_2000_2025_semanal.csv`) | `1,357` | `5` | Agregación semanal de `9,497` días descargados de Open-Meteo |
| Serie semanal oceánica (`Datasets/temperatura_superficial_mar_piura_2000_2025_semanal.csv`) | `1,357` | `4` | Filtrado 2000–2025 sobre `2,359` registros semanales NOAA (1981–2026) |
| **Dataset maestro integrado (`Datasets/df_final.csv` / `data/df_final.csv`)** | **`1,356`** | **`8`** | **0 valores nulos; 217,048 casos totales; 331 semanas con 0 casos (24.4 %)** |

### Particiones Temporales del Modelado (`VENTANA_TIEMPO = 4`)
| Subconjunto | Periodo (Año-SE) | Muestras (`n`) | Media casos/sem. | DE | Mediana | Máximo semanal |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Entrenamiento efectivo (90 % `X_train`) | `2000-SE05` a `2018-SE37` | `972` | `90.77` | `385.69` | `5.0` | `5,436` (2017) |
| Validación interna (10 % `X_train`) | `2018-SE38` a `2020-SE41` | `108` | `1.81` | `2.14` | `1.0` | `11` |
| Conjunto de prueba (`X_test`) | `2020-SE42` a `2025-SE53` | `272` | `472.88` | `1,109.03` | `74.5` | `8,149` (2023) |

### Estadísticos Descriptivos Clave (`df_final.csv`, $N = 1,356$)
* **`Casos_Confirmados`:** media = `160.06`, DE = `614.61`, mediana = `8.00`, mín. = `0`, máx. = `8,149`, asimetría = `7.57`.
* **`Casos_Log` (`log1p`):** media = `2.51`, DE = `2.21`, mediana = `2.20`, mín. = `0.00`, máx. = `9.01`, asimetría = `0.59`.
* **Correlaciones contemporáneas con `Casos_Log` (Pearson):** `TSM_Nino12` (`r = .348`), `Anomalia_Nino12` (`r = .336`), `Temp_Min` (`r = .254`), `Temp_Max` (`r = .218`), `Precipitacion` (`r = .166`).
* **Picos anuales principales en Piura:** 2015 (`17,377`), 2017 (`42,475`), 2023 (`79,273`), 2024 (`32,245`) frente a años interepidémicos como 2019 (`66`) y 2020 (`111`).

---

## 4. Herramientas y Versiones Exactas

### Entorno de Ejecución Verificado (Entorno Local del Proyecto)
| Herramienta / Librería | Versión exacta instalada | Versión mínima en `requirements.txt` | Rol en el proyecto |
| :--- | :---: | :---: | :--- |
| **Python** | `3.11.9` | — | Lenguaje base de ETL y modelado |
| **TensorFlow** | `2.21.0` | `>=2.15.0` | Motor de Deep Learning |
| **Keras** | `3.15.1` | *(integrado con TensorFlow)* | Definición y entrenamiento de la CNN-1D |
| **pandas** | `3.0.2` | `>=2.0.0` | Procesamiento tabular y merges semanales |
| **NumPy** | `1.26.4` | `>=1.24.0` | Transformaciones matemáticas y tensores 3D |
| **scikit-learn** | `1.8.0` | `>=1.3.0` | `StandardScaler` y métricas (`MAE`, `RMSE`, `R²`) |
| **Matplotlib** | `3.11.0` | `>=3.7.0` | Gráficas de distribución, curvas de aprendizaje y evaluación |
| **requests** | `2.32.3` | `>=2.31.0` | Consumo de API Open-Meteo y archivo NOAA |
| **ipykernel** | `7.4.0` | `>=6.25.0` | Kernel de ejecución de cuadernos Jupyter (VS Code / Colab) |
| **Biblioteca estándar Python** | `pathlib`, `re` (`3.11.9`) | — | Rutas portables y parseo regex de archivo Fortran |

* **Plataformas compatibles:** Visual Studio Code (entorno local Windows) y Google Colab (celda de carga directa de `df_final.csv`).
* **Control de versiones y reproducibilidad:** Git / GitHub (`https://github.com/Falep24/PROYECTO-IA.git`) con `.gitignore`, `requirements.txt` y `README.md`.

---

## 5. Métricas Reales Obtenidas

### Convergencia en Entrenamiento (Escala `log1p`)
* **Reducción adaptativa de tasa de aprendizaje (`ReduceLROnPlateau`):** época `22` (`0.0005`) y época `29` (`0.00025`).
* **Parada temprana (`EarlyStopping`):** detenido en la **época 35**, restaurando los pesos óptimos de la **época 15**.
* **Métricas en la mejor época (época 15, escala `log1p`):**
  * `loss` (MSE entrenamiento): **`0.3750`**
  * `val_loss` (MSE validación): **`0.5399`**
  * `val_mae` (MAE validación): **`0.5621`**

### Desempeño en Conjunto de Prueba (`2020-SE42` a `2025-SE53`, $n = 272$ semanas, Escala Real de Casos)
| Modelo evaluado | Configuración principal | MAE (casos) | RMSE (casos) | $R^2$ |
| :--- | :--- | :---: | :---: | :---: |
| **CNN-1D Inicial (prototipo)** | `W = 8`, `MaxPooling1D`, `Dropout(0.2)`, `val_split = 0.2`, `patience = 5` | `209.16` | `666.52` | `0.6378` |
| **CNN-1D Causal Ajustada** | `W = 4`, `2×Conv1D causal`, `L2(1e-3)`, `val_split = 0.1`, `ReduceLROnPlateau`, `seed = 13` | **`119.49`** | **`343.50`** | **`0.9037`** |
| **Baseline de Persistencia (Naive)** | Predicción directa $\hat{y}_t = y_{t-1}$ | `97.21` | `297.23` | `0.9279` |

* **Mejora de la CNN-1D Causal Ajustada frente a la CNN-1D Inicial:** **-42.9 % en MAE** (`-89.67` casos/sem.), **-48.5 % en RMSE** (`-323.02` casos/sem.) y **+0.2659 en $R^2$**.
* **Interpretación cuantitativa:** La razón `RMSE / MAE = 2.87` evidencia que el error residual se concentra en las semanas pico extremas del brote histórico de 2023 (`8,149` casos/semana), mientras que el modelo explica el **90.37 % de la variabilidad real** de la curva epidemiológica.

---

## 6. Limitaciones Encontradas

1. **Partición fija 80/20 y horizonte de una semana ($h = 1$):** La evaluación se realizó sobre un corte cronológico único en horizonte de una semana, donde la fuerte autocorrelación hace muy competitivo al *baseline* de persistencia (`MAE = 97.21`). Queda pendiente implementar validación de origen rodante (*walk-forward* anual) y horizontes multipaso ($h = 2, 4, 6$ semanas) para medir el aporte anticipatorio de las covariables climáticas y oceánicas.
2. **Desplazamiento de distribución (*distribution shift*) y techo epidémico inédito:** El conjunto de prueba presenta una media semanal más de cinco veces superior a la de entrenamiento (`472.88` vs. `90.77` casos/semana) y un pico máximo (`8,149` casos en 2023) un 50 % superior al máximo visto en entrenamiento (`5,436` en 2017). Además, la retransformación exponencial (`expm1`) desde escala logarítmica tiende a subestimar parcialmente los picos extremos.
3. **Ausencia de covariables complementarias:** No se incorporaron humedad relativa, densidad poblacional, acceso a agua potable/saneamiento, intervenciones de control vectorial ni cocirculación de serotipos virales (`DENV-1`/`DENV-2`), factores que también modulan la intensidad epidémica.
4. **Falta de comparativa multialgoritmo y explicabilidad (XAI):** Aunque se contrastó contra la CNN-1D inicial y el *baseline* de persistencia, queda como trabajo futuro comparar la CNN-1D en igualdad de ventanas contra algoritmos tabulares de ensamble (**Random Forest**, **XGBoost**) y arquitecturas secuenciales (**LSTM**, **TCN**), así como aplicar **SHAP** sobre el tensor 3D para auditar la contribución específica de cada variable y rezago temporal.
