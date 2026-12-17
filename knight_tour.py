import argparse
import random
import textwrap

langkahKuda = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))
ukuranPapan = 8
jumlahKotak = ukuranPapan * ukuranPapan
batasLangkah = 100_000


def namaKotak(kotak):
    return f"{chr(ord('a') + kotak[1])}{kotak[0] + 1}"


def kotakDariNama(teks):
    teks = teks.strip().lower()
    if len(teks) == 2 and "a" <= teks[0] <= "h" and "1" <= teks[1] <= "8":
        return int(teks[1]) - 1, ord(teks[0]) - ord("a")
    raise ValueError(f"kotak '{teks}' tidak valid")


def cariTur(awal, tertutup=False, akhir=None):
    dikunjungi = [[False] * ukuranPapan for _ in range(ukuranPapan)]
    jalur = [awal]
    dicoba = 0
    dikunjungi[awal[0]][awal[1]] = True

    def tujuan(kotak):
        r, c = kotak
        return [(r + dr, c + dc) for dr, dc in langkahKuda
                if 0 <= r + dr < ukuranPapan and 0 <= c + dc < ukuranPapan
                and not dikunjungi[r + dr][c + dc]]

    def terhubung(kotak):
        dilihat = [baris[:] for baris in dikunjungi]
        dilihat[kotak[0]][kotak[1]] = True
        tumpukan = [kotak]
        dicapai = 0
        while tumpukan:
            r, c = tumpukan.pop()
            for dr, dc in langkahKuda:
                t = (r + dr, c + dc)
                if 0 <= t[0] < ukuranPapan and 0 <= t[1] < ukuranPapan and not dilihat[t[0]][t[1]]:
                    dilihat[t[0]][t[1]] = True
                    dicapai += 1
                    tumpukan.append(t)
        return dicapai == jumlahKotak - len(jalur)

    def telusuri(kotak):
        nonlocal dicoba
        if len(jalur) == jumlahKotak:
            return True
        kandidat = sorted(tujuan(kotak), key=lambda t: len(tujuan(t)))
        sisa = jumlahKotak - len(jalur)
        if akhir is not None:
            masuk = tujuan(akhir)
            if sisa == 1:
                kandidat = [t for t in kandidat if t == akhir]
            elif sisa > 2 and len(masuk) <= 1:
                kandidat = [] if not masuk else [t for t in kandidat if t != masuk[0]]
            else:
                kandidat = [t for t in kandidat if t != akhir]
        elif tertutup:
            penutup = tujuan(awal)
            if sisa == 1:
                kandidat = [t for t in kandidat if t in penutup]
            elif len(penutup) <= 1:
                kandidat = [] if not penutup else [t for t in kandidat if t != penutup[0]]
        for t in kandidat:
            if dicoba >= batasLangkah:
                return False
            dicoba += 1
            dikunjungi[t[0]][t[1]] = True
            jalur.append(t)
            if terhubung(t) and telusuri(t):
                return True
            dikunjungi[t[0]][t[1]] = False
            jalur.pop()
        return False

    return jalur if telusuri(awal) else None


def papanTeks(jalur):
    nomor = {kotak: i for i, kotak in enumerate(jalur, 1)}
    garis = "  +" + "-" * 25 + "+"
    baris = [garis]
    baris += [f"{r + 1} |" + "".join(f" {nomor[(r, c)]:>2}" for c in range(ukuranPapan)) + " |"
              for r in range(ukuranPapan - 1, -1, -1)]
    baris += [garis, "   " + "".join(f" {chr(ord('a') + c):>2}" for c in range(ukuranPapan))]
    return "\n".join(baris)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", metavar="KOTAK", help="kotak awal, mis. a1")
    parser.add_argument("--end", metavar="KOTAK", help="kotak akhir, mis. e5")
    parser.add_argument("--mode", choices=("open", "closed"), default="open")
    args = parser.parse_args()

    if args.end is not None and (args.start is None or args.mode == "closed"):
        parser.error("--end hanya untuk mode open bersama --start")
    kotak = {}
    for nama, teks in (("awal", args.start), ("akhir", args.end)):
        if teks is not None:
            try:
                kotak[nama] = kotakDariNama(teks)
            except ValueError as err:
                parser.error(str(err))
    awal = kotak.get("awal") or (random.randrange(ukuranPapan), random.randrange(ukuranPapan))
    akhir = kotak.get("akhir")
    if akhir is not None and (awal[0] + awal[1]) % 2 == (akhir[0] + akhir[1]) % 2:
        parser.error("kotak awal dan akhir harus berbeda warna")

    tertutup = args.mode == "closed"
    jalur = cariTur(awal, tertutup, akhir)
    if jalur is None and akhir is not None:
        jalur = cariTur(akhir, False, awal)
        jalur = jalur[::-1] if jalur else None
    print(f"mode {args.mode} | awal {namaKotak(awal)}"
          + (f" | akhir {namaKotak(akhir)}" if akhir is not None else ""))
    if jalur is None:
        print("tidak ditemukan")
        return
    print(papanTeks(jalur))
    rute = [namaKotak(k) for k in jalur] + ([namaKotak(awal)] if tertutup else [])
    print()
    print(textwrap.fill(" -> ".join(rute), width=76))


if __name__ == "__main__":
    main()
