# Contributing

Issues in plain words are welcome, in English or Chinese. You can stop reading here if you only want to report something: pick a [form](https://github.com/Yuz2023/math-power-electronics-map/issues/new/choose), and someone will turn it into data.

## Editing the data

1. Edit or add to a file in `data/`. Each file covers one topic; choose the closest one.
2. Run `python3 build.py`. It needs only Python 3.9 or later. It checks the data, names any mistakes, and rebuilds the two pages, `index.html` (English) and `zh.html` (Chinese).
3. Open `index.html` in a browser and look at your item.
4. Open a pull request that includes the data file and both pages. If you cannot run Python, send only the data file and say so.

Do not edit `index.html` or `zh.html` by hand. The page design is in `tools/template.html` and `tools/template.zh.html`; a change to one usually belongs in the other too.

If a page conflicts with another pull request, run `python3 build.py` again after merging the data files.

## An item

```json
{
  "id": "kalman_example",
  "layer": "math",
  "label": "Kalman conjecture",
  "year": 1957,
  "status": "refuted",
  "brief": "One sentence that a reader from the other field can follow.",
  "detail": "What it says, what is known, and where it touches a circuit.",
  "refs": [{ "text": "Author Year", "url": "https://..." }]
}
```

- `id`: unique; lowercase letters, digits and underscores. Never change an existing one, because links and shared addresses use it.
- `layer`: `math` (conjecture or problem), `thm` (proved theorem or tool), `form` (standard mathematical form), `eng` (engineering problem), `act` (design action).
- `label`: short, at most about 45 characters.
- `status`: required for `math`. One of `open`, `unnamed` (open, no name yet), `partial`, `claimed` (announced, not peer reviewed), `proved`, `refuted`, `solved` (existing methods suffice), `notmath` (not a mathematical problem).
- `year`, `status` (outside `math`) and `refs` are optional, but please give references whenever you can.

## A link

```json
{
  "from": "kalman_example",
  "to": "f_sat",
  "kind": "same",
  "verdict": "broken",
  "why": "One or two sentences that support the verdict."
}
```

- Every item needs at least one link. Links normally run from mathematics to a standard form, then to an engineering problem, then to a design action.
- `kind`: `same` (same problem), `ideal` (same kind once idealized), `tool` (shared tool), `analogy` (looks alike only), `empirical` (linked by empirical formulas).
- `verdict`: `works` (holds, useful), `missing` (engineering needs it and it is not available), `unused` (holds, but engineering has another way), `broken`.

## Chinese text

The English files in `data/` define the items and links. `data/zh/` holds only their Chinese text, keyed by item id, or by `"from -> to"` for a link. Translation is optional: anything missing appears in English on the Chinese page. If you change an English statement and cannot update the Chinese one, say so in the pull request.

## What makes a good entry

- **State the assumptions.** "Constant reference, one scalar limiter" is part of the result.
- **Separate what is proved from what was simulated.** A simulation that finds no problem is not a proof.
- **Do not stretch a connection.** If two things only look alike, say so with `analogy`. Such links are useful too.
- **Use `claimed` for results without peer review**, and link to the source.
- **Say what you did not check.** "Read only the abstract" is fine to write.
- **Use your own words.** Do not paste text from papers.
- If you used AI to draft an entry, say so in the pull request and check the references yourself.

## Disagreements

Verdicts are judgments. If you disagree with one, open an issue with your reason or a source. When no agreement is reached, the entry should describe both views.
