# Prueba de los 30 días

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Prueba de los 30 días](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/es/)

## Qué es

Si un robot ocupara tu lugar durante 30 días, ¿qué se rompería? Este kit gratuito es para quienes ya usan IA todos los días y sienten que eso no basta. Te ayuda a encontrar tu ancla (la falla costosa que solo tú resuelves), marcar el paso en el que una persona necesita revisar, guardar lo que dice el cliente y escribir tu idea antes de pedírsela a la IA. La prueba funciona en papel o en el chat. El programa, opcional, necesita Python 3.

## Guía de uso

**https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/es/**

## Pídeselo a tu IA

> Lee el repositorio https://github.com/linnoff88-dev/arckhe-2027-transformacao (README y PLAYBOOK.md, este último en portugués) y explícame en lenguaje sencillo qué hace el kit y qué no hace. No instales ni cambies nada antes de que te diga que sí. Cuando te diga que sí: descárgalo en una carpeta mía, ejecuta las pruebas y los tres ejemplos, y después entrevístame, una pregunta a la vez, para completar mis fallas. No inventes fallas, valores ni clientes.

## Cuánto cuesta

La guía y el kit son gratis y no hay cobro por uso. En papel, la prueba no gasta nada. Si le pides ayuda a una IA, esta usa el límite del plan que ya tienes (consulta el precio en el sitio oficial).

## Qué incluye el kit

Este kit sirve para que encuentres lo que solo tú sostienes en el trabajo y te ocupes de eso cada semana. Para eso, recibes lo siguiente (el programa responde en portugués):

**Lo que hace el programa**
- **Ancla** (`teste30.py ancora`): separa las fallas de los próximos 30 días que solo tú resuelves, de la más costosa a la más barata.
- **Puntos de parada** (`teste30.py pontos`): marca PARE (PARA), OLHE (MIRA) o SIGA (SIGUE) en cada paso de la tarea.
- **Registro de objeciones** (`teste30.py objecao` y `objecoes`): guarda la frase del cliente y muestra el tema que más se repite.
- **Nota previa** (`teste30.py antes`): guarda tu opinión con fecha, antes de la respuesta de la IA.

**Lo que viene incluido**
- **[Ficha de los 30 días](kit/ficha-30-dias.md)** (en portugués): para hacer todo en papel, con la instrucción para el chat.
- **[Tres ejemplos](kit/exemplo/)**: fallas, pasos de una propuesta y objeciones de clientes.
- **Pruebas** (`tests/`), **[FONTES.md](FONTES.md)** (en portugués) y **[PLAYBOOK.md](PLAYBOOK.md)** (en portugués).

## Basado en

La tesis es la de un video sobre la entrevista de Jack Clark, cofundador de Anthropic, con Sky News (15/12/2026). Las cifras provienen de las fuentes primarias, con fecha y salvedades, en [FONTES.md](FONTES.md) (en portugués).

Otra mirada sobre el mismo tema: [Gestor de IA 2027](https://github.com/linnoff88-dev/2027-sobreviver) enseña a definir qué significa que algo esté listo, revisar la entrega y cambiar de IA.

---

## Instalación técnica

Python 3, solo biblioteca estándar. Sin red y sin clave de API. Probado en Linux. En Windows, el comando suele ser `python` o `py` en lugar de `python3` (no probado).

```bash
git clone https://github.com/linnoff88-dev/arckhe-2027-transformacao
cd 2027-transformacao
python3 -m unittest discover -s tests
python3 kit/teste30.py ancora kit/exemplo/falhas.csv
python3 kit/teste30.py pontos kit/exemplo/passos-proposta.csv
python3 kit/teste30.py objecoes kit/exemplo/objecoes.csv
```

Columnas de los archivos:

- **falhas:** `falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito`. `dia` y `prejuizo` son números enteros, sin punto ni R$; las dos últimas son `s` o `n`.
- **passos:** `passo,chega_ao_cliente,da_para_desfazer` (`s` o `n`).

Tus anotaciones van a `minhas/`, que git ignora. Código de salida: `0` correcto, `2` archivo o respuesta no válida.

Las pruebas cubren: ancla dentro y fuera de los 30 días, lista sin ancla, las tres marcas, archivo vacío o con una columna incorrecta, rechazo de preguntas y frases cortas, nota que no sobrescribe otra y temas agrupados.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Listar las fallas de 30 días sin ti | copiar `kit/exemplo/falhas.csv` o usar la ficha | 🧠 tú |
| 2 | Encontrar el ancla | `python3 kit/teste30.py ancora minhas/falhas.csv` | ⚙️ script |
| 3 | Dividir la tarea del ancla en pasos | copiar `kit/exemplo/passos-proposta.csv` | 🧠 tú |
| 4 | Marcar dónde revisa una persona | `python3 kit/teste30.py pontos minhas/passos.csv` | ⚙️ script |
| 5 | Anotar lo que dijo el cliente | `python3 kit/teste30.py objecao "a frase" --tema prazo` | 🧠 tú |
| 6 | Ver qué es lo que más se repite | `python3 kit/teste30.py objecoes` | ⚙️ script |
| 7 | Escribir tu idea antes de pedir | `python3 kit/teste30.py antes "eu defendo…" --tarefa proposta --mudaria "…"` | 🧠 tú |
| 8 | Pedir una crítica y un borrador | pegar la idea en el chat | 🤖 IA |
| 9 | Repetir la prueba en un mes | paso 1 | 🧠 tú |

## Licencia

MIT. Gratis en [arckhe](https://arckhe).
