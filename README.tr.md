<div align="center">

# AntiGravity Recap 2026

[English](README.md) · **Türkçe**

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-4f46e5.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-06b6d4.svg)](https://www.python.org/)
[![Sıfır Bağımlılık](https://img.shields.io/badge/Ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k-S%C4%B1f%C4%B1r-ec4899.svg)](#h%C4%B1zl%C4%B1-ba%C5%9Flang%C4%B1%C3%A7)
[![Arayüz: TR | EN](https://img.shields.io/badge/Aray%C3%BCz-TR%20%7C%20EN-111827.svg)](#%C3%B6zellikler)

**Google Antigravity kullanımın için %100 yerel, bağımlılıksız, müziğe tepkili 9:16 yıl sonu özeti.**

[Canlı İnteraktif Demo](https://yasarabi.github.io/antigravity-recap/) *(tarayıcı içi `JSON` yükleme destekli — verilerin asla cihazından dışarı çıkmaz)*

<br />

<p align="center">
  <img src="assets/screenshots/preview-cover.jpg" width="248" alt="AntiGravity Recap 2026 Kapak — Liquid Glass" />
  &nbsp;&nbsp;
  <img src="assets/screenshots/preview-tokens.jpg" width="248" alt="Token Evreni — Milyarlık bağlam gücü" />
  &nbsp;&nbsp;
  <img src="assets/screenshots/preview-missions.jpg" width="248" alt="Onur Listesi — Unutulmaz görevler" />
</p>

</div>

---

## Özellikler

- **Çift Canlı Tema (`GLASS | TOPO`):** Üst bardan tek tıkla **Apple Keynote / Liquid Glass 2026** (parlak prizmatik aurora + buzlu optik cam) ve **Spotify-2026 Termal Topografik** (koyu ısı haritası çizgileri + film grain) arasında anında geçiş yap.
- **9:16 Dikey Video / Reel Deneyimi (Mobil & PC):** Telefonda tam ekran Story/Reels gibi, bilgisayarda ise ışıklı sinema çerçevesinde akar. Otomatik oynatma çubuğu, sağa/sola dokunarak veya kaydırarak geçiş ve tek tıkla tam **Bento** özet görünümü içerir.
- **Standart Müziğe Tepkili Soundtrack:** Varsayılan olarak `running_toward_the_sun.mp3` parçasıyla birlikte gelir; ışık halkaları ve topografik çizgiler müziğin ritmine göre canlı dans eder. İstersen üstteki `♪` butonundan anında kendi MP3'ünü yükleyebilir, `--music` ile kalıcı gömebilir veya `--no-music` ile dahili ambient synth kullanabilirsin.
- **İnteraktif Sürpriz Tahmin Ekranları:** Yılın zirve projesini ve en çok yazdığın imza kelimeni açılmadan önce tahmin et!
- **365 Günlük Termal Isı Haritası & 24 Saat Sirkadiyen Saat:** En aktif kodlama saatini, en uzun gün serini ve 52 haftalık üretim ritmini görselleştir.
- **3D Holografik Arketip Koleksiyon Kartı:** 2026 istatistiklerinden üretilen, fare/parmak hareketiyle eğilen 3D folyo karakter kartı.
- **Yerleşik PNG Poster Stüdyosu:** `9:16 Story (1080×1920)` veya `16:9 Yatay (1200×675)` formatlarında *Liquid Glass*, *Termal Koyu* veya *Sıcak Kağıt* posterleri tek tıkla indir. Paylaşmadan önce **Gizlilik Modu** ile proje isimlerini anında maskele.
- **Sıfır Bağımlılık & %100 Yerel:** Sadece Python 3 standart kütüphanesiyle çalışır (`pip install` veya `npm install` gerekmez). `~/.gemini/antigravity` klasörünü yalnızca okuma modunda tarar; kişisel `output/` dosyaları `.gitignore` ile korunur.

---

## Hızlı Başlangıç

```bash
git clone https://github.com/YasarAbi/antigravity-recap.git
cd antigravity-recap

# Kendi 2026 özetini oluştur (standart müzikle birlikte tarayıcıda otomatik açılır)
python recap.py

# İngilizce başlatmak için
python recap.py --lang en

# Spotify-2026 Termal Topografik temayla başlatmak için
python recap.py --theme thermal

# Kendi özel MP3 parçanı gömmek için
python recap.py --music "C:\yol\parca.mp3"

# Antigravity kurulu olmadan örnek veriyle denemek için
python recap.py --demo
```

### Komut Satırı Seçenekleri

| Parametre | Varsayılan | Açıklama |
| :--- | :--- | :--- |
| `--year` | `2026` | Analiz edilecek yıl |
| `--lang` | `tr` | Başlangıç arayüz dili (`tr` veya `en`) |
| `--theme` | `liquid` | Başlangıç teması (`liquid` Apple Liquid Glass veya `thermal` Topografik) |
| `--name` | OS kullanıcısı | Özet kartında görünecek özel kullanıcı adı |
| `--music` | Dahili MP3 | Müziğe tepkili oynatma için özel `.mp3`/`.wav`/`.ogg` dosyası |
| `--no-music` | `false` | Standart MP3 yerine dahili Web Audio ambient synth kullanır |
| `--data-dir` | `~/.gemini/antigravity` | Özel Antigravity veri klasörü yolu |
| `--out-dir` | `./output` | Üretilen `.html` ve `.json` dosyalarının kayıt klasörü |
| `--demo` | `false` | Yerleşik örnek veri setiyle demo oluşturur |
| `--no-open` | `false` | Oluşturma sonrası tarayıcıyı otomatik açmaz |
| `--build-docs` | `false` | GitHub Pages için `docs/index.html` demosunu yeniden üretir |

---

## Neleri Analiz Eder?

`~/.gemini/antigravity` klasörünü **salt okunur** modda tarar:
1. `conversation_summaries.db` — sohbetler, ajan adım sayıları, projeler/workspace'ler, tarihler ve subagent çalışmaları.
2. `brain/<id>/.system_generated/logs/transcript.jsonl` — token telemetrisi (girdi, önbellek isabeti, çıktı), araç çağrıları, model kullanımı, içsel düşünme derinliği, aktif maraton süreleri ve prompt DNA'sı.
3. `annotations/*.pbtxt` — okunabilir görev başlıkları.
4. `brain/<id>/` ve `mcp/` — üretilen doküman/görsel çıktıları ve bağlı MCP sunucuları.

---

## Proje Yapısı

```text
antigravity-recap/
├── recap.py                         # Sıfır bağımlılıklı Python 3 analiz ve üretim CLI'ı
├── template/
│   └── recap_template.html          # Çift dilli 9:16 Liquid Glass & Termal Reel + Bento + Poster Stüdyosu
├── docs/
│   ├── index.html                   # GitHub Pages canlı demo sürümü (+ yerel JSON yükleyici)
│   └── running_toward_the_sun.mp3   # Varsayılan müziğe tepkili soundtrack
├── output/                          # Git dışı tutulan kişisel çıktı (recap-2026.html & .json)
├── LICENSE                          # MIT
├── README.md                        # İngilizce dokümantasyon
└── README.tr.md                     # Türkçe dokümantasyon
```

---

## Lisans

MIT — fork'la, özelleştir, 2026 yörüngeni paylaş.
