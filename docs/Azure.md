# Urheilulajien luokittelu Azure Custom Visionilla

## Tilanne 29.11.2026

Sovelluksen käyttöliittymä avautui selaimessa. Custom Vision -projektiin `urheilulajit_luokittelu` tuotiin kuvia samasta urheiluaineistosta kuin Colab-kokeisiin. Tuonti-ikkuna vahvisti 116 kuvan onnistuneen latauksen tässä erässä. Training Images -näkymän tagikohtaiset määrät olivat seuraavat.

| Laji | Colabin lähtöaineisto | Custom Visionissa tuontihetkellä |
|---|---:|---:|
| Nyrkkeily (`boxing`) | 161 | 116 |
| Koripallo (Colabissa basketball, Azuressa `koripallo`) | 169 | 169 |
| Yhteensä | 330 | 285 |

Nyrkkeilykuvia näkyi tuonnin jälkeen 45 vähemmän kuin Colabin lähtöaineistossa. Eron syy on avoin.

## Julkaistu malli

Custom Visionin Performance-näkymä vahvisti, että **Iteration 1** koulutettiin General [A2] -domainilla ja julkaistiin nimellä **urheilulajit_v1**. Näkymän todennäköisyyskynnys oli 50 %. Precision-, recall- ja AP-arvot kirjataan esteettömästä Performance-näkymästä. Julkaisuikkunan kuvassa osa mittareista jää peittoon.

## API, käyttöliittymä ja käyttäjähallinta

Käyttäjä valitsee JPEG- tai PNG-kuvan selaimessa. Käyttöliittymä lähettää kuvan oman palvelimen reitille `POST /api/predict`. Python tarkistaa pyynnön ja välittää kuvan Custom Visionille binääridatana. Palvelin lähettää Azurelle `Prediction-Key`-otsakkeen ja palauttaa selaimelle luokat ja niiden pisteet. Sovelluksen kuvan kokoraja on 4 Mt.

| Palvelimen asetus | Käyttötarkoitus |
|---|---|
| `PREDICTION_URL` | Julkaistun iteraation koko HTTPS-osoite kohdasta **If you have an image file** |
| `PREDICTION_KEY` | Saman ikkunan **Prediction-Key**-arvo |
| `DEMO_USER`, `DEMO_PASSWORD` | Sovelluksen oma demotunnus. Se suojaa sekä käyttöliittymää että API-reittiä. |

Ylläpitäjä kouluttaa ja julkaisee mallin Azure-käyttöoikeuksillaan. Demokäyttäjä saa pyytää ennusteita. Palvelin lukee avaimen ympäristömuuttujasta. Videolla voi näyttää asetusten nimet ja onnistuneen JSON-vastauksen. Avaimen vaihto tehdään ottamalla Prediction-resurssin toinen avain käyttöön, testaamalla ennuste ja uusimalla vanha avain.

## Testaus ja tulokset

Käyttöliittymän esikatselu avasi tiedoston 009.jpg. Ensimmäinen luokitteluyritys päättyi oman palvelimen ilmoitukseen puuttuvista Prediction-asetuksista ennen Azure-kutsua. [Käynnistysohje](../README.md) asettaa julkaistun mallin kuvatiedosto-osoitteen ja kysyy avaimen piilotettuna.

| Testikuva | Oikea laji | Azuren ennuste ja luokkapiste |
|---|---|---|
| Uusi nyrkkeilykuva | boxing | Odottaa testiajoa |
| Uusi koripallokuva | koripallo | Odottaa testiajoa |

Tallenna onnistuneesta testistä käyttöliittymän tulos ja selaimen Network-näkymän `predict → Response`. Merkitse testikuvan alkuperä. Luokkapiste kuvaa kyseistä kuvaa. Testijoukon osumatarkkuus lasketaan vertaamalla kaikkia ennusteita oikeisiin luokkiin.

## Julkaise Azureen

1. Luo Azure-portaalissa Web App. Valitse Code, Linux, Python 3.12 ja harjoituksen resurssiryhmä. Tarkista App Service Planin erillinen hinta ja valitse F1 jos tarjolla. Jos tarjolla on ainoastaan maksullisia tasoja, tarkista arvio ennen luontia.
2. Aseta App Servicen Environment variables -näkymässä PREDICTION_URL, PREDICTION_KEY, DEMO_USER ja DEMO_PASSWORD. Kytke HTTPS Only päälle. Käytä ennustamiseen vain Prediction-avainta. Sovellus vaatii demotunnuksen sekä sivulle että API:lle.
3. General settings → Startup Command: `gunicorn --bind 0.0.0.0:8000 app:app`. Tallenna. Avaa VS Codessa projektin juurikansio, kirjaudu Azure-laajennukseen ja käytä komentoa Azure App Service: Deploy to Web App. Valitse juuri luotu tyhjä sovellus. requirements.txt ja app.py tulevat julkaisun juureen. Tarkista Log stream, jos käynnistys epäonnistuu.
4. Avaa sovelluksen HTTPS-osoite yksityisessä selainikkunassa. Varmista kirjautumisvaatimus. Testaa kummankin luokan itsenäisellä testikuvalla. Tarkista selaimen Network-näkymästä predict-pyynnön JSON-vastaus. Tallenna oikeat tulokset raporttiin.
5. Katso Cost Management → Cost analysis oikealla tilauksella ja rajaa resurssiryhmään. Kirjaa ajankohta, hintatasot ja näkyvä kustannus. Seuraa myös App Service Plania. Säilytä demo arvioinnin ajan sovitusti ja päätä sen jälkeen resurssien poistosta.


App Service -julkaisua ja toteutunutta kustannusta ei ole vielä vahvistettu. Videossa palvelun sijainti ja kustannukset kirjataan esittelyhetken tilanteen mukaan.
