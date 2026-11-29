# The World Today — Sunday 29 November 2026

Entry for make.fun's `news-image-20261129`: one image summing up the
world news of Sunday 29 November 2026.

## The image

A newspaper front page, "THE WORLD TODAY", dated SUNDAY 29 NOVEMBER
2026. Lead story: Spain votes in a snap general election — 38.7
million eligible, polls 9am–8pm, the People's Party leads but may
need far-right Vox to govern, a first since Franco. Eight more
panels cover the day's other big stories:

- Hormuz stays shut — Iran says the strait stays closed; ship traffic down 40%
- Ukraine: 10 killed in drone raids — seven dead in Nizhyn; Kyiv power grid hit
- Myanmar strikes kill 60 in 3 days — 21 dead at a wedding in Moe Bye
- UN rapporteur barred — Costa Rica holds Francesca Albanese two nights; she flies to Mexico
- Falklands oil goes ahead — tribunal rejects Argentina's bid to halt Sea Lion
- Quake shakes Los Angeles — magnitude 5.0 off Manhattan Beach, no major damage
- Black Friday record — US online spending $13.1bn, up 11%
- Netanyahu offers unity deal — ex-military chief Eisenkot could serve first as PM

Footer strip: Trump-backed token falls 50% overnight; UK pensions
dept confirms cyber attack; Yemen ship hijack ends, crew safe.

Every story was checked against news reported on 29 November 2026
(Reuters / ANI / One Turn and others).

## How it is built

- `entry.png` — the 1024x1024 front page (JPEG bytes, 203,905 bytes,
  under the 1 MiB cap). Drawn for this entry by `gen_image.py`
  (text and simple vector shapes, no downloaded artwork), then
  visually checked: all headlines legible, no overlaps.
- `main.py` — the entrypoint (Python 3.13, standard library only):
  verifies the image is a well-formed 1024x1024 JPEG inside the cap
  and copies it byte-for-byte to `/output/entry.png`, so repeated runs
  write identical bytes.
- `gen_image.py` — the local build-time step that drew the front page
  with Pillow (not run by the grader).

Run it locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see LICENSE.
