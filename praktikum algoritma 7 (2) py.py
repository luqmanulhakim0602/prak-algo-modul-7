def get_ordinal_suffix(number):
    """
    Fungsi untuk menentukan sufiks (akhiran) bilangan ordinal (st, nd, rd, th).

    Parameter:
    number (int): Bilangan bulat yang akan dikonversi.

    Mengembalikan:
    str: Sufiks ordinal yang sesuai.
    """
    # Menangani angka khusus: 11, 12, 13 yang selalu berakhiran 'th'
    if 10 <= number % 100 <= 20:
        return 'th'
    
    # Menentukan sufiks berdasarkan digit terakhir
    last_digit = number % 10
    
    if last_digit == 1:
        return 'st'
    elif last_digit == 2:
        return 'nd'
    elif last_digit == 3:
        return 'rd'
    else:
        # Default untuk 0, 4, 5, 6, 7, 8, 9
        return 'th'

def format_ordinal_number(number):
    """
    Fungsi untuk memformat bilangan menjadi string ordinal (angka, 'suffix').

    Parameter:
    number (int): Bilangan bulat yang akan diformat.

    Mengembalikan:
    str: String format ordinal, misalnya "(1, 'st')"
    """
    # Jika angka 0, gunakan sufiks 'th' sesuai contoh output
    if number == 0:
        return f"({number}, 'th')"
    
    suffix = get_ordinal_suffix(number)
    return f"({number}, '{suffix}')"

# --- Implementasi Program Utama ---

print("Ordinal Number")
print("ketik 0 untuk menghentikan program")

while True:
    try:
        # Menerima masukan dari pengguna
        input_str = input("masukkan angka: ")
        angka = int(input_str)

        # Kondisi keluar (sesuai contoh output)
        if angka == 0:
            # Menggunakan fungsi untuk memformat output (0, 'th')
            output_format = format_ordinal_number(angka)
            print(output_format)
            print("terima kasih telah menggunakan program saya")
            break
        
        # Panggil fungsi untuk memformat angka yang dimasukkan
        output_format = format_ordinal_number(angka)
        print(output_format)

    except ValueError:
        print("Input tidak valid. Harap masukkan bilangan bulat.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")