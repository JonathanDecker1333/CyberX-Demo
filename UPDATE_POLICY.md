# Aprax update policy

The app shows a dismissible update reminder for three days after a release without exposing a build or version number. Users can update immediately or choose **Not now**. When they defer, the service worker keeps the old offline cache active across restarts. A quiet **Update available** button remains so they can update later; the app is never locked.

To announce a future release, update these values together:

- `application-build` in `index.html`
- `application-cache` in `index.html`
- `BUILD_ID`, `RELEASED_AT`, and `CACHE_NAME` in `sw.js`

Set `RELEASED_AT` to the release time in UTC. Keep `application-build` and `BUILD_ID` identical, and set `application-cache` to the current `CACHE_NAME`. Add any new offline-required files to `APP_FILES` in `sw.js`.

An update can be announced and applied offline after its service worker has downloaded and cached the release. A device that has remained offline cannot discover a release until it reconnects.
