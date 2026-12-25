# Two Stars: A One-Line Review of My 2026

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)
![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/janiyabautista613/two-stars-2026-life-review-dec25/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/janiyabautista613/two-stars-2026-life-review-dec25/reward.svg)

Entry for the make.fun bounty
[Funniest One-Line Review of Your Own Life in 2026](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd):
one funny sentence that reviews your own year like a film you sat through.

## The line

> Two stars: 2026 was a slow art-house film where nothing happened for months — then my car, my tooth, and my landlord all sent bills in the same week.

## Why it is built this way

- **It opens as a review, not a diary entry.** "Two stars" plus the
  art-house film frame tells the reader in four words that this is a
  critic panning his own year, which is exactly the brief.
- **The turn does the work.** The setup promises boredom — nothing
  happened for months — and the punchline breaks it with everything
  happening at once. The laugh is the whiplash, not an explained joke.
- **Specific bills, not vague hardship.** A car, a tooth, and a
  landlord are three concrete, unrelated expenses; listing them makes
  the bad week feel real, and "my tooth sent a bill" is the small
  absurdity the list builds to.
- **One breath, self-roast only.** The line reads aloud in a single
  sentence, stays well inside the 200-character gate, and the only
  person it mocks is the writer who sat through the film.

## Running it

```sh
python3 -P -s main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to
`/output/entry.txt` when the variable is unset, as the kit requires.
`main.py` refuses to write anything that is not a single line of
1–200 characters.

## Tests

```sh
python3 -m pytest test_entry.py
```

The tests run the program into a temporary output directory and check
the gate rules: valid UTF-8, one line, 1–200 characters, non-blank,
and byte-identical output on a second run.

## License

MIT — see [LICENSE](LICENSE).
