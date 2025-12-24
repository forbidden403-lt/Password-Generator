import random
import string

# ===== BANNER =====
banner = r"""
 _____          _     _     _     _             _  _    ___ _____ 
|  ___|__  _ __| |__ (_) __| | __| | ___ _ __  | || |  / _ \___ / 
| |_ / _ \| '__| '_ \| |/ _` |/ _` |/ _ \ '_ \ | || |_| | | ||_ \ 
|  _| (_) | |  | |_) | | (_| | (_| |  __/ | | ||__   _| |_| |__) |
|_|  \___/|_|  |_.__/|_|\__,_|\__,_|\___|_| |_|   |_|  \___/____/ 
                                             |_____|
"""
print(banner)
print("=== PASSWORD GENERATOR ===\n")

# ===== FUNGSI PILIH CHARSET =====
def pilih_charset(pilihan):
    if pilihan == "1":
        return string.ascii_letters + string.digits + string.punctuation  # Huruf besar + kecil + angka + simbol
    elif pilihan == "2":
        return string.ascii_letters + string.punctuation  # Huruf besar + kecil + simbol
    elif pilihan == "3":
        return string.ascii_letters + string.digits  # Huruf besar + kecil + angka
    elif pilihan == "4":
        return string.digits + string.ascii_letters  # Angka + huruf besar + huruf kecil
    elif pilihan == "5":
        return string.ascii_letters + string.digits + string.punctuation  # Semua
    else:
        return None

# ===== FUNGSI PILIH PANJANG =====
def pilih_panjang(pilihan):
    if pilihan == "1":
        return 16
    elif pilihan == "2":
        return 21
    else:
        return None

# ===== MENU =====
total_password = int(input("Masukkan jumlah password yang ingin di-generate: "))

print("\nPilih kombinasi karakter:")
print("1. Simbol + Angka + Huruf Besar + Huruf Kecil")
print("2. Huruf Besar + Simbol + Huruf Kecil")
print("3. Huruf Besar + Angka + Huruf Kecil")
print("4. Angka + Huruf Besar + Huruf Kecil")
print("5. Gunakan semuanya")

char_choice = input("Pilihan (1-5): ")
charset = pilih_charset(char_choice)

if charset is None:
    print("❌ Pilihan karakter tidak valid")
    exit()

print("\nPilih panjang password:")
print("1. 16 karakter")
print("2. 21 karakter")

length_choice = input("Pilihan (1-2): ")
password_length = pilih_panjang(length_choice)

if password_length is None:
    print("❌ Pilihan panjang tidak valid")
    exit()

output_file = f"wordlist_{total_password}.txt"

# ===== GENERATE PASSWORD =====
with open(output_file, "w", encoding="utf-8") as f:
    for i in range(total_password):
        password = ''.join(random.choice(charset) for _ in range(password_length))
        f.write(password + "\n")

        if (i + 1) % 500_000 == 0:
            print(f"[+] Generated {i + 1:,} passwords")

print("\n[✓] Selesai!")
print("File tersimpan:", output_file)
