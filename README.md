# unhinged

Die Website liegt unter <https://monsieurpueblo.github.io/unhinged/> und lässt sich nur mit dem Zugangslink öffnen.

## Änderungen veröffentlichen

```powershell
python veroeffentlichen.py
```

Das verschlüsselt `unhinged.html` nach `docs/index.html` und lädt alles hoch. Nach ein bis zwei Minuten ist die neue Version online. Einmalig nötig: `python -m pip install cryptography`.

## Zugangslink

Der Link steht in `zugangslink.txt`. Diese Datei bleibt auf deinem PC und wird nicht hochgeladen. Wer den Link hat, kommt auf die Seite, auch wenn er ihn nur weitergeleitet bekommen hat.

Alle bisherigen Links sperren und einen neuen erzeugen:

```powershell
python veroeffentlichen.py --neu
```

## Spotify-Anmeldung

Die Einstellungen liegen im [Spotify-Dashboard](https://developer.spotify.com/dashboard):

- **Redirect URI:** genau `https://monsieurpueblo.github.io/unhinged/`
- **User Management:** Freunde mit Name und Spotify-E-Mail eintragen (maximal fünf). Ohne Eintrag können sie keine Playlists laden.
- Der App-Besitzer braucht Spotify Premium.

Die Client ID steht in `unhinged.html` und ist nicht geheim. Das Client Secret gehört nirgends in dieses Projekt.

Laden lassen sich nur Playlists, die der angemeldeten Person gehören oder an denen sie mitarbeitet. Die Anmeldung funktioniert nur auf der veröffentlichten Website, nicht beim Öffnen der Datei auf dem PC.

Songs aus einer Playlist spielt Spotify als 30-Sekunden-Ausschnitt ab. Mit Spotify Free erscheint stattdessen Spotifys eingebetteter Player in der Song-Karte, Auto-Preview gibt es dort nicht.

## Import ohne Anmeldung (CSV)

Playlist auf [exportify.app](https://exportify.app/) als CSV exportieren (Sprache Deutsch oder Englisch) und über **Import → CSV importieren** laden. Cover und Previews stammen aus der Datei. Das Limit von fünf Konten gilt dafür nicht. Die Demo ist eine solche CSV, eingebettet in `unhinged.html`.

## GitHub-Einstellung

Unter **Settings → Pages**: *Deploy from a branch*, Branch `main`, Ordner **`/docs`**. Niemals `/ (root)` wählen, sonst ist die unverschlüsselte `unhinged.html` öffentlich abrufbar.
