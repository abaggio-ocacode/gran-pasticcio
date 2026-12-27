# Il gran pasticcio

App per votare i pasticci portati dagli amici. Ognuno, dal suo telefono, mette in ordine i pasticci per 6 criteri. L'app calcola una classifica comune e confronta i risultati dei diversi criteri. I voti dei singoli non si vedono.

**Aprila qui: https://abaggio-ocacode.github.io/gran-pasticcio/**

Chi organizza crea una tavola e invita gli altri con il QR, il link o il codice. Funziona nel browser di iPhone e Android, senza account. Per Android c'è anche [Il_gran_pasticcio.apk](Il_gran_pasticcio.apk).

## Dove stanno i dati

Voti, nomi e foto passano da due server MQTT pubblici e gratuiti (EMQX e HiveMQ), cifrati con AES-GCM. La chiave si ricava dal codice della tavola: chi ha il codice può leggere e modificare tutto. Ogni telefono tiene una copia completa e la rimette sui server se manca. Sono server di prova, senza garanzie: vanno bene per una cena, non per dati importanti.

## Punteggio

Chi ha fatto un pasticcio non può votarlo e ordina solo gli altri. Ogni voto va da 10 (primo posto) a 1 (ultimo) e la classifica usa la media dei voti ricevuti. I sei criteri valgono uguale. A parità conta chi ha più primi posti, poi il gusto.

## Modificare l'app

Il codice è in `sorgenti/app.html`. Dopo una modifica:

```sh
pip install pillow
python3 sorgenti/build.py           # rigenera index.html e sw.js
sorgenti/android/build.sh           # rigenera l'APK (requisiti nel file)
```

## Licenze dei materiali

Illustrazioni: [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) di Microsoft, licenza MIT. Caratteri: Bagel Fat One e Figtree, licenza OFL. I testi delle licenze sono in `sorgenti/img` e `sorgenti/font`.

Librerie: [Eclipse Paho](https://github.com/eclipse-paho/paho.mqtt.javascript) (EPL 1.0 / EDL 1.0) e [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT).
