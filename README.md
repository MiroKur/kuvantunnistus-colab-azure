# Kuvantunnistus Google Colabissa ja Azuressa

Selain lähettää JPEG- tai PNG-kuvan omalle Python-rajapinnalle. Rajapinta kutsuu julkaistua Custom Vision -luokittelijaa ja palauttaa luokat pistejärjestyksessä. Mallin koulutus tehdään Custom Visionin Training Images -näkymässä. Colabin muistikirjat kuuluvat colab-kansioon.

## Käynnistä omalla koneella
Tarvitset Python 3.10+ sekä julkaistun Classification-iteraation. Avaa Custom Vision → Performance → valitse iteraatio → Publish → Prediction resource. Avaa Prediction URL ja kopioi tiedoston (image file) koko HTTPS-osoite ja Prediction-Key. Pidä avaimet poissa videolta ja Gitistä.

Avaa PowerShell projektikansiossa. Syötteet pysyvät prosessin ympäristössä. Valitse demolle erillinen salasana.
~~~powershell
$env:PREDICTION_URL = Read-Host 'Prediction URL (image file)'
$env:PREDICTION_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'Prediction-Key' -AsSecureString)).Password
$env:DEMO_USER = 'miro'
$env:DEMO_PASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'Uusi demosalasana' -AsSecureString)).Password
python app.py
~~~
Avaa http://127.0.0.1:8000 ja kirjaudu demotunnuksella. Vaihtoehtoinen suora API-testi toisessa PowerShell-ikkunassa (curl kysyy demosalasanan):
~~~powershell
curl.exe -u miro -H "Content-Type: image/jpeg" --data-binary "@testi.jpg" http://127.0.0.1:8000/api/predict
~~~

## Julkaise Azureen
1. Luo Azure-portaalissa Web App. Valitse Code, Linux, Python 3.12 ja harjoituksen resurssiryhmä. Tarkista App Service Planin erillinen hinta ja valitse F1 jos tarjolla. Jos tarjolla on ainoastaan maksullisia tasoja, tarkista arvio ennen luontia.
2. Aseta App Servicen Environment variables -näkymässä PREDICTION_URL, PREDICTION_KEY, DEMO_USER ja DEMO_PASSWORD. Kytke HTTPS Only päälle. Käytä ennustamiseen vain Prediction-avainta. Sovellus vaatii demotunnuksen sekä sivulle että API:lle.
3. General settings → Startup Command: `gunicorn --bind 0.0.0.0:8000 app:app`. Tallenna. Avaa VS Codessa projektin juurikansio, kirjaudu Azure-laajennukseen ja käytä komentoa Azure App Service: Deploy to Web App. Valitse juuri luotu tyhjä sovellus. requirements.txt ja app.py tulevat julkaisun juureen. Tarkista Log stream, jos käynnistys epäonnistuu.
4. Avaa sovelluksen HTTPS-osoite yksityisessä selainikkunassa. Varmista kirjautumisvaatimus. Testaa kummankin luokan itsenäisellä testikuvalla. Toista curl-testi vaihtamalla paikallinen osoite Azure-osoitteeksi. Tallenna oikeat tulokset raporttiin.
5. Katso Cost Management → Cost analysis oikealla tilauksella ja rajaa resurssiryhmään. Kirjaa ajankohta, hintatasot ja näkyvä kustannus. Seuraa myös App Service Plania. Säilytä demo arvioinnin ajan sovitusti ja päätä sen jälkeen resurssien poistosta.

## Käyttöoikeudet ja rajoitteet
Ylläpitäjä kouluttaa ja julkaisee mallin oman Azure-käyttöoikeutensa puitteissa. Demokäyttäjä kirjautuu HTTPS Basic -tunnuksella ja voi tehdä ennusteita. Tämä kurssidemoversio käyttää yhtä ympäristömuuttujissa määritettyä käyttäjää. Salasana vaihdetaan vaihtamalla DEMO_PASSWORD. Prediction-avaimen vaihdossa aseta resurssin toinen avain sovellukseen, testaa ja kierrätä vanha avain Azure-portaalissa. Sovellus ei tallenna kuvia itse. Tarkista erikseen Custom Visionin ennustekuvien säilytys. Yksittäisen kuvan luokkapiste ja testijoukon osumatarkkuus kuvaavat eri asioita.
