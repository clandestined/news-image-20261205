# news-image-20261205 — The World Today, Saturday 5 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261205)
[![entry](https://img.shields.io/badge/entry-free-green)](https://make.fun/bounty/news-image-20261205)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

A one-image front page summing up the world's news of **Saturday 5 December 2026**:
35 stories across every region and field, every one verified against
reporting of that day.

![The World Today — Saturday 5 December 2026](entry.png)

## What is in the picture

- **Hero — Kyiv:** Russian missiles hit Kyiv overnight (2 killed, 17 hurt)
  and a dam on the Dnipro, at least 12 killed across Ukraine — as Kyiv,
  Washington and Europe say they are ready for peace talks and urge
  Moscow to set a date.
- **Reko Diq:** Baloch separatists storm the copper-gold mine in Pakistan,
  several killed, about two dozen hostages held, including foreigners.
- **Hormuz:** a US F-16 crashes near the Strait of Hormuz; the pilot is
  rescued by a drone boat as officials investigate the cause.
- **Fort Hood:** Nidal Hasan is executed by firing squad — the first US
  military execution in 65 years, the first firing squad since 1945.
- **The Day in Brief:** 24 more stories in three columns — EU €10bn arms
  for Ukraine, Trump $1.5trn defence push, Waltz as press secretary,
  Bolton jailed six months, Yoon's sentence cut to 23 years, Gambia
  votes with marbles, Fujian tunnel fire kills 26, Sarov blast kills
  five, Papua riots, Tunisia migrant deaths, Tianwen-2 asteroid sample,
  lenacapavir in Zambia, Cognition $3bn+, markets slide and Bitcoin
  under $50,000.
- **Ticker:** Chelsea 3–0 Liverpool, Man Utd 3–1 Coventry, Wake Forest
  stun Miami 34–31 for the ACC crown, Utah edge Texas Tech 34–33 for
  the Big 12, US jobs, Lagarde offered the WEF chair, nuclear-ban
  treaty review, Fortnite's next era, Nvidia's delayed 10-Q.

## Date purity

Only events that happened, or were first reported, on 5 December 2026.
Deliberately left out although widely reported that day: the Kyiv mall
strike figures from 4 December (the 5 December strikes are a new,
separate attack), and any story whose first report predates 5 December.

## How it is made

`draw.py` draws the whole front page in PIL: every picture is a flat
illustration drawn in code (no faces, no flags, no photographs, so
nothing can garble) and every word is set with DejaVu fonts.
`main.py` copies the built `entry.png` to the output directory, so
every run writes byte-identical output.

```sh
python3 draw.py            # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # entrypoint: copy entry.png to out/
```

Deterministic: two runs write byte-identical files (SHA-256
`ded377640c66f8ad8c3d502d1314db167a3d5b5f6a62059bba1da722092daaca`,
304,962 bytes, 1024×1024 JPEG).
