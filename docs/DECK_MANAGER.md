# Distribution and Deck Manager compatibility

State checked on 21 October 2026, against the actual code of
[anki-deck-manager](https://github.com/NayanChauveau/anki-deck-manager), revision
`b58df24ee3c3a0851ba04dae466f1ce334f59811`.

## Contract

Deck Manager follows an `.apkg` file in the stable releases of a public GitHub repository.
The final names are `french-geography-en.apkg` and `french-geography-fr.apkg`.
Each published change
uses a new `vX.Y.Z` version. It compares tags, without comparing the content
when the tag is the same. `latest-main` and links to a repository page or
to `releases/latest` are not accepted install links.

The install link will have the following form, **once this version is published**:

```text
https://github.com/NayanChauveau/anki-deck-french-geography/releases/download/vX.Y.Z/french-geography-en.apkg
https://github.com/NayanChauveau/anki-deck-french-geography/releases/download/vX.Y.Z/french-geography-fr.apkg
```

`vX.Y.Z` is a placeholder to replace, not an available release. The repository is public. CI is now set up to automatically publish
the next stable version after each validated push to `main`.

## Checked locally

- Current package: 1,014 notes/cards, nine sub-decks, 326 embedded media files.
- Size: 46,143,943 bytes at test time; below Deck Manager's default limit
  of 536,870,912 bytes.
- URL parser, metadata reading and asset name recognition.
- Label « Géographie française », detection of a new version and no
  update offer for an unchanged tag.
- Rejection of the `latest-main` tag.
- Simulated download of the real package with the add-on's injectable transport:
  size checked and final content identical by SHA-256.
- Deck Manager's 67 tests pass on this revision.
- Import, then update of a question, in a temporary collection through the
  Anki 26.9.3 backend: still 1,014 notes/cards, same identity, a synthetic
  history and test scheduling values kept. The author's personal
  collection was not touched.

Reproducible contract test, with a local checkout of the add-on:

```sh
uv run --frozen python scripts/check_deck_manager.py --deck-manager /chemin/vers/anki-deck-manager
```

The command uses this add-on's code and the package already built. GitHub is
simulated, so it needs neither network nor a running Anki. This check is added to
CI against the pinned revision. Updating that revision requires running the test again.

## Automatic publication on main

As in WSET 3, `.github/workflows/deck.yml` tests and builds the package on
pull requests and pushes to `main`. On a push to `main` only, the
`release` job waits for these checks to succeed, fetches their artifact and publishes the
exact package built from that commit.

Publications are serialised. `scripts/publish_release.py` reads the existing tags and
releases: the first version is `v0.1.0`, then the patch number of the
highest stable number is incremented (`v0.1.9` → `v0.1.10`). Non-conforming tags,
such as `latest-main`, are ignored. A GitHub read error stops the
publication; it does not trigger a fallback to the initial number.

Each release keeps the two file names defined in
`src/french_geography/distribution.py`, with a label specific to each language.
It targets the SHA verified by CI and becomes the most recent stable release.
An existing release is never replaced. A pull request publishes nothing.
No manual tag is needed for a normal publication.

Proof of the remote publication and the install link will be recorded here
after the first successful run. The add-on's import dialog remains separate from the
local contract tests and the Anki backend.

## Identities and updates

GUIDs, model IDs and deck IDs remain those in `ANKI_IDS.md`. Deck Manager
opens the standard import dialog: Anki's import options remain the
user's own. The update test uses note updating enabled and
scheduling import disabled. It does not prove that every possible combination
of options keeps the same behaviour.

A note missing from a new package is not deleted automatically.
Removals and suspensions will have to follow an explicit policy; do not change
identifiers to fix a presentation or ordering problem.

## Minimal bilingual transition

The automatic release `v0.1.0` was published successfully from commit `7fd154d`.
It used the old single file `french-geography.apkg`. At the author's request,
the names are now fixed with the `-en` and `-fr` suffixes; no third copy
is published. If that old file was followed in Deck Manager, replace its tracking
with the versioned link of the new French file. The French note identities
are kept: renaming the file does not recreate the notes.

During the first bilingual pilot, `make build` produced one Loire card in English
and 1,014 cards in French, with isolated identities. This step has since been
replaced in the working tree by the complete editions described below.

## Complete editions and future languages

The subsequent complete translation now builds 1,014 notes in each language.
`locales/languages.json` is the shared registry for the builder, release asset list
and Deck Manager check. CI uploads all built APKGs; publication requires every registered
language exactly once. Published filenames remain fixed. The first release containing this refactoring
replaces the earlier English starter edition; v0.1.1 predates the complete translation.
