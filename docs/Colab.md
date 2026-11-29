# Kuvantunnistus Google Colabissa

## Opettajan esimerkki – kissat ja koirat

Aineistossa oli 191 kissakuvaa ja 193 koirakuvaa. Koulutukseen käytettiin 306 kuvaa ja validointiin 78 kuvaa. Kaikissa kolmessa ajossa kuvakoko oli 64 × 64, eräkoko 16 ja laskentalaite Tesla T4.

| Malli | Epochit | Paras validoinnin Top-1 | Viimeisen epochin Top-1 |
| --- | ---: | ---: | ---: |
| YOLOv8n-cls | 10 | 55/78 (70,51 %) | 49/78 (62,82 %) |
| YOLOv8n-cls | 25 | 55/78 (70,51 %) | 50/78 (64,10 %) |
| YOLOv8s-cls | 43 | 58/78 (74,36 %) | 55/78 (70,51 %) |

Small-mallin paras tulos tuli epochilla 33. Se luokitteli kolme validointikuvaa enemmän oikein kuin nano parhaimmillaan. Sekä mallikoko että koulutuksen pituus vaihtuivat, joten niiden vaikutuksia ei voi erottaa tässä vertailussa. Ulkoisista kuvaesimerkeistä kissan lähikuva ja kissanpentu tunnistuivat oikein. Koiranpentu sai suurimman pisteen kissaluokalle (52,35 %).

## Oma koe – koripallo ja nyrkkeily

Omassa aineistossa oli yhteensä **330 kuvaa**. Nyrkkeilykuvia (`boxing`) oli **161** ja koripallokuvia (`basketball`) **169**. Määrät kuvaavat koko aineistoa. Käytetyn ajon tarkka jako opetukseen ja validointiin jäi vahvistamatta.

Kolmessa CSV-lokissa on yksi rivi jokaista toteutunutta epochia kohden. Top-1 kertoo, kuinka suurelle osalle validointikuvista parhaan pisteen saanut luokka oli oikea.

| Epochit | Paras Top-1 | Ensimmäinen paras epoch | Top-1 lopussa | Opetushäviö lopussa | Validointihäviö lopussa |
| ---: | ---: | ---: | ---: | ---: | ---: |
| [10](../colab/tulokset/10_results.csv) | 93,10 % | 8 | 93,10 % | 0,349 | 0,186 |
| [30](../colab/tulokset/30_results.csv) | 96,55 % | 9 | 91,38 % | 0,114 | 0,157 |
| [50](../colab/tulokset/50_results.csv) | 94,83 % | 10 | 89,66 % | 0,073 | 0,275 |

Paras validointitarkkuus saavutettiin 30 epochin ajossa. Viimeisten epochien kohdalla 10 epochin ajo oli tarkin. Pidempi koulutus pienensi lopun opetushäviötä, mutta 50 epochin ajon lopussa validointihäviö oli suurempi ja tarkkuus alempi kuin 30 epochin ajon lopussa. Tämä sopii ylisovittamiseen.

![Validoinnin tarkkuus ja häviö jokaisella epochilla kaikissa kolmessa ajossa](../colab/tulokset/validointi.svg)

Kokeet tehtiin [opettajan Colab-pohjan urheilulajeille muokatulla versiolla](../colab/Opettajan_pohja_urheilulajit.ipynb). Neljä koodisolua on jäljennetty käytetyn muistikirjan kuvakaappauksista. Kuvat ladattiin Colabiin luokittain. Kansion nimi antoi kuvalle luokan. Koulutussolussa ladattiin `yolov8n-cls.pt` ja kuvakooksi asetettiin 64 × 64. Kuvakaappauksessa näkyy `epochs=10`. Tulostiedostoissa ovat lisäksi 30 ja 50 epochin ajot. Viimeinen solu kutsuu muistissa olevaa mallia uudella kuvalla ja tulostaa suurimman pisteen saaneen luokan.

### Erilliskuvien ennusteet

| Testikuva | Ennustettu luokka | Mallin antama luokkapiste |
| --- | --- | ---: |
| `boxing-62867_640.webp` | boxing | 88,06 % |
| `photo-1773161009810-3625731b769f.webp` | basketball | 95,24 % |
| `boxing-62867_640.webp` (uusinta) | boxing | 99,99 % |

Colab-tulosteissa on kolme ennustetta kahdesta eri kuvasta. Sama nyrkkeilykuva sai molemmilla kerroilla luokan boxing. Yksittäisen kuvan prosentti kuvaa mallin antamaa pistettä ennustetulle luokalle. Tulosteista ei varmistu, minkä ajon painoilla kukin ennuste tehtiin.

## Puherunko videolle

| Näytä ruudulla | Kerro omin sanoin |
| --- | --- |
| Opettajan kissat ja koirat -vertailu | ”Aloitin 384 kissan ja koiran kuvalla. Small-mallin paras tulos oli 58 oikein 78 validointikuvasta. Samalla myös koulutuksen pituus muuttui, joten eroa ei voi selittää yksin mallin koolla.” |
| Oman aineiston luokat | ”Käytin opettajan Colab-pohjaa ja vaihdoin luokiksi nyrkkeilyn ja koripallon. Oma luokittelijani tunnistaa kuvasta urheilulajin. Aineistossa oli 161 nyrkkeilykuvaa ja 169 koripallokuvaa, yhteensä 330. Luokat olivat lähes yhtä suuret.” |
| Validointikäyrä ja tulostaulukko | ”Kokeilin 10, 30 ja 50 epochia. Yksi epoch tarkoittaa yhtä kierrosta opetuskuvien läpi. Paras validointitarkkuus oli 96,55 prosenttia. Se saavutettiin 30 epochin ajossa jo kierroksella yhdeksän. 50 kierrosta pienensi opetushäviötä edelleen, mutta sen ajon paras tarkkuus jäi 94,83 prosenttiin.” |
| Kahden erilliskuvan tulosteet | ”Malli tunnisti molemmat kuvat oikein. Koripallokuvan piste oli 95,24 prosenttia. Nyrkkeilykuvan piste oli ensin 88,06 ja uusinnassa 99,99 prosenttia. Tässä oli kaksi eri kuvaa ja kolme ennustetta. Piste kertoo, kuinka vahvasti malli suosi kyseistä luokkaa juuri siinä kuvassa.” |

Jos esittelet samalla [Azure-toteutuksen](Azure.md), näytä valmiissa demossa kuvan valinta, luokittelupainike ja palvelun palauttama ennuste. Kerro kuvan kulku selaimesta Python-rajapinnan kautta julkaistulle Custom Vision -mallille. Esitä Azure-demon tuloksena näytöllä näkyvä palvelun vastaus.
