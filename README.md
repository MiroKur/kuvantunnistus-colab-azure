# Koripallo vai nyrkkeily?

Kaksi kuvien luokittelutoteutusta: YOLOv8 Google Colabissa ja julkaistu Azure Custom Vision -malli. Selain lähettää kuvan omalle Python-rajapinnalle, joka palauttaa luokat ja niiden pisteet.

## Käynnistä demo Codespacessa

1. Pysäytä portissa 8000 käynnissä oleva Python-palvelin sen omassa terminaalissa painamalla Ctrl+C.
2. Aja repon juuressa `git pull --ff-only && python demo.py`.
3. Liitä pyydettäessä Prediction-resurssin avain ja valitse sitten sovellukselle demosalasana. Molemmat syötteet ovat piilotettuja. Käynnistin käyttää urheilulajit_v1-mallin kuvatiedosto-osoitetta.
4. Avaa **Ports → 8000 → Open in Browser**. Kirjaudu käyttäjällä **miro** ja valitsemallasi salasanalla. Valitse JPEG- tai PNG-kuva ja paina **Luokittele kuva**.

## Raportit

- [Colab – aineisto, epochit, vertailu ja testikuvat](docs/Colab.md)
- [Azure – julkaistu malli, oma API, käyttöoikeudet ja kustannukset](docs/Azure.md)
- [Käyttöliittymän ja API:n julkaisu Azure App Serviceen](docs/Azure.md#julkaise-azureen)
