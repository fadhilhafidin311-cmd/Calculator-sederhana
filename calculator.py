print("============ CALCULATOR ============")

try:
    angka1 = float(input("Masukkan angka pertama: "))
    operator = input("Pilih operator (+, -, *, /): ")
    angka2 = float(input("Masukkan angka kedua: "))

    if operator == "+":
        hasil = angka1 + angka2
    elif operator == "-":
        hasil = angka1 - angka2
    elif operator == "*":
        hasil = angka1 * angka2
    elif operator == "/":
        if angka2 == 0:
            print("Error: Tidak bisa dibagi 0.")
            hasil = None
        else:
            hasil = angka1 / angka2
    else:
        print("Operator tidak dikenali.")
        hasil = None

    if hasil is not None:
        print(f"Hasil: {hasil}")

except ValueError:
    print("Error: Harap masukkan angka yang valid.")