---
slug: index.html
alt: index.html
title: Kuran'daki 19 kodu: hesaplar, tablolar ve programlar
description: Kuran'ın sure ve ayet numaraları, harfleri ve kelimeleri 19 üzerine kuruludur: sure ve ayet numaralarının toplamı 346199 = 19 × 19 × 959, besmele 19 harf, Allah kelimesi 2698 kez. Her sayı Arapça metinden, kendiniz çalıştırabileceğiniz programlarla.
---

# Kuran'daki 19 kodu

Müddessir Suresi'nin 30. ayeti "Üzerinde on dokuz var." der ve hemen ardından gelen ayet, bu sayının ne için verildiğini beş madde hâlinde sayar:

> Biz Cehennemin muhafızları olmaları için melekleri görevlendirdik ve onların sayısını (19’u) da (1) inkârcıları rahatsız etsin, (2) Hristiyanları ve Yahudileri (bunun ilahi bir kutsal yazı olduğuna) ikna etsin, (3) imanlıların imanını güçlendirsin, (4) Hristiyanların, Yahudilerin ve de inananların kalplerinden tüm şüphe izlerini gidersin ve (5) kalplerinde şüphe barındıranları ve inkârcıları ifşa etsin diye tayin ettik; …
> — Kuran 74:31, ayetin ilk bölümü

Birkaç ayet sonra da "Bu, büyük mucizelerden biridir." (74:35) denir.

Kuran'ın 19 üzerine kurulu matematiksel yapısı, inişinden 1406 ay yılı sonra, 1974'te Antlaşma Elçisi Reşad Halife aracılığıyla ortaya çıktı. Aradaki 1406 yıl da 19 × 74'tür. Elçi bu yapıyı *Kuran: Son Ahit* çevirisinin "Büyük Mucizelerden Biri" adlı Ek 1'inde anlatır.

## Bu sayfalarda ne var

İlk sayfalar, sure ve ayet numaralarından kurulan sayıları gösteriyor. Bu sayıları kurmak için Arapça bilmeniz ya da harf saymanız gerekmez, çünkü kullanılan tek bilgi her surenin kaç ayet olduğudur ve bunu elinizdeki her Kuran'da, her surenin son ayet numarasına bakarak görebilirsiniz. Öteki sayfalar ise Ek 1'in yaptığı gibi Arapça metindeki harfleri ve kelimeleri sayıyor: besmelenin 19 harfi, başlangıç harflerinin kendi surelerinde kaç kez geçtiği, Allah kelimesi ve Ek 24'ün Sure 9'un sonuyla ilgili kanıtları.

Kuran 114 suredir ve numaralı ayetlerinin sayısı 6234'tür; buna numara almayan 112 besmele eklenince 6346 olur, bu da 19 × 334'tür.

Bugün elimizdeki Arapça metinlerde, örneğin bu sayfalardaki hesaplarda kullanılan Tanzil metninde, Sure 9 (Tevbe Suresi) 129 ayettir. Elçi Ek 24'te bu surenin sonundaki iki cümlenin Peygamber'in ölümünden on dokuz yıl sonra eklendiğini anlatır ve Kuran'ın matematiksel kodunun yalnızca bu iki cümleyi, 9:128-129'u reddettiğini yazar. Sure 9'u 127 ayet saydığımızda bu sayfalardaki sonuçlar 19'un katıdır. 9:128-129'u da saydığımızda bu sayıların birçoğu değişir ve değişen sayıların hiçbiri 19'un katı olarak kalmaz.

## Sayfalar

Sure ve ayet numaraları:

