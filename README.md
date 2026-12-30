# Orca Knowledge
Public, independently inspectable snapshot of Orca documentation, captured CLI help, bundled skill guides, pinned source, selected tests and release extracts. Not affiliated with or endorsed by Orca. This is a documentation/retrieval project, not an orchestration controller.

## Start
Python 3.10+ with SQLite FTS5; no dependencies or network at search time.

    python -I -B knowledge-v1/query.py build
    python -I -B knowledge-v1/query.py health
    python -I -B knowledge-v1/query.py search "worker release" --scope skills --limit 2
    python -I -B knowledge-v1/query.py open SECTION_ID

See [skill](skills/orca-knowledge-lookup/SKILL.md), [quick start](knowledge-v1/START-HERE.md), [authority](knowledge-v1/AUTHORITY.md), [upstream provenance](knowledge-v1/upstream/provenance.json), and the current version in cli/CURRENT. Runtime source and tests are reference artifacts, not executed or qualified here. Historical snapshots are retained except private historical runtime/readback collections; default retrieval queries selected current versions. Release extracts are selective. The public edition excludes private campaign configuration, local indexes and machine identities; derived local notes have campaign lines removed. Original upstream Git blobs and license are preserved. Website page manifest lists URLs and SHA-256. Public manifest covers published text files, not original private capture databases. No automatic update, agent dispatch, or paid model call.
