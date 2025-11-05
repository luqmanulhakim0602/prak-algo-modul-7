def is_prime(number):
    """
    Fungsi untuk memeriksa apakah sebuah angka adalah bilangan prima.
    Menggunakan parameter 'number'.
    """
    # Bilangan prima harus lebih besar dari 1
    if number <= 1:
        return False
    
    # Periksa pembagian dari 2 hingga akar kuadrat dari angka
    # Ini adalah optimasi, karena jika ada faktor yang lebih besar dari akar kuadrat,
    # pasti ada faktor yang lebih kecil dari akar kuadrat.
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False  # Jika habis dibagi, itu bukan bilangan prima
    
    return True  # Jika tidak ditemukan pembagi, itu adalah bilangan prima

def check_number(num_input):
    """
    Fungsi untuk menampilkan hasil pemeriksaan bilangan prima.
    Menggunakan parameter 'num_input'.
    """
    print(f"Masukkan angka: {num_input}")
    if is_prime(num_input):
        print(f"{num_input} adalah bilangan Prima")
    else:
        print(f"{num_input} bukanlah bilangan Prima")

# --- Implementasi Program Utama ---

# 1. Contoh Output 1: Angka Prima (seperti contoh di gambar)
number1 = 3
check_number(number1)

print("-" * 30) # Garis pemisah untuk output

# 2. Contoh Output 2: Angka Bukan Prima (seperti contoh di gambar)
number2 = 4
check_number(number2)

print("-" * 30) # Garis pemisah untuk output

# 3. Contoh Tambahan: Angka yang diinput oleh pengguna (opsional)
try:
    user_input = int(input("Masukkan angka lain untuk diperiksa: "))
    check_number(user_input)
except ValueError:
    print("Input tidak valid. Harap masukkan bilangan bulat.")