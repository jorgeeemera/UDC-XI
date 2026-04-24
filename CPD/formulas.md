## 🔹 Resumen ultra-corto de las fórmulas y su origen

### 1️⃣ Carga TI (P_TI)
- **Fórmula:** `P_TI = Σ P_equipos_TI`
- **Origen:** definición estándar de carga TI en un CPD.
- **Idea clave:** suma de servidores, red y almacenamiento.
- **Frase defendible:**  
  > “La carga TI es la suma de los consumos de los equipos que dan servicio.”

---

### 2️⃣ SAI + PDUs (P_SAI+PDU)
- **Fórmula:** `P_SAI+PDU = 0,09 · P_TI`
- **Origen:** eficiencia típica de SAIs (95–97 %) + pérdidas de distribución eléctrica.
- **Idea clave:** pérdidas eléctricas inevitables.
- **Frase defendible:**  
  > “Se estima por la eficiencia típica de las SAIs y las pérdidas en PDUs.”

---

### 3️⃣ Refrigeración (P_REF)
- **Fórmula:** `P_REF = 0,23 · P_TI`
- **Origen:** toda la potencia TI se transforma en calor que debe evacuarse.
- **Idea clave:** InRow + contención ⇒ 20–30 %.
- **Frase defendible:**  
  > “La refrigeración se expresa como un porcentaje de la carga TI.”

---

### 4️⃣ Control y monitorización (P_CTRL)
- **Fórmula:** `P_CTRL = 0,02 · P_TI`
- **Origen:** consumo real bajo de sensores, cámaras y monitorización.
- **Idea clave:** no omitirlo (penaliza).
- **Frase defendible:**  
  > “El sistema de control supone aproximadamente un 1–3 % de la carga TI.”

---

### 5️⃣ Consumo global del CPD (P_GLOBAL)
- **Fórmula:**  
  `P_GLOBAL = P_TI + P_SAI+PDU + P_REF + P_CTRL`
- **Origen:** definición formal del consumo total del CPD.
- **Frase defendible:**  
  > “Es todo lo que entra por la acometida eléctrica.”

---

### 6️⃣ PUE (Power Usage Effectiveness)
- **Fórmula:** `PUE = P_GLOBAL / P_TI`
- **Origen:** estándar oficial definido por *The Green Grid*.
- **Idea clave:** eficiencia energética del CPD.
- **Frase defendible:**  
  > “Indica cuánta energía total se necesita por cada kW de carga TI.”

---

### 7️⃣ DCiE (Data Center infrastructure Efficiency)
- **Fórmula:** `DCiE = P_TI / P_GLOBAL = 1 / PUE`
- **Origen:** inversa del PUE (*The Green Grid*).
- **Idea clave:** porcentaje de energía útil.
- **Frase defendible:**  
  > “Expresa qué porcentaje del consumo total se dedica a la carga TI.”

---

### 8️⃣ Regla clave (evita penalización)
- **La refrigeración NO se alimenta desde la SAI.**
- **Motivo:** evita sobredimensionar baterías y falsear PUE/DCiE.

---

### 🧠 Resumen en una línea
> “Se suma la carga TI y los consumos auxiliares para obtener el consumo global del CPD, y con él se calculan PUE y DCiE según el estándar The Green Grid.”
