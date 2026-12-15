# Roles y organización de un equipo de datos

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/empresa-y-equipo-de-datos?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Asignar responsabilidades

En el orden de la consigna: **Data Engineer**, **Data Analyst**, **Data Scientist**, **Analytics Engineer**, **Data Architect** y **ML Engineer**. La diferencia entre las dos funciones de ML es entrenar el modelo frente a operarlo en producción.

### 2. Diseñar dos equipos

Para 15 personas empezaría con 2 perfiles centralizados: ingeniería generalista para captura/calidad y analista para métricas junto a negocio. No contrataría un científico de datos ni un ML Engineer todavía; producto e ingeniería mantienen reglas sencillas mientras madura la base. Para 3.000 personas: un equipo central de plataforma/gobierno y tres equipos de dominio (producto, operaciones y comercial), unas 14 personas iniciales según demanda: 5 en plataforma y 3 por dominio. Plataforma: arquitecto e ingeniería, catálogo y operación; dominios: Analytics Engineer, analista y perfil de ingeniería o ciencia según necesidad. En un sistema solo central las prioridades se acumulan; si todo está embebido, duplicás pipelines y métricas.

### 3. Centralizado, embebido o híbrido

25 personas y sin infraestructura: **centralizado**. Corporación con 8 equipos y clientes compartidos: **híbrido**. Scale-up con un centro saturado: **híbrido** para repartir el trabajo sin perder plataforma y definiciones comunes. Tres negocios autónomos que no comparten los datos: **embebido**, con mínimos de seguridad y calidad acordados.

Esta actividad es de clasificación y diseño; no requiere ejecutar código.
