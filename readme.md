# Tugas Praktikum 3 "The Knight's Tour"

## Penjelasan Singkat

Problem The Knight's Tour adalah bagaimana cara membuat sebuah bidak kuda yang diletakkan pada sembarang kotak berpindah dengan gerakan kuda untuk mengunjungi setiap kotak papan catur 8x8 tepat satu kali. Ada dua jenis perjalanan, yaitu open tour perjalanan yang boleh berakhir di kotak mana pun, dan closed tour perjalanan yang berakhir pada kotak yang dapat dicapai kuda dengan satu langkah dari kotak awal. Misalnya, dari kotak a1 kuda dapat berpindah ke b3 atau c2, lalu dari kotak itu berpindah lagi ke kotak yang belum dikunjungi, dan seterusnya sampai ke-64 kotak habis dikunjungi.

Output program berupa papan yang tiap kotaknya berisi nomor langkah, lalu urutan perjalanan kuda dari kotak pertama sampai kotak ke-64.

### Case 1: Manual Input
`Kotak awal yang dimasukkan: a1`

```
$ python3 knight_tour.py --start a1
mode open | awal a1
  +-------------------------+
8 | 16 31 12 51 26 29 10 63 |
7 | 13 50 15 30 11 64 25 28 |
6 | 32 17 52 47 54 27 62  9 |
5 | 49 14 55 36 61 38 45 24 |
4 | 18 33 48 53 46 59  8 39 |
3 |  3 56 35 60 37 42 23 44 |
2 | 34 19  2  5 58 21 40  7 |
1 |  1  4 57 20 41  6 43 22 |
  +-------------------------+
     a  b  c  d  e  f  g  h

a1 -> c2 -> a3 -> b1 -> d2 -> f1 -> h2 -> g4 -> h6 -> g8 -> e7 -> c8 -> a7
-> b5 -> c7 -> a8 -> b6 -> a4 -> b2 -> d1 -> f2 -> h1 -> g3 -> h5 -> g7 ->
e8 -> f6 -> h7 -> f8 -> d7 -> b8 -> a6 -> b4 -> a2 -> c3 -> d5 -> e3 -> f5
-> h4 -> g2 -> e1 -> f3 -> g1 -> h3 -> g5 -> e4 -> d6 -> c4 -> a5 -> b7 ->
d8 -> c6 -> d4 -> e6 -> c5 -> b3 -> c1 -> e2 -> f4 -> d3 -> e5 -> g6 -> h8
-> f7
```

#### Subcase: Closed Tour
`Kotak akhir b3 menyerang kotak awal a1`

```
$ python3 knight_tour.py --start a1 --mode closed
mode closed | awal a1
  +-------------------------+
8 | 16 31 12 51 26 29 10 59 |
7 | 13 50 15 30 11 58 25 28 |
6 | 32 17 52 47 54 27 60  9 |
5 | 49 14 55 36 57 38 45 24 |
4 | 18 33 48 53 46 61  8 39 |
3 |  3 64 35 56 37 42 23 44 |
2 | 34 19  2  5 62 21 40  7 |
1 |  1  4 63 20 41  6 43 22 |
  +-------------------------+
     a  b  c  d  e  f  g  h

a1 -> c2 -> a3 -> b1 -> d2 -> f1 -> h2 -> g4 -> h6 -> g8 -> e7 -> c8 -> a7
-> b5 -> c7 -> a8 -> b6 -> a4 -> b2 -> d1 -> f2 -> h1 -> g3 -> h5 -> g7 ->
e8 -> f6 -> h7 -> f8 -> d7 -> b8 -> a6 -> b4 -> a2 -> c3 -> d5 -> e3 -> f5
-> h4 -> g2 -> e1 -> f3 -> g1 -> h3 -> g5 -> e4 -> d6 -> c4 -> a5 -> b7 ->
d8 -> c6 -> d4 -> e6 -> c5 -> d3 -> e5 -> f7 -> h8 -> g6 -> f4 -> e2 -> c1
-> b3 -> a1
```

#### Subcase: Kotak Akhir Ditentukan
`Kotak akhir yang dimasukkan: e5`

```
$ python3 knight_tour.py --start e8 --end e5
mode open | awal e8 | akhir e5
  +-------------------------+
8 | 51 14 35 32  1 16 19 42 |
7 | 34 31 50 15 36 41  2 17 |
6 | 13 52 33 40 49 18 43 20 |
5 | 30 39 48 55 64 37 46  3 |
4 | 53 12 63 38 47 56 21 44 |
3 | 26 29 54 59 62 45  4  7 |
2 | 11 60 27 24  9  6 57 22 |
1 | 28 25 10 61 58 23  8  5 |
  +-------------------------+
     a  b  c  d  e  f  g  h

e8 -> g7 -> h5 -> g3 -> h1 -> f2 -> h3 -> g1 -> e2 -> c1 -> a2 -> b4 -> a6
-> b8 -> d7 -> f8 -> h7 -> f6 -> g8 -> h6 -> g4 -> h2 -> f1 -> d2 -> b1 ->
a3 -> c2 -> a1 -> b3 -> a5 -> b7 -> d8 -> c6 -> a7 -> c8 -> e7 -> f5 -> d4
-> b5 -> d6 -> f7 -> h8 -> g6 -> h4 -> f3 -> g5 -> e4 -> c5 -> e6 -> c7 ->
a8 -> b6 -> a4 -> c3 -> d5 -> f4 -> g2 -> e1 -> d3 -> b2 -> d1 -> e3 -> c4
-> e5
```

### Case 2: Random Input

Kotak awal dipilih acak, sehingga hasilnya berbeda setiap kali dijalankan.

```
$ python3 knight_tour.py
mode open | awal c6
  +-------------------------+
8 | 15  2 27 36 17 12 21 24 |
7 | 28 37 16 13 26 23 18 11 |
6 |  3 14  1 44 35 20 25 22 |
5 | 38 29 54 33 46 43 10 19 |
4 | 55  4 45 42 61 34 47 50 |
3 | 30 39 32 53 58 49 64  9 |
2 |  5 56 41 60  7 62 51 48 |
1 | 40 31  6 57 52 59  8 63 |
  +-------------------------+
     a  b  c  d  e  f  g  h

c6 -> b8 -> a6 -> b4 -> a2 -> c1 -> e2 -> g1 -> h3 -> g5 -> h7 -> f8 -> d7
-> b6 -> a8 -> c7 -> e8 -> g7 -> h5 -> f6 -> g8 -> h6 -> f7 -> h8 -> g6 ->
e7 -> c8 -> a7 -> b5 -> a3 -> b1 -> c3 -> d5 -> f4 -> e6 -> d8 -> b7 -> a5
-> b3 -> a1 -> c2 -> d4 -> f5 -> d6 -> c4 -> e5 -> g4 -> h2 -> f3 -> h4 ->
g2 -> e1 -> d3 -> c5 -> a4 -> b2 -> d1 -> e3 -> f1 -> d2 -> e4 -> f2 -> h1
-> g3
```
