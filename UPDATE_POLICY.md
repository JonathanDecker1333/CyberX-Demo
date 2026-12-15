# Aprax update policy

The app shows a dismissible update reminder for three days after a release. The reminder does not expose a build or version number. Users can update immediately or keep using the current page; dismissing the reminder does not lock the app. A waiting service worker may activate after all older app tabs are closed, so the new version can load the next time the app opens.

To announce a future release, update these values together:

- `application-build` in `index.html`
- `BUILD_ID`, `RELEASED_AT`, and `CACHE_NAME` in `sw.js`

Set `RELEASED_AT` to the release time in UTC and keep the identifiers in the page and service worker identical. Add any new offline-required files to `APP_FILES` in `sw.js`.

The reminder can appear offline after the new service worker has already downloaded and cached the release. A device that has remained offline cannot discover a release until it reconnects. Once the update is cached, users can apply it while offline.
