# 🔐 Şifre Oluşturucu

Python ile yazılmış, komut satırından çalışan güvenli şifre oluşturucu.
Kriptografik olarak güvenli `secrets` modülünü kullanır, ek bağımlılık gerekmez.

## Özellikler

- Ayarlanabilir uzunluk
- Küçük/büyük harf, rakam ve sembol seçenekleri
- Her seçili türden en az bir karakter garantisi
- Karışan karakterleri (`O`, `0`, `l`, `1`...) hariç tutma
- Tek seferde birden fazla şifre üretme

## Kurulum

```bash
git clone https://github.com/KULLANICI_ADINIZ/password-generator.git
cd password-generator
```

Python 3.6+ gereklidir.

## Kullanım

```bash
python password_generator.py                 # 16 karakterlik şifre
python password_generator.py -l 24           # 24 karakter
python password_generator.py -n 5            # 5 şifre
python password_generator.py --no-symbols    # sembolsüz
python password_generator.py --no-ambiguous  # okunaklı karakterler
```

## Lisans

MIT
