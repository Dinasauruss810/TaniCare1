import os
import time
import pandas as pd

# ======================================================
#  GRAFIK PEMBUKA TANICARE
# ======================================================

def launchPage():
    grafiti = '''
═══════════════════════════════ TANICARE ═══════════════════════════════

                     SELAMAT DATANG DI TANICARE
 ----------------------------------------------------------------------

                              TANICARE
 ----------------------------------------------------------------------

    Silahkan pilih menu login atau register :
    1. LOGIN CUSTOMER
    2. LOGIN ADMIN
    3. BUAT AKUN BARU

════════════════════════════════════════════════════════════════════════
'''
    print(grafiti)
    input("Tekan ENTER untuk melanjutkan...")
    main()


# ======================================================
#  MEMBUAT FILE CSV JIKA BELUM ADA
# ======================================================

def buat_file():
    if not os.path.exists('users.csv'):
        pd.DataFrame(columns=["Username", "Alamat", "Telepon", "Password", "Role"]).to_csv('users.csv', index=False)


# ======================================================
#  HALAMAN UTAMA
# ======================================================

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("════════════════════════════ MENU UTAMA ════════════════════════════")
    print("1. LOGIN CUSTOMER")
    print("2. LOGIN ADMIN")
    print("3. BUAT AKUN BARU")
    print("═══════════════════════════════════════════════════════════════════")
    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        login_customer()
    elif pilihan == "2":
        login_admin()
    elif pilihan == "3":
        buat_akun()
    else:
        print("Pilihan tidak valid!")
        input("Tekan ENTER untuk kembali...")
        main()


# ======================================================
#  BUAT AKUN
# ======================================================

def buat_akun():
    os.system('cls')
    print("============== BUAT AKUN BARU TANICARE ==============\n")

    df = pd.read_csv('users.csv')

    username = input("Masukkan username baru: ").strip().lower()
    alamat   = input("Masukkan alamat anda: ")
    telp     = input("Masukkan nomor telepon: ")
    password = input("Masukkan password: ")

    if username in df["Username"].values:
        print("\n❌ Username sudah digunakan!")
        input("Tekan ENTER untuk kembali...")
        return buat_akun()

    data_baru = {
        "Username": username,
        "Alamat": alamat,
        "Telepon": telp,
        "Password": password,
        "Role": "customer"
    }

    df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)
    df.to_csv("users.csv", index=False)

    print("\n✅ Akun berhasil dibuat!")
    input("Tekan ENTER untuk kembali ke menu...")
    main()


# ======================================================
#  LOGIN CUSTOMER
# ======================================================

def login_customer():
    os.system('cls')
    print("------------------------------------------------------------")
    print("                         LOGIN CUSTOMER")
    print("------------------------------------------------------------\n")

    df = pd.read_csv("users.csv")

    username = input("Username : ").strip().lower()
    password = input("Password : ").strip().lower()

    if username in df["Username"].values:
        pwd = df.loc[df["Username"] == username, "Password"].values[0]

        if password == pwd:
            print("\n✅ Login berhasil! Selamat datang,", username)
            input("\nTekan ENTER untuk melanjutkan...")
            return
        else:
            print("\n❌ Password salah!")
    else:
        print("\n❌ Username tidak ditemukan!")

    input("\nTekan ENTER untuk coba lagi...")
    login_customer()



# ======================================================
#  LOGIN ADMIN
# ======================================================

def login_admin():
    os.system('cls')
    print("------------------------------------------------------------")
    print("                         LOGIN ADMIN")
    print("------------------------------------------------------------\n")

    username = input("Username : ").strip().lower()
    password = input("Password : ").strip().lower()

    # admin default (bisa kamu ubah)
    if username == "admin" and password == "admin123":
        print("\n✅ Login Admin Berhasil! Selamat datang ADMIN.")
        input("Tekan ENTER untuk masuk ke menu admin...")
        admin_menu()
    else:
        print("\n❌ Username atau password admin salah!")
        input("Tekan ENTER untuk kembali...")
        login_admin()


# ======================================================
#  MENU ADMIN (masih template, bisa kamu isi)
# ======================================================

def admin_menu():
    os.system('cls')
    print("════════════════════════ MENU ADMIN TANICARE ═══════════════════════")
    print("1. LIHAT DATA USER")
    print("2. KEMBALI KE MENU UTAMA")
    print("═══════════════════════════════════════════════════════════════════")

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        df = pd.read_csv("users.csv")
        print("\nDATA USER TANICARE:\n")
        print(df)
        input("\nTekan ENTER untuk kembali...")
        admin_menu()
    else:
        main()


# ======================================================
#  RUN PROGRAM
# ======================================================
buat_file()
launchPage()
