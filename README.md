# BLM101 Dönem Projesi - Mini CPU Akümülatör Simülatörü

## 1. Öğrenci Bilgileri

- **Ad Soyad:** Osman Oğuz Kartçı
- **Öğrenci Numarası:** 25360859033
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
- **Proje Grubu:** 4. Grup
- **Proje Konusu:** Makine Döngüsü ve Akümülatör CPU Simülatörü

## 2. Proje Hakkında

Bu projede Python programlama dili kullanılarak basit bir CPU (Merkezi İşlem Birimi) simülatörü hazırlanmıştır.

Program, kullanıcının girdiği komutları sırayla çalıştırır. İşlemcinin çalışma mantığında kullanılan Fetch, Decode ve Execute aşamalarını simüle eder.

Programda işlemler Akümülatör (ACC) adı verilen bir değişken üzerinde gerçekleştirilir.

## 3. Kullanılan Komutlar

Programda beş temel komut vardır:

| Komut | Açıklama |
|---|---|
| LOAD X | Akümülatöre verilen sayıyı yükler. |
| ADD X | Akümülatördeki sayıya verilen sayıyı ekler. |
| SUB X | Akümülatörden verilen sayıyı çıkarır. |
| MUL X | Akümülatördeki sayıyı verilen sayıyla çarpar. |
| HALT | Programın çalışmasını durdurur. |

## 4. Programın Çalışma Mantığı

Program üç temel aşamadan oluşur:

### Fetch (Komutu Getir)

Bellekte bulunan sıradaki komut alınır. Program Sayacı (PC) bir artırılır.

### Decode (Komutu Çöz)

Getirilen komut incelenir. Hangi işlemin yapılacağı ve kullanılacak sayı belirlenir.

### Execute (Komutu Yürüt)

Belirlenen işlem Akümülatör (ACC) üzerinde gerçekleştirilir. İşlem tamamlandıktan sonra PC ve ACC değerleri ekrana yazdırılır.

Bu üç aşama, bellekteki komutlar bitene veya HALT komutu çalıştırılana kadar tekrar eder.

## 5. Kullanılan Değişkenler

- **PC (Program Counter):** Bellekte sıradaki komutun konumunu tutar.
- **ACC (Accumulator):** İşlem sonuçlarını tutar.
- **IR (Instruction Register):** O anda getirilen komutu tutar.
- **Bellek (Memory):** Kullanıcının girdiği komutları bir liste içinde saklar.

## 6. Programın Çalıştırılması

Programı çalıştırmak için bilgisayarda Python 3 kurulu olmalıdır.

Terminal veya komut satırında proje klasörüne girilerek aşağıdaki komut çalıştırılır:

```
python src/cpu_simulator.py
```

Program kullanıcıdan 3 veya 4 komut girmesini ister. HALT komutu son komut olarak girilmelidir.

## 7. Örnek Kullanım

Kullanıcı aşağıdaki komutları girebilir:

```
LOAD 10
ADD 5
SUB 3
HALT
```

Programın işlem sonucunda göstereceği değerler:

| Komut | PC | Akümülatör (ACC) |
|---|---|---|
| LOAD 10 | 1 | 10 |
| ADD 5 | 2 | 15 |
| SUB 3 | 3 | 12 |
| HALT | 4 | 12 |

Program sonunda akümülatör değeri 12 olur ve CPU simülasyonu durur.

## 8. Kullanılan Python Konuları

Bu projede aşağıdaki Python konularından yararlanılmıştır:

- Değişkenler ve veri tipleri
- Listeler
- if, elif ve else koşulları
- for ve while döngüleri
- Fonksiyonlar
- Kullanıcıdan veri alma (input)
- Ekrana çıktı verme (print)
- Hata kontrolü (try-except)

## 9. Proje Dosyaları

- **src/cpu_simulator.py:** Python kaynak kodu
- **sunum.pdf:** 26 sayfalık proje sunumu
- **README.md:** Proje açıklaması

## 10. Sonuç

Bu proje sayesinde bir işlemcinin komutları nasıl çalıştırdığı, Program Sayacı (PC), Komut Yazmacı (IR) ve Akümülatör (ACC) kavramlarının görevleri ve Fetch, Decode, Execute aşamaları uygulamalı olarak öğrenilmiştir.
