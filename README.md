# Koripallo vai nyrkkeily?

Sovellus tunnistaa kuvasta koripallon tai nyrkkeilyn ja näyttää molempien luokkien pisteet. Selainkäyttöliittymä ja Python-rajapinta toimivat GitHub Codespacesissa. Ennusteen laskee Azuressa julkaistu Custom Vision -malli `urheilulajit_v1`.

Google Colabissa toteutettu YOLOv8-luokittelija käyttää 330 kuvan lähtöaineistoa. Kolmessa kokeessa verrattiin koulutuksen pituuden vaikutusta. Paras validointitarkkuus oli 96,55 %.

## Käynnistys Codespacesissa

1. Avaa repositorio Codespacesissa ja suorita projektin juuressa `python demo.py`.
2. Anna mallin Prediction-resurssin avain ja valitse sovellukselle salasana. Käynnistin lukee molemmat piilotettuina syötteinä.
3. Avaa **Ports → 8000 → Open in Browser** ja kirjaudu tunnuksella `miro` ja valitsemallasi salasanalla.
4. Valitse JPEG- tai PNG-kuva (enintään 4 Mt) ja paina **Luokittele kuva**.

## Dokumentaatio

- [Colab-kokeet, aineistot ja tulokset](colab/Colab.md)
- [Muistikirjat ja koulutuslokit](colab/README.md)
- [Azure-malli, rajapinta ja sovellustestit](azure/README.md)
- [Kehitysidea tuotantokäyttöön – Azure App Service](azure/README.md#tuotantokäytön-kehitysidea)
