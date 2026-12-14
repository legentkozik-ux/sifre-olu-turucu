#!/usr/bin/env python3
"""Güvenli şifre oluşturucu (CLI).

Kriptografik olarak güvenli `secrets` modülünü kullanır.
"""
import argparse
import secrets
import string

AMBIGUOUS = "O0oIl1|`'\""


def generate_password(length=16, lower=True, upper=True, digits=True,
                      symbols=True, exclude_ambiguous=False):
    pools = []
    if lower:
        pools.append(string.ascii_lowercase)
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append("!@#$%^&*()-_=+[]{};:,.<>?/~")

    if exclude_ambiguous:
        pools = ["".join(c for c in p if c not in AMBIGUOUS) for p in pools]

    if not pools:
        raise ValueError("En az bir karakter türü seçilmelidir.")
    if length < len(pools):
        raise ValueError(f"Uzunluk en az {len(pools)} olmalıdır.")

    # Her seçili türden en az bir karakter garanti edilir
    chars = [secrets.choice(p) for p in pools]
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main():
    parser = argparse.ArgumentParser(description="Güvenli şifre oluşturucu")
    parser.add_argument("-l", "--length", type=int, default=16, help="Şifre uzunluğu (varsayılan: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="Kaç şifre üretilsin (varsayılan: 1)")
    parser.add_argument("--no-lower", action="store_true", help="Küçük harf kullanma")
    parser.add_argument("--no-upper", action="store_true", help="Büyük harf kullanma")
    parser.add_argument("--no-digits", action="store_true", help="Rakam kullanma")
    parser.add_argument("--no-symbols", action="store_true", help="Sembol kullanma")
    parser.add_argument("--no-ambiguous", action="store_true", help="Karışan karakterleri (O,0,l,1...) hariç tut")
    args = parser.parse_args()

    try:
        for _ in range(args.count):
            print(generate_password(
                args.length,
                lower=not args.no_lower,
                upper=not args.no_upper,
                digits=not args.no_digits,
                symbols=not args.no_symbols,
                exclude_ambiguous=args.no_ambiguous,
            ))
    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
