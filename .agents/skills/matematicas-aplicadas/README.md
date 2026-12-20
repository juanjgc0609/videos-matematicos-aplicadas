# Skill integral de Matemáticas Aplicadas

Punto de entrada: [`SKILL.md`](SKILL.md). Mantiene los cuatro cursos y utiliza el skill especializado de video como módulo. Los registros persistentes del proyecto están en [`Documentacion_transversal/`](../../../Documentacion_transversal/README.md).

## Validar estructura

Desde la raíz del repositorio: `python .agents/skills/matematicas-aplicadas/scripts/audit_structure.py`. Es una inspección de JSON, rutas de simuladores y arquitectura; no ejecuta código de notebooks ni valida el rigor curricular.

## Empaquetar

Desde la raíz: `python .agents/skills/matematicas-aplicadas/scripts/package_skill.py`. Genera `Documentacion_transversal/paquetes_skills/matematicas-aplicadas.skill`, con esta skill y su skill de video requerido.
