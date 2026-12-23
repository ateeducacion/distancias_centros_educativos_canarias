# Changelog

## Unreleased

- Retry source downloads for about four minutes on network errors and fail immediately on permanent ones such as a 404.
- Declare the code licence as GPL-3.0-only everywhere, matching `LICENSE` (README, Python, PHP and JavaScript package metadata and the website said MIT), and name it in the website footer.
- Show only the GitHub icon in the header and use 44 px touch targets for the header buttons.
- Unify the footer with the other ATE sites and link them from every page.
- Extend "La matemática" with a real lookup traced byte by byte over the published file (including the return trip) and a chart for the amortisation exercise; link it from "Cómo funciona" and the home page.
- Replace the Zensical documentation site with hand-written pages: add an interactive "La matemática" page that reads the published island counts, keep the technical Markdown in `docs/` for reading on GitHub and drop the Zensical build, config, generated pages and `docs` extra.
- Replace the explainer video with a shorter one that follows the website's look, with Spanish subtitles and narration text.
- Show a "Volver" link instead of a "Calculadora" menu item on secondary pages.
- Redesign the landing page with the shared look of the centers listing: accent-insensitive search by name, code or municipality instead of select2 and jQuery, optional island chips, a notice for unknown `?origin=` codes, links to each center's record in the listing and the data date read from the manifest.
- Add hand-written "Cómo funciona" (distance table with published data and a step-by-step search demo) and "Para desarrolladores" (files, manifest fields, examples, query links) pages.
- Share the light/dark toggle across pages through `assets/theme.js`.
- Drop the `38016672` longitude override: the master catalogue now publishes the decimal separator, so the patch no longer matches its declared `old_value` and blocked every rebuild.
- Drop the unused `publish` input of the data check workflow; `docs.yml` is what publishes.
- Add the Área de Tecnología Educativa (Oficina Medusa) seats in Gran Canaria (`35700081`) and La Laguna (`38700195`) to the curated additional centers.
- Add the Consejería de Educación seats in Tenerife (`38700012`, Edificio Tres de Mayo) and Las Palmas (`35704317`, Edificio Granadera Canaria).
- Document the exclusion of UAPA/AAPA from the distance matrix (ADR 0003) and describe curated CEP/EOEP/CER/ATE/CONSEJERIA additional centers in the data-sources, generation, architecture and limitations pages.
- Add eight public airports and fifteen principal ports as numeric routable locations.
- Reserve `98IINNNN` for airports and `99IINNNN` for ports, with stable island digits.
- Build GitHub Pages from `main` with the latest published data snapshot.
- Publish data releases as `data-YYYYMMDD-HHMM` only when the matrix or location metadata changes.
- Rebuild the data every week with the latest centers catalogue and OpenStreetMap extract, so road changes are picked up even when the centers do not change.
- Decouple generated data versions from the Python and JavaScript package versions.
- Store only road distances and remove duration generation, storage and API fields.
- Use CEDIST04 with `uint16` decameter cells stored as byte planes (all low bytes then all high bytes per island) and reject values above 655,340 meters.
- Order each island's local indices by a nearest-neighbour tour so the matrix compresses without changing any distance.
- Support only CEDIST04 in the Python, PHP and JavaScript readers, CLI, REST API, browser demo and WordPress example.
- Remove legacy format detection, writer options, API aliases and CEDIST02 fixtures.
- Round generated distances to the nearest decameter, halves up.
- Publish the random-access `canarias-distances.dat` plus a deterministic `canarias-distances.dat.gz`; the browser downloads and decompresses the gzip natively (~988 KB zstd of CEDIST03 → ~536 KB zstd / ~641 KB gzip with CEDIST04).
- Record cell encoding, quantization, maximum representable distance and observed maximum distance in the manifest.
- Add CEDIST03 and CEDIST04 ADRs and cross-language CEDIST04 conformance tests.
- Rename the primary artifact to `canarias-distances.dat` and provide distance-only readers for Python, PHP and JavaScript.
- Move the automatic live demo to the documentation homepage.
- Redesign the homepage around a local interactive map, origin and destination search, and a clearer distance result.
- Simplify the homepage to select an island first and render only its locations and map.
- Replace the interactive map with a lightweight SVG route backdrop and add Bash, PowerShell and Python quick starts.
- Group format, sources, quality, generation, updates, limitations and licensing under Architecture.
- Expand the PHP, JavaScript, architecture and binary-format documentation.

## 0.0.3 - 2026-07-14

- Generate the first complete matrix from 1,306 official centers and a current Canary Islands OSM extract.
- Publish the real CEDIST01 binary, Zstandard copy, minimized centers, reports, manifest and checksums.
- Make Pages consume and verify the latest GitHub Release assets.
- Add an auditable official-source override for the malformed CIFP Las Indias longitude.

## 0.0.2 - 2026-07-14

- Publish the exact Pages data bundle as versioned GitHub Release assets.
- Verify bundle hashes and tag/manifest consistency before release and Pages deployment.

## 0.0.1 - 2026-07-14

- Initial CEDIST01 implementation and cross-language fixture.
- Static Zensical demo with searchable Select2 controls and Web Worker queries.
