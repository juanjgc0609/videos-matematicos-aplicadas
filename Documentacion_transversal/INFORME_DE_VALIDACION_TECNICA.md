# Informe de validación técnica

## Resultados

- ZIP fuente comprobados: 13; integridad `testzip`: 13/13.
- Notebooks estudiantiles parseados como JSON: 102; duplicados/errores: 0.
- Cuaderno 4 Aplicadas III ejecutado: 12 celdas (4 de código), sin errores.
- Colab 7 Aplicadas IV ejecutado: 20 celdas (2 de código), sin errores.
- Compilación MyST: I 38, II 33, III 31, IV 34 páginas. No se reportaron errores/advertencias de contenido en los logs finales.
- Material docente/editorial encontrado en los HTML de salida: 0.
- Verificación externa posterior al despliegue: HTTP 200 en el portal, cuatro portadas/catálogos y los dos MP4 finales.
- V000/V001 verificados con ffprobe: H.264/AAC, 1920×1080, 30 fps; duración 363.301 s y 361.168 s.

## Paquetes de distribución

| ZIP | Bytes | Miembros | testzip | Filtraciones internas |
|---|---:|---:|---|---:|
| `Matematicas_Aplicadas_I_IV_MAESTRO_INTEGRADO.zip` | 96,855,404 | 1213 | None | 0 |
| `Matematicas_Aplicadas_I_Paquete_Docente.zip` | 34,697,129 | 110 | None | 0 |
| `Matematicas_Aplicadas_I_Repositorio_Estudiantes.zip` | 36,867,388 | 117 | None | 0 |
| `Matematicas_Aplicadas_II_Paquete_Docente.zip` | 246,177 | 99 | None | 0 |
| `Matematicas_Aplicadas_II_Repositorio_Estudiantes.zip` | 346,361 | 111 | None | 0 |
| `Matematicas_Aplicadas_III_Paquete_Docente.zip` | 267,733 | 109 | None | 0 |
| `Matematicas_Aplicadas_III_Repositorio_Estudiantes.zip` | 667,094 | 110 | None | 0 |
| `Matematicas_Aplicadas_IV_Paquete_Docente.zip` | 751,572 | 130 | None | 0 |
| `Matematicas_Aplicadas_IV_Repositorio_Estudiantes.zip` | 703,639 | 114 | None | 0 |
| `Produccion_Manim_Matematicas_Aplicadas.zip` | 5,555,296 | 50 | None | 0 |


## Alcance de las pruebas

La compilación MyST valida la generación estática, no la revisión académica integral. Solo los dos notebooks corregidos indicados se ejecutaron directamente en este turno. Aplicadas III V2.2 aporta informes de fuente para Cuaderno 4/V016/V018.
