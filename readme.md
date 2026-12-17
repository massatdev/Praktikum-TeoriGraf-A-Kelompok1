# Tugas Praktikum 1 "Largest Monotonically Increasing Subsequence"

## Penjelasan Singkat

Problem Largest/Longest Monotonically Increasing Subsequence adalah pertanyaan bagaimana cara mencari subsequence terpanjang dari sebuah array integer yang isinya naik secara berurutan. Subsequence sebuah array adalah potongan dari sebuah array yang diambil tanpa mengubah urutannya. Misal, dari array [1, 2, 3], kita bisa mengambil subsequence {[1, 2], [2, 3], [1, 3]}.

Problem ini secara naif bisa diselesaikan dengan bruteforce. Namun karena costnya yang tinggi (setiap array dapat memiliki 2^n subsequence), maka approach yang digunakan di sini adalah DP dengan graf berarah yang vectornya adalah elemen di dalam array dan edgenya adalah hubungan suatu elemen dengan elemen yang mendahuluinya di subsequence.

## Cara Penggunaan

Jalankan LongestMISubsequence.exe

### Case 1: Manual Input
`Array yang ingin dimasukkan: [1, 2, 3, 3, 5]`

```
=== Largest Monotonically Increasing Subsequence ===
Input: [1] manual  [2] random :
> 1
Jumlah elemen:
> 5
Masukkan 5 angka:
> 1 2 3 3 5
Array: 1 2 3 3 5
Strictly increasing? (y/n):
> y
Tabel DP: 1 2 3 3 4
Panjang LMIS: 4
Semua LMIS (1):
1 2 3 5
```

#### Subcase: Not Strictly Increasing

```
=== Largest Monotonically Increasing Subsequence ===
Input: [1] manual  [2] random :
> 1
Jumlah elemen:
> 5
Masukkan 5 angka:
> 1 2 3 3 5
Array: 1 2 3 3 5
Strictly increasing? (y/n):
> n
Tabel DP: 1 2 3 3 4
Panjang LMIS: 5
Semua LMIS (1):
1 2 3 3 5
```

### Case 2: Random Input

```
=== Largest Monotonically Increasing Subsequence ===
Input: [1] manual  [2] random :
> 2
Jumlah elemen:
> 5
Array: 33 29 63 69 80
Strictly increasing? (y/n): 
> y
Tabel DP: 1 1 2 3 4
Panjang LMIS: 4
Semua LMIS (2):
29 63 69 80 
33 63 69 80 
```