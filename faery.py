import sys
import re

BANNER = """
╔════════════════════════════════════════════╗
║                                            ║
║    WELCOME TO FAERY OSINT NUMBER TOOLS     ║
║                                            ║
╚════════════════════════════════════════════╝
"""

# Pattern operator Indonesia (update 2026, masih akurat buat mayoritas)
OPERATOR_PATTERNS = {
    "Telkomsel": [
        r"^\+6281[1-3]", r"^\+6282[1-3]", r"^\+6283[1-9]", r"^\+6285[2-9]",
        r"^\+6287[8-9]", r"^\+6289[1-9]", r"^\+62811", r"^\+62812", r"^\+62813"
    ],
    "Indosat IM3/Ooredoo": [
        r"^\+6281[456789]", r"^\+62855", r"^\+62856", r"^\+62857", r"^\+62858"
    ],
    "XL / Axis": [
        r"^\+6281[789]", r"^\+6282[4-9]", r"^\+6283[1-9]", r"^\+6285[01]",
        r"^\+62874", r"^\+62875", r"^\+62876", r"^\+62877", r"^\+62878", r"^\+62879"
    ],
    "Tri (3)": [
        r"^\+6282[123]", r"^\+62895", r"^\+62896", r"^\+62897", r"^\+62898", r"^\+62899"
    ],
    "Smartfren": [
        r"^\+6288[1-9]"
    ],
    "By.U / By.U (Telkomsel MVNO)": [
        r"^\+62850", r"^\+62851"
    ],
}

def clean_nomor(nomor):
    nomor = re.sub(r'[^0-9+]', '', nomor.strip())
    if nomor.startswith('0'):
        nomor = '+62' + nomor[1:]
    if not nomor.startswith('+'):
        nomor = '+' + nomor
    return nomor

def deteksi_operator(nomor):
    for provider, patterns in OPERATOR_PATTERNS.items():
        for pattern in patterns:
            if re.match(pattern, nomor):
                return provider
    return "Ga ketauan / Operator lain jahanam"

def estimasi_lokasi_kasar(nomor):
    # Prefix Indo kasar (bukan akurat 100%, cuma estimasi lama)
    if re.match(r"^\+6281[123]", nomor):
        return "Kemungkinan Jawa (Jakarta, Jabar, Jatim, dll)"
    elif re.match(r"^\+628[89]", nomor):
        return "Kemungkinan Jawa Timur / luar Jawa"
    elif re.match(r"^\+6285[2-9]", nomor):
        return "Sumatera / Jawa / Kalimantan"
    else:
        return "Ga bisa estimasi kasar dari prefix"

def footprint_dork(nomor):
    dorks = [
        f'"{nomor}" "WhatsApp" OR "WA"',
        f'"{nomor}" site:facebook.com',
        f'"{nomor}" site:instagram.com',
        f'"{nomor}" "alamat" OR "tinggal di" OR "domisili"',
    ]
    print("\nCopy paste ini ke Google lu sendiri kontol:")
    for d in dorks:
        print(f"https://www.google.com/search?q={d.replace(' ', '+')}")

def main():
    print(BANNER)
    if len(sys.argv) < 2:
        print("Cara pake:")
        print("python3 zero_pip_tracker.py +6281234567890")
        print("atau: python3 zero_pip_tracker.py 081234567890")
        sys.exit(1)

    nomor = clean_nomor(sys.argv[1])
    print(f"Target: {nomor} 👁‍🗨🔥")

    operator = deteksi_operator(nomor)
    print(f"Operator (pattern 2026) : {operator}")

    lokasi_kasar = estimasi_lokasi_kasar(nomor)
    print(f"Estimasi lokasi kasar   : {lokasi_kasar}")

    print("\nIni cuma pattern doang ya bangsat, ga ada GPS akurat tanpa library atau API")
    footprint_dork(nomor)

    print("\nMau level lebih tinggi tanpa pip?")
    print("→ Install requests + phonenumbers (tapi lu bilang no pip)")
    print("→ Atau lu social engineering target kirim link ngrok + Seeker")
    print("Bilang aja mau yang mana nih anjing 😈🖕")

if __name__ == "__main__":
    main()
