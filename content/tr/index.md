---
slug: index.html
alt: index.html
title: Kuran'daki 19 kodu: sure ve ayet numaraları
description: Kuran'ın sure ve ayet numaralarından kurulan 346199 ve 12692 basamaklı sayı gibi sayılar, Sure 9'u 127 ayet saydığımızda 19'un katıdır. Hesaplar, tablolar ve kendiniz çalıştırabileceğiniz program.
---

# Kuran'daki 19 kodu: sure ve ayet numaraları

Müddessir Suresi'nin 30. ayeti "Üzerinde on dokuz var." der ve hemen ardından gelen ayet, bu sayının ne için verildiğini beş madde hâlinde sayar:

> Biz Cehennemin muhafızları olmaları için melekleri görevlendirdik ve onların sayısını (19’u) da (1) inkârcıları rahatsız etsin, (2) Hristiyanları ve Yahudileri (bunun ilahi bir kutsal yazı olduğuna) ikna etsin, (3) imanlıların imanını güçlendirsin, (4) Hristiyanların, Yahudilerin ve de inananların kalplerinden tüm şüphe izlerini gidersin ve (5) kalplerinde şüphe barındıranları ve inkârcıları ifşa etsin diye tayin ettik; …
> — Kuran 74:31, ayetin ilk bölümü

Birkaç ayet sonra da "Bu, büyük mucizelerden biridir." (74:35) denir.

Kuran'ın 19 üzerine kurulu matematiksel yapısı, inişinden 1406 ay yılı sonra, 1974'te Antlaşma Elçisi Reşad Halife aracılığıyla ortaya çıktı. Aradaki 1406 yıl da 19 × 74'tür. Elçi bu yapıyı *Kuran: Son Ahit* çevirisinin "Büyük Mucizelerden Biri" adlı Ek 1'inde anlatır.

## Neden sure ve ayet numaraları

Bu sayfalar o yapının bir bölümünü, sure ve ayet numaralarından kurulan sayıları gösteriyor. Bu sayıları kurmak için Arapça bilmeniz ya da harf saymanız gerekmez, çünkü kullanılan tek bilgi her surenin kaç ayet olduğudur ve bunu elinizdeki her Kuran'da, her surenin son ayet numarasına bakarak görebilirsiniz.

Kuran 114 suredir ve numaralı ayetlerinin sayısı 6234'tür; buna numara almayan 112 besmele eklenince 6346 olur, bu da 19 × 334'tür.

Bugün elimizdeki Arapça metinlerde, örneğin bu sayfalardaki hesaplarda kullanılan Tanzil metninde, Sure 9 (Tevbe Suresi) 129 ayettir. Elçi Ek 24'te bu surenin sonundaki iki cümlenin Peygamber'in ölümünden on dokuz yıl sonra eklendiğini anlatır ve Kuran'ın matematiksel kodunun yalnızca bu iki cümleyi, 9:128-129'u reddettiğini yazar. Sure 9'u 127 ayet saydığımızda bu sayfalardaki sayıların hepsi 19'un katıdır; 129 ayet saydığımızda ise hiçbiri 19'un katı değildir.

## Sayfalar

- [346199: sure numaraları, ayet sayıları ve ayet numaralarının toplamı](346199.html)
- [12692 basamaklı sayı: Kuran'ın bütün ayet numaraları yan yana](12692-basamak.html)
- [Ek 1'deki uzun sayıların hepsi bir arada](uzun-sayilar.html)

## Kendiniz hesaplayın

Bu sayfalardaki her sayıyı kısa bir programla kendi bilgisayarınızda kurabilirsiniz. Program, Tanzil'in "Simple Clean" metninden her surenin kaç ayet olduğunu okur, Sure 9'u 127 ayet sayar, sayıları Ek 1'de anlatıldığı gibi kurar ve her birinin 19'a bölümünden kalanı yazar. Kalanı okulda öğrendiğimiz uzun bölmeyle, soldan sağa basamak basamak bulduğu için on iki binden fazla basamaklı sayılarda bile bir saniye sürmez.

1. Bilgisayarınıza Python 3 kurun.
2. [tanzil.net/download](https://tanzil.net/download/) adresinden "Simple Clean" metnini "Text" biçiminde indirin.
3. [sure_ayet.py](../code/sure_ayet.py) dosyasını aynı klasöre kaydedip çalıştırın: `python3 sure_ayet.py quran-simple-clean.txt`
4. Sure 9'u 129 ayet sayan hesabı görmek için komutun sonuna 129 ekleyin: `python3 sure_ayet.py quran-simple-clean.txt 129`

Program, Sure 9'u 127 ayet sayınca şunu yazar:

{{output_127}}

Sure 9'u 129 ayet sayınca da şunu:

{{output_129}}

Her surenin ayet sayısı [verse-counts.txt](../data/verse-counts.txt) dosyasında, uzun sayıların tamamı da [uzun sayılar](uzun-sayilar.html) sayfasındaki bağlantılarda.

## Kaynaklar

- *Kuran: Son Ahit*, Ek 1: Büyük Mucizelerden Biri; Ek 24: Kuran'dan İki Sahte Ayet Çıkarıldı; 74:1 dipnotu.
- Kuran'ın Arapça metni: Tanzil Projesi, "Simple Clean" metni, Creative Commons Attribution 3.0 lisansıyla, [tanzil.net](https://tanzil.net).
