# life

**Conway'in Yaşam Oyunu — terminalde ASCII/ANSI, sıfır bağımlılık.**

Kurallar (B3/S23): canlı hücre 2–3 komşusu varsa yaşar; ölü hücre tam 3
komşusu varsa doğar; diğer her durumda ölür.

## Kurulum

```bash
pip install .
# veya kurmadan:
python3 -m life --help
```

## Kullanım

```bash
# desenleri listele
python3 -m life list

# 20 nesil glider (TTY'de renkli, animasyon)
python3 -m life run --pattern glider --frames 20

# sabit kare (CI/log için)
python3 -m life run --pattern pulsar --width 40 --height 20 --frames 5 --no-color

# kenarlarda sarma yok
python3 -m life run --pattern glider --no-wrap
```

TTY'de animasyon 8 FPS çalışır, `Ctrl-C` ile durur. Hazır desenler:
`glider`, `blinker`, `toad`, `beacon`, `block`, `pulsar`.

## Nasıl çalışır

- Tahta bir `set[(x, y)]` — yalnızca canlı hücreler tutulur.
- Her adımda canlı hücrelerin 8 komşusu sayılır; B3/S23 kuralı uygulanır.
- `--no-wrap` yoksa kenarlar torus gibi sarar.
- `--frames 0` (TTY'de) sonsuz animasyon demektir.

## Test

```bash
python3 -m unittest discover -s tests -t . -v
```

13 test: blinker salınımı, blok kararlılığı, glider'ın 4 nesilde çapraz
ilerlemesi, sarma davranışı, render boyutları, CLI çıktısı ve hata kodları.

## Sınırlar

- Hücre başına komşu sayımı saf Python'dur; çok büyük tahtalarda (1000x1000)
  yavaşlar.
- Desenleri kaydetme/yükleme ve fare ile düzenleme yok (hazır desenler sabit).

## Lisans

MIT — [LICENSE](LICENSE)
