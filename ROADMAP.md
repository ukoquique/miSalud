# Roadmap del Proyecto

Este roadmap propone una ruta práctica para convertir el sandbox actual en una aplicación de consola que lea tus registros Markdown, evalúe tendencias y genere sugerencias diarias.

## Visión
Chequear a diario prácticas saludables, evaluar avances y situaciones de días anteriores, y generar nuevos inputs con sugerencias, decisiones y preguntas desde la aplicación en consola.

## Etapa 1: Fundamentos mínimos (CLI + Markdown)

1. Leer y parsear `src/logs/LOGS_SINTOMAS.md`
   - Extraer la última entrada diaria y, opcionalmente, las últimas 7 entradas.
   - Convertir los registros a una estructura de datos clara: fecha, congestión, capacidad física, recuperación, escala emocional, energía sutil, intervención, etc.

2. Implementar el dominio básico
   - Modelo `RegistroDiario` / `MetricasDiarias`
   - Clase/servicio `AnalizadorTendencias`
   - Clase/servicio `GeneradorRecomendaciones`

3. Generar salida en consola
   - Reporte del día: estado actual, métricas clave y situación relevante
   - Recomendaciones simples: ajustar intensidad, respirar mejor, revisar dieta, etc.
   - Preguntas para el operador: "¿Dormiste bien?", "¿Hiciste tu práctica de movilidad?"

4. Validación manual
   - Correr el CLI y comprobar que el parser y los datos coinciden con el Markdown.
   - Ajustar para casos de formato o entradas incompletas.

## Etapa 2: Primer prototipo simple

1. Mantenerlo sencillo
   - Leer el Markdown, extraer datos y generar recomendaciones desde la consola.
   - No es necesario un diseño complejo al principio.

2. Reglas básicas y lógica de salud
   - Reglas de tendencia para flexiones, cuadras, escala emocional y congestión nasal.
   - Reglas de seguridad: si la obstrucción sube y la energía baja, disparar un aviso.
   - Reglas de sugerencias: si la recuperación es mala, recomendar descanso o adaptación.

3. Validación rápida
   - Probar con entradas reales de `LOGS_SINTOMAS.md`.
   - Ajustar antes de intentar escalar.

## Etapa 3: Mejoras prácticas

1. Añadir recomendaciones útiles
   - "Hoy te sugiero una caminata suave".
   - "Mantén la hidratación si la respiración está seca".

2. Añadir preguntas simples
   - "¿Dormiste bien?"
   - "¿Quieres ajustar la intensidad de hoy?"

3. Incluir contexto semanal solo si es fácil
   - Tendencias de hasta 7 días.
   - Comparar un par de métricas clave.

## Etapa 4: Opcional para el futuro

1. Escalar con orden
   - Si funciona el prototipo, entonces sí pensar en separar adaptadores o en una UI.
   - Por ahora, el foco es el CLI y los datos de cada día.

2. Documentación de soporte
   - Usar `README.md`, `docs/DIETA_NUTRICION.md` y `export/SYNTHESIS_REPORT_TEMPLATE.md` como respaldo.
   - No es obligatorio para el primer prototipo.

## Prioridades iniciales

1. Parser y extractor de registros Markdown
2. Lógica simple de recomendaciones
3. Consola que muestre estado y sugerencias
4. Validación sobre datos reales de `LOGS_SINTOMAS.md`

## Nota final
Este roadmap ahora sigue una ruta clara: primero un prototipo simple en consola, luego solo si vale la pena escalar, agregar estructura adicional. Todo lo demás son apoyos opcionales.

## Próximo Paso Sugerido para el Desarrollo
Si estás listo para empezar a picar código, el orden de construcción más limpio para no arrastrar errores es de adentro hacia afuera:

1. **Fase 1:** Definir las estructuras de datos puras en el Core (`MetricasDiarias` y `Recomendaciones`). Sin base de datos, sin lectura de archivos; solo los tipos de datos.
2. **Fase 2:** Escribir las funciones del motor de recomendaciones inyectando datos fijos (mokeados) para validar que la lógica matemática y cualitativa devuelva los strings correctos.
3. **Fase 3:** Construir el adaptador de lectura de archivos Markdown (el parser).
