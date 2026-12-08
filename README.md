# agentic-core

[![CI](https://github.com/ozkurtomer/agentic-core/actions/workflows/ci.yml/badge.svg)](https://github.com/ozkurtomer/agentic-core/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-local-000000)
![Gemini](https://img.shields.io/badge/Gemini-API-4285F4?logo=google&logoColor=white)

**Sıfırdan, framework kullanmadan bir yapay zeka ajanı döngüsü.** Model araç ister, aracı *senin kodun* çalıştırır, sonuç geçmişe eklenir, döngü devam eder. Aynı ajan hem yerel **Ollama** modelleriyle hem de **Gemini** ile çalışır.

*A tool-calling AI agent loop built from scratch in plain Python, without any agent framework. The same loop runs on local Ollama models or on Gemini through a small provider abstraction. Code and notes are in Turkish.*

## Ne öğretiyor?

| Dosya | Konu |
|---|---|
| `hello.py`, `deneme_ollama.py` | Modele ilk istek, yerel Ollama |
| `deneme_ollama_sinif.py`, `deneme_saglayici.py` | Sağlayıcıyı sınıfa sarmak |
| `ajan.py` → `ajan_v2.py` → `ajan_v3.py` | Ajan döngüsünün adım adım gelişimi |
| `saglayici.py` | Ollama ve Gemini için ortak arayüz (`cevap_uret`), hata ve yeniden deneme |
| `tekrar.py` | Geçici hatalarda yeniden deneme |
| `NOTLAR.md` | Döngünün ve güvenlik kurallarının özeti |

## Ajan döngüsü

```
soru ─▶ model ─┬─ metin cevap ───────────────▶ kullanıcı
               └─ araç çağrısı ─▶ KOD çalıştırır ─▶ sonuç geçmişe ─▶ model ...
                                                    (en fazla N adım)
```

## Güvenlik kuralları

- Sadece kayıtlı araçlar çalışır (beyaz liste).
- `dosya_oku` yalnızca `calisma_alani/` içini okuyabilir. Kilit açıklamada değil, kodda: `../gizli.txt` gibi denemeler reddedilir (`gizli.txt` bu testi göstermek için konmuş sahte bir dosya).
- Araç hataları programı çökertmez, modele metin olarak döner.
- Adım limiti sonsuz döngüyü durdurur.

Hepsi `tests/` altında test ediliyor, gerçek model çağrısı yapmadan (sahte sağlayıcı ile).

## Çalıştırma

```bash
pip install -r requirements.txt
ollama pull qwen2.5:7b          # yerel model
python ajan_v3.py
```

Gemini kullanmak için `.env.example`'ı `.env` olarak kopyala, anahtarını yaz ve `ajan_v3.py` içindeki Gemini satırını aç.

Testler: `pip install pytest && python -m pytest -q tests`

## Lisans

MIT
