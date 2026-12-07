# v0.3 source preview — verification boundary

## Implemented
- Landing microphone visible before greeting animation; four punctuation-free greetings, preserved eyebrow and supporting sentence, persistent dismissal on microphone click.
- Elementary migration, SVG back arrows and responsive CSS, with settings and custom local-data reset dialog.
- 7 goal groups × 3 levels × 8 entries (168 curriculum entries; not all distinct), five different activity counts, context/speech gating, prioritized recent mistakes, fixed session plans, resume, and evidence-derived progress.
- Real Tesseract.js browser worker integration (Arabic model download required) and optional FastAPI native Tesseract OCR endpoint; image preview, correction, dictionary, local pronunciation, saved vocabulary and recall exercise.
- Video IFrame API and candidate catalog; playback duration read from player and over-budget consent. Separate text fallback. Chapter-linked draft assessment for one ten-minute candidate; independent video content review remains pending.
- Local recording/playback and guided handwriting (not automated proficiency evaluation).
- Atomic SQLite reservation primitive; paid voice endpoint remains hard-disabled.

## Tested here
11 Node unit/source tests and 9 Python backend tests. The backend suite includes actual OCR of a fixture and concurrent reservation. Seven OCR fixtures were run using installed native Tesseract: 2 exact matches including blank; other results were partial, mixed-order, or empty. See OCR_SERVER_RESULTS.json. This is not a browser Tesseract.js result.
TypeScript transpileModule produced no syntax diagnostics; this is not strict typecheck or Vite build.

## Blockers / not complete
npm registry DNS EAI_AGAIN in this environment. No package lock generated, no installed npm dependencies, no strict typecheck/build or Playwright run. Browser OCR model and actual mobile Safari/Chrome rendering remain unverified. No external YouTube embedding or full video content review verified, no 15-video coverage, no validated handwriting/pronunciation scoring. SDK connection, provider authorization/replay, rate limits, deployment security and production data persistence remain incomplete. Interface sound preference and expanded multilingual explanations not implemented. Native fallback OCR is local by default and must be disabled or properly protected before public deployment.

Do not treat this as a judge-ready production release. Run the owner verification checklist and complete the missing video review and voice controls before public deployment.
