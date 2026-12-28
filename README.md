# unhinged

Die Website liegt öffentlich unter <https://monsieurpueblo.github.io/unhinged/>.

## Änderungen veröffentlichen

```powershell
python veroeffentlichen.py
```

Das kopiert `unhinged.html` nach `docs/index.html` und lädt alles hoch. Nach ein bis zwei Minuten ist die neue Version online.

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

Unter **Settings → Pages**: *Deploy from a branch*, Branch `main`, Ordner **`/docs`**.
