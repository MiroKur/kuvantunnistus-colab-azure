# Urheilulajien luokittelu Azure Custom Visionilla

## Tilanne 29.11.2026

Sovelluksen käyttöliittymä avautui selaimessa. Custom Vision -projektiin `urheilulajit_luokittelu` tuotiin kuvia samasta urheiluaineistosta kuin Colab-kokeisiin. Tuonti-ikkuna vahvisti 116 kuvan onnistuneen latauksen tässä erässä. Training Images -näkymän tagikohtaiset määrät olivat seuraavat.

| Laji | Colabin lähtöaineisto | Custom Visionissa tuontihetkellä |
|---|---:|---:|
| Nyrkkeily (`boxing`) | 161 | 116 |
| Koripallo (Colabissa basketball, Azuressa `koripallo`) | 169 | 169 |
| Yhteensä | 330 | 285 |

Nyrkkeilykuvia näkyi Azuressa 45 vähemmän kuin lähtöaineistossa. Eron syy on avoin. Koulutukseen päätyvän iteraation määrät tarkistetaan ennen tulosten vertailua. Koulutusmittarit, julkaistun mallin ensimmäinen ennuste, App Service -julkaisu ja toteutunut kustannus odottavat vahvistusta.

## Koulutus ja julkaisu

Valitse **Train → Quick Training**. Tallenna **Performance**-näkymästä iteraatio, precision, recall ja käytetty kynnysarvo. Precision kuvaa esimerkiksi sitä, kuinka suuri osa nyrkkeilyksi ennustetuista kuvista oli nyrkkeilyä. Recall kertoo, kuinka suuri osa todellisista nyrkkeilykuvista tunnistettiin. Valitse **Publish**, anna julkaisunimi ja valitse Prediction-resurssi. Avaa julkaistun iteraation **Prediction URL** ja käytä kuvatiedostolle tarkoitettua osoitetta. [Microsoftin Prediction API -ohje](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/use-prediction-api)

## API, käyttöliittymä ja käyttäjähallinta

Käyttäjä valitsee JPEG- tai PNG-kuvan selaimessa. Käyttöliittymä lähettää kuvan oman palvelimen reitille `POST /api/predict`. Python tarkistaa pyynnön ja välittää kuvan Custom Visionille binääridatana. Palvelin lähettää Azurelle `Prediction-Key`-otsakkeen ja palauttaa selaimelle luokat ja niiden pisteet. Sovelluksen kuvan kokoraja on 4 Mt.

| Palvelimen asetus | Käyttötarkoitus |
|---|---|
| `PREDICTION_URL` | Julkaistun iteraation koko HTTPS-osoite kohdasta **If you have an image file** |
| `PREDICTION_KEY` | Saman ikkunan **Prediction-Key**-arvo |
| `DEMO_USER`, `DEMO_PASSWORD` | Sovelluksen oma demotunnus. Se suojaa sekä käyttöliittymää että API-reittiä. |

Ylläpitäjä kouluttaa ja julkaisee mallin Azure-käyttöoikeuksillaan. Demokäyttäjä saa pyytää ennusteita. Palvelin lukee avaimen ympäristömuuttujasta. Videolla voi näyttää asetusten nimet ja onnistuneen JSON-vastauksen. Avaimen vaihto tehdään ottamalla Prediction-resurssin toinen avain käyttöön, testaamalla ennuste ja uusimalla vanha avain.

## Ennusteen testaus

Kun käyttöliittymä on jo käynnistetty Codespacesissa, paina palvelimen Bash-terminaalissa Ctrl+C. Aja seuraavat rivit yksitellen samassa terminaalissa, jotta demotunnukset säilyvät.

```bash
read -rp "Prediction URL (image file): " PREDICTION_URL
read -rsp "Prediction-Key: " PREDICTION_KEY
export PREDICTION_URL PREDICTION_KEY
python app.py
```

Avaa portti 8000 ja kokeile vähintään yhtä uutta kuvaa kummastakin lajista. Kirjaa kuvien alkuperä ja varmista, että ne jäivät kummankin järjestelmän koulutuksen ulkopuolelle. Yksittäisen ennusteen pistemäärä ja testijoukon osumatarkkuus ovat eri mittareita.

| Testikuva | Oikea luokka | Colab-ennuste | Azure-ennuste ja piste |
|---|---|---|---|
| Nyrkkeilykuva | boxing | Täydennetään | Täydennetään |
| Koripallokuva | koripallo | Täydennetään | Täydennetään |

## Pilvijulkaisu, kustannukset ja videon näyttö

App Service -julkaisun vaiheet ovat [projektin käynnistysohjeessa](../README.md#julkaise-azureen). Täysin Azureen julkaistu toteutus varmennetaan avaamalla App Servicen HTTPS-osoite ja luokittelemalla siellä testikuva. Kirjaa Training- ja Prediction-resurssien hintatasot, App Service Planin hintataso sekä Cost Management → Cost analysis -näkymän summa, aikaväli ja tarkasteluhetki.

Videolla näytä ensin tagimäärät ja Performance-tulokset. Avaa sen jälkeen oma käyttöliittymä ja luokittele uudet kuvat. Näytä selaimen Network-näkymästä **api/predict → Response**. Lopuksi näytä palvelun sijainti ja kustannukset. Lisää raporttiin kuvat toteutuneista vaiheista.
