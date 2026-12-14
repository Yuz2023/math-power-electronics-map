**English** | [简体中文](README.zh-CN.md)

# Where mathematical problems meet power electronics

An interactive map that links mathematical conjectures and theorems to engineering problems in power electronics, one step at a time. **[Open the map](https://yuz2023.github.io/math-power-electronics-map/)**, and help us extend it.

[![The two-layer map: mathematics above, engineering below](docs/map.png)](https://yuz2023.github.io/math-power-electronics-map/)

You can also download `index.html` and open it in a browser. It is a single file with nothing to install.

## What this is

A converter with a fixed switching pattern becomes a linear recurrence. A current limiter turns a control loop into a piecewise-linear system. Converters in parallel become coupled oscillators. Once a circuit is written as an equation, it often runs into a problem that mathematicians have studied for decades.

The map writes out those steps. It now has 191 items and 235 links, from Skolem's problem and the Kalman conjecture to tolerance analysis and phase-locked loops after a voltage sag. Every link says what connects its two ends and how firm the connection is.

## Why we think it is interesting

- **Circuits lead to deep questions.** Limiters, switches, phase-locked loops and paralleled converters are in everyday use, and their equations touch number theory, dynamical systems, graph theory and computational complexity.
- **Engineering raises questions of its own.** Habits such as "check the corners of the tolerance range" hold under some conditions and fail under others. Asking when they hold gives mathematical problems, and some of them do not even have a name yet.
- **The map will keep changing.** New theorems and conjectures appear, new circuits and applications appear, and the same equations may lead to other disciplines.

## How to contribute

You do not need to write code, and you do not need to know both fields. English and Chinese are both fine. These all help:

- **[Add an item](https://github.com/Yuz2023/math-power-electronics-map/issues/new?template=1-add-item.yml)**: a conjecture, a theorem, an engineering problem or a design practice.
- **[Correct an item](https://github.com/Yuz2023/math-power-electronics-map/issues/new?template=2-correct.yml)**: a wrong statement, an outdated status, a missing reference.
- **[Suggest a link](https://github.com/Yuz2023/math-power-electronics-map/issues/new?template=3-link.yml)** between two items, including links to other disciplines.

If you are comfortable with JSON, edit the files in [`data/`](data) and open a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) explains the format. Chinese text is in [`data/zh/`](data/zh).

We would especially like to hear from:

- mathematicians who can check the statements and the status of the open problems;
- power-electronics engineers who can say whether a problem matters in practice, or which ones are missing;
- people in control, power systems, computer science, physics or elsewhere who recognize the same equations.

## How to read the map

| Mark | Meaning |
|---|---|
| Purple circle | Conjecture or problem. Filled: still open. Hollow: has a result or carries a note. |
| Blue square | Proved theorem or tool |
| Diamond | Standard mathematical form that a circuit reduces to |
| Pink circle | Engineering problem |
| Teal circle | Design action |

| Line | Meaning |
|---|---|
| holds, useful | A theorem or an explicit construction supports this step, and engineering can use it. |
| the missing step | The engineering question needs this, and it is not available yet. |
| holds, not used | The step is correct, but engineering currently has another way. |
| broken | The two sides only look alike, or empirical formulas are needed to connect them. |

Select any item to read its explanation and references, or expand it into a bipartite graph with mathematics on the left and engineering on the right. Positions and distances on the map have no numerical meaning.

## Please read this before relying on it

- The first version was made mainly by AI and checked by separate AI runs. No mathematician or power-electronics expert has reviewed it yet. Expect mistakes, and please report them.
- The verdict on each link reflects what we know today. New results or new applications can change it.
- Recent results without peer review are marked "claimed".
- The numbers in the examples come from one circuit with one set of component values, and most are simulation results. They are not design rules.

## How to cite

If the map helps your research, teaching or writing, please cite it:

```bibtex
@misc{li2026mathpemap,
  author       = {Li, Yuzhuo and {contributors}},
  title        = {Where Mathematical Problems Meet Power Electronics: An Interactive Map},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/Yuz2023/math-power-electronics-map},
  note         = {Accessed: YYYY-MM-DD}
}
```

- The map keeps changing, so replace `YYYY-MM-DD` with the date you used it. To point to an exact version, add the commit hash to `note`.
- For a specific theorem, conjecture or result, please cite the original paper as well. References are listed with the items on the map, and it is worth checking them against the source first.
- If you reuse the text or data, the [CC BY 4.0](LICENSE-DATA) license asks you to give credit, link to the license and say what you changed.

## License

Content in `data/` and the text of the map: [CC BY 4.0](LICENSE-DATA). Code: [MIT](LICENSE).