- [346199: sure numaraları, ayet sayıları ve ayet numaralarının toplamı](346199.html)
- [12692 basamaklı sayı: Kuran'ın bütün ayet numaraları yan yana](12692-basamak.html)
- [Ek 1'deki uzun sayıların hepsi bir arada](uzun-sayilar.html)

Harfler ve kelimeler:

- [Besmele 19 harftir: basit gerçekler](basit-gercekler.html)
- [Başlangıç harfleri: Kaf, Sad, Nun, Ya Sin, Ha Mim ve ötekiler](baslangic-harfleri.html)
- [Allah kelimesi ve besmelenin dört kelimesi](allah-kelimesi.html)
- [Sure 9'un sonundaki iki cümle, 9:128-129](sure-9-son-iki-cumle.html)

## Kendiniz hesaplayın

Bu sayfalardaki sayıları iki kısa programla kendi bilgisayarınızda kurabilirsiniz.

### Sure ve ayet numaraları

İlk program, Tanzil'in "Simple Clean" metninden her surenin kaç ayet olduğunu okur, Sure 9'u 127 ayet sayar, sayıları Ek 1'de anlatıldığı gibi kurar ve her birinin 19'a bölümünden kalanı yazar. Kalanı okulda öğrendiğimiz uzun bölmeyle, soldan sağa basamak basamak bulduğu için on iki binden fazla basamaklı sayılarda bile bir saniye sürmez.

1. Bilgisayarınıza Python 3 kurun.
2. [tanzil.net/download](https://tanzil.net/download/) adresinden "Simple Clean" metnini "Text" biçiminde indirin.
3. [sure_ayet.py](../code/sure_ayet.py) dosyasını aynı klasöre kaydedip çalıştırın: `python3 sure_ayet.py quran-simple-clean.txt`
4. Sure 9'u 129 ayet sayan hesabı görmek için komutun sonuna 129 ekleyin: `python3 sure_ayet.py quran-simple-clean.txt 129`

Program, Sure 9'u 127 ayet sayınca şunu yazar:

{{output_127}}

Sure 9'u 129 ayet sayınca da şunu:

{{output_129}}

Her surenin ayet sayısı [verse-counts.txt](../data/verse-counts.txt) dosyasında, uzun sayıların tamamı da [uzun sayılar](uzun-sayilar.html) sayfasındaki bağlantılarda.

### Harf ve kelime sayıları

İkinci program, harfleri ve kelimeleri Tanzil'in "Uthmani" metninde, yani Ek 1'deki sayımların dayandığı eski yazımda sayar; Kuran'da geçen sayıları ise "Simple Clean" metninden alır. Her sayımın sonucunu ve 19'a bölümünden kalanı, Sure 9'u 127 ayet sayarak yazar.

1. [tanzil.net/download](https://tanzil.net/download/) adresinden "Uthmani" metnini "Text" biçiminde, öteki seçenekleri değiştirmeden indirin; "Simple Clean" metnini de yukarıdaki gibi.
2. [sayimlar.py](../code/sayimlar.py) dosyasını aynı klasöre kaydedip çalıştırın: `python3 sayimlar.py quran-uthmani.txt quran-simple-clean.txt`
3. 9:128-129'u da saymak için komutun sonuna 129 ekleyin: `python3 sayimlar.py quran-uthmani.txt quran-simple-clean.txt 129`

Program şöyle sayar:

- Sure 9'un ayet sayısı 127'dir: 129 eklemediğiniz sürece 9:128-129 sayılmaz.
- Sure 1 ve 9 dışındaki her sureyi açan besmele numara almaz; o surenin harflerine katılır, kelimelerine katılmaz.
- Yalnızca yazılı harfler sayılır: hareke, küçük "hançer" elif, durak işaretleri ve uzatma çizgisi sayılmaz.
- Te merbûta He sayılır; Ya, ي, ى ve ئ harflerinden her biridir.
- Metin bir Sad harfinin üstüne küçük bir Sin koyduğunda, örneğin 7:69'daki "bastaten" kelimesinde, harf Sin sayılır.
- Sure 68'i açan Nun, Nun-Vav-Nun diye yazıldığı için iki Nun sayılır.
- "İsm" (isim), tam yazıldığı yerlerde sayılır: ism, bi-ism, el-ism.
- Allah kelimesi Arapçadaki bütün biçimleriyle sayılır: Allah, vallahi, billahi, lillahi, ve-lillahi, tallahi, fe-llahu, fe-lillahi, e-allahu, e-billahi, ve-tallahi.
- Olumsuzluk kelimesi (lâ, lem, len; ve- ya da fe- ile birlikte; ve ellâ), olumsuzladığı kelimeyle birlikte tek kelime sayılır.

Programın yazdıkları, Sure 9'u 127 ayet sayınca [sayimlar-127.txt](../data/sayimlar-127.txt), 9:128-129 da sayılınca [sayimlar-129.txt](../data/sayimlar-129.txt) dosyasında. İki Tanzil metni de değiştirilmeden [GitHub deposunda](https://github.com/ahmetunaz/signs-19/tree/main/data) duruyor.

## Kaynaklar

- *Kuran: Son Ahit*, Ek 1: Büyük Mucizelerden Biri; Ek 24: Kuran'dan İki Sahte Ayet Çıkarıldı; 74:1 dipnotu.
- Kuran'ın Arapça metni: Tanzil Projesi, "Simple Clean" ve "Uthmani" metinleri, Creative Commons Attribution 3.0 lisansıyla, [tanzil.net](https://tanzil.net).
