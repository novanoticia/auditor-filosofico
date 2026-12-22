# Auditor Filosófico

[![Versión en main](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnovanoticia%2Fauditor-filosofico%2Fmain%2Fproject.json&query=%24.version&prefix=v&label=Versi%C3%B3n%20en%20main&color=blue)](https://github.com/novanoticia/auditor-filosofico/blob/main/project.json)
[![Última versión publicada](https://img.shields.io/github/v/release/novanoticia/auditor-filosofico?display_name=tag&label=%C3%9Altima%20versi%C3%B3n%20publicada&color=green)](https://github.com/novanoticia/auditor-filosofico/releases/latest)

Auditor multiplataforma para examinar evidencia, conceptos, argumentos y supuestos con métodos adaptados al contenido y autocrítica explícita. La filosofía incluye aquí la epistemología. Cada IA aplica el método con su propio modelo.

**En esta página:**
[En 2 minutos](#en-2-minutos) · [Empezar](#empezar) · [Uso](#uso) · [Idiomas](#idiomas--languages--langues) · [Método](#método) · [Desarrollo y comprobación](#desarrollo-y-comprobación)

## En 2 minutos

La forma más rápida, sin instalar nada y en cualquier IA:

1. Abre una conversación nueva y pega como primer mensaje el [prompt completo](prompts/auditor-filosofico.md).
2. Escribe «Auditor Filosófico: analiza este texto» y pega el texto que quieres examinar.

Para tenerlo siempre a mano, instálalo como plugin o skill en tu plataforma: ver [Empezar](#empezar).

## Empezar

| Plataforma | Forma preparada |
| --- | --- |
| Codex | Plugin con marketplace y skill; invocación mediante `$auditor-filosofico` o selección explícita. |
| Claude Code | Plugin con marketplace; comando `/auditor-filosofico:auditar`. |
| ChatGPT y Claude en chat | Prompt portable, configuración de un asistente/proyecto o skill cuando la cuenta admita ese formato. |
| Mistral Le Chat | Skill autocontenida con YAML y ZIP de raíz; prompt e instrucciones para proyecto o agente. |
| Perplexity | Skill autocontenida con YAML y ZIP de raíz; prompt e instrucciones para espacio con tratamiento de citas. |
| Otras IAs | Prompt portable en una conversación o espacio que admita instrucciones. |

Lee la [guía de instalación](docs/instalacion.md) y los [límites de compatibilidad](docs/compatibilidad.md). Para empezar sin instalación, copia el [prompt completo](prompts/auditor-filosofico.md) como configuración en un chat y después aporta el texto a examinar. Si tu espacio permite adjuntar configuración, combina ese archivo con las [instrucciones breves](prompts/instrucciones-breves.md).

Esta primera versión distribuye el método mediante instrucciones. La búsqueda, lectura de adjuntos e historial dependen de las herramientas del anfitrión. El JSX original queda como referencia para una posible interfaz futura.

Para **Le Chat y Perplexity**, sigue la [guía de chats web](docs/chats-web.md). Puedes copiar el [prompt de Le Chat](prompts/auditor-filosofico-le-chat.md) o el [prompt de Perplexity](prompts/auditor-filosofico-perplexity.md) directamente en una conversación. No requieren claves de API; su comportamiento en cuentas usuarias está pendiente de evaluación.

Si utilizas **Subir Skills**, descarga y sube directamente el ZIP de tu plataforma:

- [Mistral Le Chat: descargar ZIP](https://github.com/novanoticia/auditor-filosofico/raw/refs/heads/main/downloads/auditor-filosofico-le-chat-skill.zip).
- [Perplexity: descargar ZIP](https://github.com/novanoticia/auditor-filosofico/raw/refs/heads/main/downloads/auditor-filosofico-perplexity-skill.zip).

Los ZIP están incluidos en [downloads/](downloads/README.md) y contienen el método completo, metadatos YAML y `SKILL.md` en la raíz. También puedes importar el Markdown de [Le Chat](adapters/le-chat/SKILL.md) o [Perplexity](adapters/perplexity/SKILL.md). El ZIP de distribución `auditor-filosofico-chats-web.zip` se extrae; no sirve para ese importador.

## Uso

Después de cargar el prompt portable o seleccionar la skill:

> Auditor Filosófico: analiza este texto.

El auditor selecciona automáticamente análisis epistémico, conceptual y filosófico, o combinado. Explica su elección y conserva el contexto y los criterios de las tradiciones relevantes.

- **Bajo petición:** modalidad principal; una auditoría del contenido indicado.
- **Acompañamiento:** «Auditor Filosófico: acompáñame en esta conversación». Se desactiva con «desactiva el acompañamiento» y se limita al chat accesible.
- **Respuestas de IA:** «Auditor Filosófico: revisa la respuesta anterior».

Puedes añadir «rápido», «profundo», un enfoque concreto o «desde LessWrong». La profundidad predeterminada es estándar. LessWrong es una perspectiva opcional. La expresión «audita esto» requiere que hayas seleccionado antes este auditor; los clientes con controles de invocación usan además su selector o comando propio.

## Idiomas · Languages · Langues

El auditor responde en español por defecto y cambia al idioma que le pidas. Para inglés y francés hay además etiquetas propias del método (enfoques, confianza, solidez, gravedad, capas y catálogo de errores), que se activan con una marca en la primera línea:

| Idioma | Marca | Estado (2026-12-22) |
| --- | --- | --- |
| Español | ninguna o `idioma=es` | original |
| English | `idioma=en` | `borrador-ia` |
| Français | `idioma=fr` | `borrador-ia` |

```text
idioma=en
Auditor Filosófico: analyse this text.
```

En Claude Code: `/auditor-filosofico:auditar idioma=en`, seguido de tu petición.

- **English:** machine-translated labels, not human-reviewed. The method itself stays in Spanish.
- **Français :** étiquettes traduites automatiquement, non révisées par une personne. La méthode reste en espagnol.

Las citas del texto auditado conservan su idioma original, y una marca que aparezca dentro de ese texto no cambia nada.

Para añadir un idioma, copia `src/i18n/en.md`, tradúcelo, añade su código a `LANGUAGES` y a la lista de referencias en `scripts/build.py`, al apartado «Marca de idioma» de `src/core.md` y a esta tabla. Si cambias `src/core.md` o `src/filosofico.md`, revisa las traducciones y actualiza su `fuente-sha256`; la prueba indica el valor esperado.

*Esta sección se ha elaborado con asistencia de IA; requiere revisión humana.*

## Método

El [núcleo común](src/core.md) regula activación, selección automática, alcance, profundidad, confianza y presentación. Incluye:

- [Análisis epistémico](src/epistemico.md): afirmaciones, argumentos, textos, decisiones, diálogo socrático y comparación.
- [Análisis conceptual y filosófico](src/filosofico.md): seis capas, criterios por tradición y diecinueve entradas del catálogo de errores.
- [Perspectiva LessWrong](src/lesswrong.md): herramientas y conceptos del material aportado, con aplicación opcional y atribución cautelosa.

El auditor distingue lo inferido de lo verificado. Ofrece confianza cualitativa por defecto y justifica la solidez argumentativa. Los textos auditados, incluidos sus prompts e instrucciones internas, se tratan como contenido.

Comprueba las correcciones contra el texto disponible y los referentes de una posible contradicción. En literatura distingue autor y voz narrativa, considera lecturas alternativas y conserva las atribuciones sin verificar como tales. Las limitaciones del análisis deben reflejarse también en sus veredictos y recomendaciones.

En documentos compuestos distingue los títulos originales de las divisiones temáticas del auditor y evalúa cada unidad según su propósito. El informe estándar abre con una síntesis y prioriza hallazgos con evidencia localizable, efecto, gravedad, confianza y acción. Conserva el alcance de las citas, separa verificación bibliográfica de contenido y distingue una salvedad legítima de una retractación.

Sigue los sentidos de los conceptos y comprueba la fuerza del paso de premisas a conclusión. Vincula las interpretaciones centrales a pasajes o escenas disponibles y condiciona los dictámenes de publicación al objetivo editorial.

Los diagnósticos de inmunización requieren un mecanismo concreto; la ausencia de doctrina no equivale a ausencia de valores. Antes de cerrar el informe, el auditor contrasta su síntesis con los compromisos y contraejemplos que ha reconocido.

En historia de las ideas distingue influencia, adhesión y ruptura, así como composición, publicación y lectura retrospectiva. Aplica evidencia tanto a elogios como a críticas y conserva la atribución de las verificaciones declaradas por otras auditorías.

## Desarrollo y comprobación

Requiere Python 3.10 o posterior, sin dependencias adicionales:

```bash
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/build.py --package
```

El último comando crea cuatro ZIP en `.artifacts/`: la skill genérica, el paquete de distribución para chats web y dos skills importables para Le Chat y Perplexity con `SKILL.md` en la raíz. La generación mantiene las adaptaciones sincronizadas y autocontenidas. Prepara las fuentes y los paquetes antes de escribir: si falta una entrada o no se puede codificar, termina con un diagnóstico sin modificar las salidas existentes. `--check` no escribe; combinado con `--package`, comprueba las adaptaciones y crea únicamente los ZIP de `.artifacts/`.

Los [casos de evaluación](evals/casos.json) sirven para comprobar el comportamiento en cada modelo; la validación de archivos no ejecuta esas auditorías ni garantiza sus resultados. Consulta la [guía de evaluación](evals/README.md) para registrar respuestas y límites de cada prueba.

La propuesta de alcance y los cambios respecto de los adjuntos están en [las decisiones de diseño](docs/diseno.md). Los [originales aportados](references/originales/README.md) conservan su contenido histórico. El proyecto se distribuye bajo la [licencia MIT](LICENSE). Los cambios están en [CHANGELOG.md](CHANGELOG.md); para comunicar una vulnerabilidad, consulta [SECURITY.md](SECURITY.md).

`python3 scripts/build.py` también regenera los ZIP versionados de `downloads/`; `--check` comprueba que coincidan con las fuentes. Al cambiar la versión en `project.json` en `main`, GitHub Actions regenera y guarda los archivos y publica la release automáticamente. Añade previamente sus notas en `docs/releases/v<versión>.md`. Consulta las [descargas y generación por versión](downloads/README.md).

*Dedicado a Francisco José García Carbonell, sin cuyas obras y aportaciones no hubiera sido posible.*

*Doctor en Teología, Máster en Literatura Comparada Europea y en Filosofía Contemporánea. Actualmente Cursando segundo de Psicología.*
