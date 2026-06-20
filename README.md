# Sandbox Salud - Enrique (Fase de Pruebas)

## Descripción del Proyecto

Este repositorio local `Sandbox_Salud_Enrique` funciona como un entorno de desarrollo (sandbox) para depurar un error crónico en el sistema operativo biológico del usuario. El objetivo técnico es validar metodologías, lógicas de control y APIs de terapeutas alternativos mediante pruebas sistemáticas y registro de datos.

## Objetivo Principal

Identificar y corregir el "bug" de salud actual mediante un enfoque de caja negra, evaluando intervenciones terapéuticas exclusivamente por sus resultados medibles.

## El Bug a Depurar

- **Síntoma Principal:** Resfrío crónico / Congestión nasal recurrente
- **Síntoma Secundario:** Capacidad física reducida en tren superior y resistencia cardiovascular ligera
  - Límite actual: no más de 8 flexiones de brazos sobre el suelo
  - Límite actual: no más de 2 cuadras de carrera/marcha continua
- **Hipótesis de Infraestructura Sutil:** Posible bloqueo de flujo en el 5to Chakra (expresión/comunicación), retención de Humedad/Deficiencia de Qi en el meridiano de Pulmón y restricción de Qi en meridianos de riñón/bazo o canales de fuerza del tren superior.
- **Diagnóstico Occidental Común:** Respuesta inflamatoria crónica de las mucosas y reducción de capacidad funcional por edad y desgaste acumulado.

## Enfoque de Arquitectura

### 1. Caja Negra (Black Box)
- No validamos dogmas ideológicos
- Tratamos las terapias alternativas como APIs de código cerrado de terceros
- Evaluamos viabilidad exclusivamente por datos de salida (output)

### 2. Reconocimiento de la Red Sutil
- El sistema reconoce la existencia verificada del entramado energético y centros sutiles (Chakras)
- El usuario opera como "Operador Consciente" con capacidades de percepción remota y videncia (foco en 4to chakra)
- Registro de logs sutiles de alta fidelidad durante pruebas

### 3. Progreso cualitativo
- El proyecto registra también el significado, la intención y la sensación de coherencia del operador.
- Las herramientas filosóficas y de reflexión se documentan en `docs/PHILOSOFIA_Y_ETICA.md` y `docs/NARRATIVE_REFLECTIONS.md`.
- Las entradas cuantitativas se complementan con escalas cualitativas de `-2 a +2` para sentir esperanza, ansiedad y alineación.

### 4. Métrica Principal
Éxito definido bajo lógica estricta:
- **Síntoma/fricción baja** → Intervención Válida
- **Sin cambios** → Ajustar parámetros
- **Síntoma sube o genera logs de error** → Detener de inmediato (Drop Connection)

## Mapa de Ruta

### Fase 1: Inicialización
- [x] Crear estructura de archivos Markdown
- [ ] Establecer línea base de síntomas y capacidad física
- [ ] Documentar estado energético inicial y movilidad funcional

### Fase 2: Testing de APIs
- [ ] Seleccionar terapeutas candidatos
- [ ] Ejecutar sesiones de prueba
- [ ] Registrar resultados en AUDITORIA_APIS.md
- [ ] Actualizar LOGS_SINTOMAS.md diariamente

### Fase 3: Análisis y Validación
- [ ] Correlacionar intervenciones con resultados
- [ ] Identificar patrones válidos
- [ ] Descartar intervenciones ineficaces

### Fase 4: Transferencia Tecnológica
- [ ] Documentar lecciones aprendidas en BRIDGE_GLORIA.md
- [ ] Empaquetar conocimiento validado
- [ ] Preparar módulos para Proyecto Gloria

## Uso del prototipo CLI
Se agregó un prototipo de línea de comandos para registrar las primeras anotaciones diarias y recibir preguntas/sugerencias simples.

Ejecutar:
```bash
python3 src/health_journal.py
```

El script:
- solicita los datos clave del día
- guarda una entrada en `src/logs/LOGS_SINTOMAS.md`
- entrega recomendaciones y preguntas de seguimiento

## Estructura del Repositorio

```
Sandbox_Salud_Enrique/
├── README.md                 # Este archivo
├── docs/                     # Documentación general y material de referencia
│   ├── SANACION_A_DISTANCIA.md
│   ├── PHILOSOFIA_Y_ETICA.md   # Marco filosófico y ético del proyecto
│   └── NARRATIVE_REFLECTIONS.md # Plantillas de reflexión y narrativa cualitativa
├── src/                      # Datos principales (Logs y Pruebas)
│   ├── logs/
│   │   └── LOGS_SINTOMAS.md  # Bitácora diaria de monitoreo de síntomas
│   └── tests/
│       └── AUDITORIA_APIS.md # Registro de evaluación de las "APIs" (terapeutas)
├── config/                   # Configuración inicial del sistema
│   └── prompt_inicio.md      # Prompts e inicialización
├── ROADMAP.md                # Ruta práctica para desarrollar la aplicación
└── export/                   # Módulos listos para producción (Proyecto Gloria)
    ├── BRIDGE_GLORIA.md      # Documento de transferencia tecnológica
    └── SYNTHESIS_REPORT_TEMPLATE.md # Plantilla de informe de síntesis
```

## Proyecto de Producción: Gloria

Una vez validadas las metodologías y verificado el éxito en la reducción del síntoma, el conocimiento será empaquetado y trasladado al proyecto de producción:

**Ubicación:** https://github.com/ukoquique-proves/Gloria-sanacion

## Notas de Seguridad

- Priorizar siempre la seguridad biológica
- Detener cualquier intervención que genere efectos adversos
- Mantener registro exhaustivo para análisis post-hoc
- Respetar los límites del sistema operativo biológico

---

*Versión: 1.0*  
*Fecha de Inicio: Junio 2026*  
*Estado: Fase de Pruebas*
