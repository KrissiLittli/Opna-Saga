# Færið og fóturinn

Á [Altunasteininum](https://www.raa.se/kulturarv/runor-och-runstenar/runskolan/sprak-bilder-och-farg/) sést einn fótur undir bátnum. Í [Gylfaginningu](https://openedda.is/gylfaginning/48/) fer Þór báðum fótum í gegnum hann. Einn sýnilegur fótur í hliðarmynd getur vel táknað báða. Hvað segja aðrar heimildir?

[![Þór spyrnir niður úr bátnum á Altunasteininum](myndir/altuna.jpg)](https://commons.wikimedia.org/wiki/File:Altunastenen_U_1161_%28Ra%C3%A4-nr_Altuna_42-1%29_Tors_fiskaf%C3%A4nge_0445.jpg)

*Altuna U 1161, Gunnar Creutz, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).*

## Lesa án nettengingar

[Sæktu safnið sem ZIP](https://github.com/KrissiLittli/Opna-Saga/archive/refs/heads/main.zip), afþjappaðu því og opnaðu `kaflar/faerid/index.html` í vafra. Hafðu möppuna `myndir` hjá skránni. Stækkun, rúnaspeglun og síur virka án nets. Heimildatenglar vísa út á netið. Engin uppsetning er nauðsynleg.

Til að búa til eina færanlega HTML-skrá með myndum skaltu keyra eftirfarandi í `kaflar/faerid` með Python 3.10 eða nýrra.

```sh
python3 smida.py --output Faerid-og-foturinn.html
```

## Þrjár athuganir

1. Á [Gosforth 06](https://chacklepie.com/ascorpus/catvol2.php?pageNum_urls=95&totalRows_urls183=) heldur annar maðurinn á öxi. Í [Hymiskviðu](https://openedda.is/hymiskvida/) kemur ekkert högg á færið fyrir í veiðilýsingunni. Í [vísum eignuðum Braga gamla](https://heimskringla.no/wiki/Ragnarsdr%C3%A1pa_%28B1%29) er skurðurinn nefndur.
2. Á Lingasteininum skiptir stefna rúnarinnar máli. Þegar lesið er upp eftir krossinum og tekið tillit til speglunar fæst [bruþur sin](https://k-blogg.se/2023/02/13/lingastenen-med-nya-ogon/), „bróður sinn“.
3. Á [myndablaði 180 frá 1933](https://www.raa.se/runinskrifter/sri_sodermanland_b03_h03_plansch_2.pdf#page=39) er toppurinn á miðmyndinni teiknaður. Hægra megin birtist raunveruleg ljósmynd frá 1897 af rúnunum ofan á toppstykkinu. Í kaflanum má bera saman tilgátu [Eriks Brate](https://www.diva-portal.org/smash/get/diva2:1233391/FULLTEXT01.pdf#page=18) um orð sem þar gætu hafa staðið og það sem varðveitt er á [Vg 61](https://www.runesdb.de/en/find/5632).

## Leita í C17

Keyrðu í þessari möppu með C17-þýðanda. Engin aukasöfn eru nauðsynleg.

```sh
cc -std=c17 -Wall -Wextra -pedantic -O2 faeri.c -o faeri
./faeri vitni.tsv fotur=einn
./faeri vitni.tsv skurdur=ja
./faeri vitni.tsv fotur=badir skurdur=ja
./faeri vitni.tsv id=linga
```

Fyrsta leitin skilar Altuna og Hørdum. Önnur skilar vísum Braga og Gylfaginningu. Þriðja skilar aðeins Gylfaginningu. Fjórða leitin sýnir ástæður þess að Linga er merkt óviss. Verkfærið les mat sem skráð er í [vitni.tsv](vitni.tsv). Það framkvæmir enga sjálfvirka myndgreiningu.

| Dálkur | Leyfileg gildi |
| --- | --- |
| `id` | Auðkenni færslu samkvæmt töflu |
| `fotur` | `einn`, `badir`, `osynilegur`, `onefndur`, `ovist` |
| `skurdur` | `ja`, `osynilegur`, `onefndur`, `ovist` |

`osynilegur` á við mynd, `onefndur` við texta og `ovist` við óljósa túlkun. Taflan afmarkast við veiðina. Ardre og Linga eru samanburðardæmi með óviss tengsl við Þór. Vg 61 er aðeins til samanburðar á orðalagi og er utan töflunnar.

Allar síur þurfa að passa og hástafir skipta máli. Inntak er UTF-8 með sex dálkum, aðskildum með dálkabilum (TAB), eins og í dæminu. Hver lína má vera allt að 16 KiB. Úttak er TSV með haus. Skilagildi 0 merkir samsvörun, 1 enga samsvörun og 2 villu. Við villu skal henda öllu úttakinu því forritið skrifar niðurstöður jafnóðum.

## Prófanir og breytingar

```sh
sh profa.sh
python3 smida.py --check
```

Eftir breytingu á töflunni uppfærir `python3 smida.py --update` samanburðinn í HTML-skránni. Keyrðu prófin aftur. Úr rót safnsins keyrir `python3 -m unittest discover -s tests -v` einnig samanburð á gögnum og niðurstöðum.

## Ljósmyndir

Ljósmyndirnar fylgja óbreyttar í vefstærðum frá tilgreindum heimildum. Smelltu á skráarnafnið til að skoða myndina og á heimildina til að sjá færslu útgefanda.

| Skrá | Höfundur og heimild | Leyfi |
| --- | --- | --- |
| [altuna.jpg](myndir/altuna.jpg) | Gunnar Creutz · [Altunastenen U 1161, Tors fiskafänge 0445](https://commons.wikimedia.org/wiki/File:Altunastenen_U_1161_%28Ra%C3%A4-nr_Altuna_42-1%29_Tors_fiskaf%C3%A4nge_0445.jpg) · Wikimedia Commons, 960 px | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| [gosforth.jpg](myndir/gosforth.jpg) | Elizabeth Trueman · [Gosforth, NorseMap NM-01397-IMG001](https://norsemap.eu/s/main/media/4641) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [hordum.jpg](myndir/hordum.jpg) | Lennart Larsen · [Billedsten fra Hørdum Kirke, Nationalmuseet DO-1299](https://samlinger.natmus.dk/do/asset/1299) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [fram.jpg](myndir/fram.jpg) | Magnus Källström · [Lingastenen med nya ögon, framhlið](https://k-blogg.se/2023/02/13/lingastenen-med-nya-ogon/) · Riksantikvarieämbetet | [CC BY](https://www.raa.se/om-webbplatsen/bildlicenser/) |
| [smatt.jpg](myndir/smatt.jpg) | Magnus Källström · [Lingastenen med nya ögon, nærmynd](https://k-blogg.se/2023/02/13/lingastenen-med-nya-ogon/) · Riksantikvarieämbetet | [CC BY](https://www.raa.se/om-webbplatsen/bildlicenser/) |

Källström tilgreinir ekki útgáfunúmer í myndatextum. Við endurnotkun skal geta höfunda, heimilda, leyfa og breytinga. Aðlagaðar BY-SA myndir fylgja skilmálum viðkomandi leyfis um áframhaldandi dreifingu.

Nýr texti, tafla, SVG-skýring og kóði fylgja [MIT-leyfi safnsins](../../LICENSE). Ljósmyndir og efni úr öðrum heimildum halda eigin skilmálum.
