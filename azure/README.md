# Urheilulajien luokittelu Azure Custom Visionilla

## Aineisto

Custom Vision -projektissa `urheilulajit_luokittelu` kuvat on merkitty lajin mukaan. Taulukossa verrataan Colabin lähtöaineistoa Custom Visionin Training Images -näkymässä havaittuihin tagikohtaisiin kuvamääriin.

| Laji | Colabin lähtöaineisto | Custom Visionissa tuontihetkellä |
|---|---:|---:|
| Nyrkkeily (`boxing`) | 161 | 116 |
| Koripallo (Colabissa basketball, Azuressa `koripallo`) | 169 | 169 |
| Yhteensä | 330 | 285 |

## Julkaistu malli

Mallin ensimmäinen versio (**Iteration 1**) koulutettiin General [A2] -domainilla ja julkaistiin nimellä **urheilulajit_v1**. Näkymän todennäköisyyskynnys oli 50 %. Julkaisuikkunan kuvassa osa mittareista jää peittoon.

## API, käyttöliittymä ja käyttäjähallinta

Käyttäjä valitsee JPEG- tai PNG-kuvan selaimessa. Käyttöliittymä lähettää kuvan oman palvelimen reitille `POST /api/predict`. Python tarkistaa pyynnön ja välittää kuvan Custom Visionille binääridatana. Palvelin lähettää Azurelle `Prediction-Key`-otsakkeen ja palauttaa selaimelle luokat ja niiden pisteet. Sovelluksen kuvan kokoraja on 4 Mt.

| Palvelimen asetus | Käyttötarkoitus |
|---|---|
| `PREDICTION_URL` | Julkaistun iteraation koko HTTPS-osoite kohdasta **If you have an image file** |
| `PREDICTION_KEY` | Saman ikkunan **Prediction-Key**-arvo |
| `DEMO_USER`, `DEMO_PASSWORD` | Sovelluksen oma demotunnus. Se suojaa sekä käyttöliittymää että API-reittiä. |

Ylläpitäjä kouluttaa ja julkaisee mallin Azure-käyttöoikeuksillaan. Demokäyttäjä saa pyytää ennusteita. Palvelin lukee avaimen ympäristömuuttujasta. Avaimen vaihto tehdään ottamalla Prediction-resurssin toinen avain käyttöön, testaamalla ennuste ja uusimalla vanha avain.

## Testaus ja tulokset

Käyttöliittymä ja oma Python-API toimivat GitHub Codespacesissa. Julkaistu Custom Vision -malli palautti molempien luokkien pisteet kolmelle selaimessa lähetetylle kuvalle 29.11.2026.

| Kuvan sisältö | Ennustettu luokka | boxing | koripallo |
|---|---|---:|---:|
| Nyrkkeilyottelu (001.jpg) | boxing | 99,5 % | 0,5 % |
| Nyrkkeilyharjoitus salilla | boxing | 99,8 % | 0,2 % |
| Koripallo-ottelu | koripallo | 2 % | 98 % |

Kaikissa kolmessa esimerkissä suurimman pisteen saanut luokka vastasi kuvan lajia. Koe osoittaa, että kuvan lähetys, ennustepyyntö ja vastauksen näyttäminen toimivat yhdessä. Yleistymisen arviointi edellyttää laajempaa, koulutusaineistosta erillistä testijoukkoa.

## Tuotantokäytön kehitysidea

Tuotantokäytössä käyttöliittymän ja Python-rajapinnan voisi julkaista Azure App Serviceen. Sovellus saisi pysyvän HTTPS-osoitteen ja toimisi Codespaces-istunnosta riippumatta. Ennusteet tulisivat edelleen Custom Visionin julkaistusta iteraatiosta.

App Servicessä sovellus käynnistyisi Gunicornilla komennolla `gunicorn --bind 0.0.0.0:8000 app:app`. Ennustepalvelun osoite ja avain määritettäisiin palvelinympäristössä. Tuotantokäyttöönottoon kuuluisivat lisäksi käyttäjäkohtainen tunnistautuminen, ennustepyyntöjen virheseuranta ja palvelukustannusten seuranta.
