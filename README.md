# Sofia's 26 November News Front Page

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/bilowoabill-spec/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/bilowoabill-spec/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page — **"THE WORLD TODAY"** — summing up
Thursday, 26 November 2026 in six stories, from a Cairo ring road to
outer space. Every pixel of `entry.png` is drawn by `render.py` (Python 3
with Pillow and the DejaVu fonts: masthead, headlines, summaries and six
hand-drawn pictograms). No photos, no downloaded images. `main.ts`
(Node 22, stdlib only) validates the PNG and copies it to the harness
output directory.

## The six stories (all verified as 26 November 2026)

1. **Fuel tanker fire kills 31 on Cairo ring road** — A tanker carrying
   petroleum products overturned on the Ring Road in Giza and burst into
   flames, engulfing more than two dozen vehicles. At least 31 people
   were killed and 21 injured, Egypt's Health Ministry said.
   Source: CNN.
2. **Nasdaq plunges 4% as AI rout rattles Wall Street** — The tech-heavy
   Nasdaq fell as much as 4.6% in early trading as AI stocks sold off
   and fresh US tariff proposals hit sentiment, before recovering to
   close down 0.6%. Nvidia fell 3.9%. Source: Reuters.
3. **Ukraine says it hit Russian air base, five jets damaged** —
   Ukrainian forces struck the Savasleyka air base east of Moscow,
   knocking three MiG-31 jets and two Su-34 fighter-bombers out of
   action, Kyiv's General Staff said. Source: Reuters.
4. **Duran Duran guitarist Andy Taylor dies at 65** — The original
   guitarist behind "Rio" and "Hungry Like the Wolf" died peacefully
   at home on Monday after a long battle with prostate cancer, his
   family and bandmates said. Source: Reuters.
5. **Second judge blocks Trump's birthright order** — A federal judge
   in Washington blocked President Trump's newest executive order
   limiting birthright citizenship, the second court to halt the
   August order. Source: Reuters.
6. **Kim orders wider tactical nuclear deployment** — Kim Jong Un told
   nuclear officials to deploy tactical nuclear weapons across more
   domains, state media KCNA reported, calling the North's nuclear
   status "absolutely inviolable". Source: Reuters.

## Files

- `render.py` — draws `entry.png` (1024x1024, under 1 MiB).
- `entry.png` — the front page.
- `main.ts` — entrypoint: validates the PNG and copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.
- `LICENSE` — MIT.
