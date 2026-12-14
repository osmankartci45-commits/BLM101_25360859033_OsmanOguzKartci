# BLM101 - Mini CPU Akümülatör Simülatörü
# Fetch -> Decode -> Execute

# Kullanıcıdan komutları alır ve kontrol eder.
def komutlari_al():
    bellek = []

    while True:
        try:
            adet = int(input("Kaç komut gireceksiniz? (3 veya 4): "))
            if adet in [3, 4]:
                break
            print("Lütfen 3 veya 4 girin.")
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")

    print("\nKomutlar: LOAD X, ADD X, SUB X, MUL X, HALT")

    for i in range(adet):
        while True:
            komut = input(f"{i + 1}. komut: ").strip().upper()
            parcalar = komut.split()

            if len(parcalar) == 1 and parcalar[0] == "HALT":
                if i == adet - 1:
                    bellek.append("HALT")
                    break
                print("HALT son komut olmalıdır.")
                continue

            if len(parcalar) != 2:
                print("Hatalı komut! Örnek: ADD 5")
                continue

            islem, deger = parcalar

            if islem not in ["LOAD", "ADD", "SUB", "MUL"]:
                print("Bilinmeyen işlem!")
                continue

            try:
                int(deger)
            except ValueError:
                print("Komutun yanındaki değer sayı olmalıdır.")
                continue

            if i == adet - 1:
                print("Son komut HALT olmalıdır.")
                continue

            bellek.append(komut)
            break

    return bellek


# Bellekten sıradaki komutu getirir.
def fetch(bellek, pc):
    komut = bellek[pc]
    pc += 1
    return komut, pc


# Komutu işlem ve sayı olarak çözer.
def decode(komut):
    parcalar = komut.split()
    islem = parcalar[0]

    if islem == "HALT":
        return islem, None

    sayi = int(parcalar[1])
    return islem, sayi


# Komutu akümülatör üzerinde çalıştırır.
def execute(islem, sayi, acc):
    if islem == "LOAD":
        acc = sayi
    elif islem == "ADD":
        acc += sayi
    elif islem == "SUB":
        acc -= sayi
    elif islem == "MUL":
        acc *= sayi

    return acc


# Ana CPU simülasyonunu çalıştırır.
def cpu_calistir(bellek):
    pc = 0
    acc = 0
    adim = 1

    print("\n========== CPU ÇALIŞIYOR ==========")

    while pc < len(bellek):

        print(f"\n--- Adım {adim} ---")

        # FETCH
        ir, pc = fetch(bellek, pc)
        print(f"FETCH: Komut getirildi -> {ir}")

        # DECODE
        islem, sayi = decode(ir)

        if sayi is None:
            print("DECODE: HALT komutu çözüldü.")
            print(f"EXECUTE: Program durduruluyor.")
            print(f"PC: {pc} | Akümülatör: {acc}")
            break

        print(f"DECODE: İşlem = {islem}, Sayı = {sayi}")

        # EXECUTE
        acc = execute(islem, sayi, acc)
        print(f"EXECUTE: {islem} işlemi gerçekleştirildi.")

        print(f"PC: {pc} | Akümülatör: {acc}")

        adim += 1

    print("\n========== CPU DURDURULDU ==========")


# Programın başlangıç noktası.
def main():
    print("MINI CPU AKÜMÜLATÖR SİMÜLATÖRÜ")

    bellek = komutlari_al()
    cpu_calistir(bellek)


if __name__ == "__main__":
    main()
