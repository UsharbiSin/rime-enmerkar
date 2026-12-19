# Building and releasing

[Home](../../README.en.md)

## Version source

`VERSION.json` contains `major`, `minor` and `patch` as nonnegative integers.
Choose the version by comparing the proposed release with the last
published one. The build tools encode the three numbers in `VERSION.json`
and check their consistency. They do not choose which number to increment.

In `X.Y.Z`, `X` is the major component, `Y` the minor component and `Z` the
patch component. The project is in initial development, so `X` remains zero.
A new input mode advances the minor component and resets the patch to zero.
A compatible correction can advance just the patch component. For example,
a correction alone after `0.3.0` could be `0.3.1` (`𒑱.𒐈.𒁹`). Adding
continuous transliteration in `0.4.0` (`𒑱.𒐉.𒑱`) changes the middle number.

### Cuneiform version tags

The public tag joins three cuneiform numerals with dots. Each numeral
uses absolute-value groups, so no positional padding is needed.

| Integer | Written form |
| --- | --- |
| 0 | 𒑱 |
| 1 | 𒁹 |
| 2 | 𒈫 |
| 3 | 𒐈 |
| 4 | 𒐉 |
| 10 | 𒌋 |
| 60 | 𒐕 |
| 61 | 𒐕𒁹 |
| 120 | 𒐖 |
| 600 | 𒐞 |
| 3600 | 𒊹 |

Zero uses `𒑱`. Sixty is not written with a hyphen or a terminal zero.
The current formatter accepts components from 0 through 215999 and rejects
larger values rather than silently inventing a representation. These are
cuneiform display tags, not ASCII SemVer strings. Comparisons use decoded
integer tuples, never lexicographic Unicode ordering.

```sh
python3 -m tools.version show
python3 -m tools.version encode 1.60.0
python3 -m tools.version decode '𒁹.𒐕.𒑱'
```

After changing `VERSION.json`, synchronize the schema metadata and rebuild:

```sh
python3 -m tools.version sync
python3 -m tools.build_dictionary
python3 -m unittest discover -s tests -v
python3 -m tools.build_dictionary --check
python3 -m tools.package_release
```

## Installation archive

`dist/rime-enmerkar.zip` contains the two portable RIME YAML files at its
root, plus documentation and notices. It has no enclosing directory, so
it can be used by frontends that expect flat ZIP imports. No fonts,
credentials, learned frequencies, user databases or platform-specific
compiled files are included.

`dist/manifest.json` records the version, Enmerkar and OGSL revisions, and
hashes of every packaged file. `dist/SHA256SUMS` covers the ZIP and manifest.
File order, permissions and ZIP timestamps are reproducible in the same compression
environment. `dist/RELEASE.md` is generated from the release template and
commit subjects since the preceding ancestor version.

RIME compares the schema's modification time with its cached build record.
If an extractor preserves a constant ZIP timestamp across upgrades, RIME
can keep the old key bindings even after redeployment. The packager derives
the schema timestamp from the first 28 bits of its SHA-256, in two-second
ZIP ticks. It reserves the ZIP epoch for the other files. This timestamp
is a cache hint and can move backwards. Replace both YAML files on
upgrade, including files that appear older, then redeploy.

## GitHub Actions

Checks run for changes targeting the development or stable branch. Python
tests, source regeneration and packaging run on Linux, macOS and Windows.
An additional Linux job installs librime and tests actual deployment and
input sequences. These engine and Python checks do not constitute mobile
or desktop frontend GUI certification.

After a successful stable-branch push, the publication job creates the
cuneiform-tagged release, uploads the ZIP, manifest and checksums, and marks
it as the latest release. The same pipeline can be dispatched on the stable
branch to retry publication. A published version is left unchanged; edit
`VERSION.json` to publish a new version. Draft retries are permitted only
for the same target commit, and existing tags are never moved. Drafts are
looked up in the authenticated, paginated release list so an interrupted
publication resumes the existing draft rather than creating a duplicate.

Existing lightweight and annotated tags are checked against their final
commit target. Annotated references are resolved through the Git Tags API,
following at most 16 tag objects. Cycles, malformed references, non-commit
targets and commit mismatches stop publication without moving any tag.
See the [Git Tags API](https://docs.github.com/en/rest/git/tags#get-a-tag).

Workflow concurrency uses `queue: max` without canceling active runs, so
additional pending releases do not replace earlier pending runs. GitHub
allows up to 100 pending runs in this queue; arrivals beyond that limit are
canceled. FIFO follows the order runs start waiting, not dispatch order.
See [workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency).

The publication job alone receives write access to repository contents.
Pull-request jobs cannot publish. Action dependencies are pinned to commit
IDs. The release-note template is `.github/release-template.md`. Its English
reference text is `.github/release-template.en.md`; both use the same three
placeholders. The English text is retained as a source reference, not emitted
as a release asset. GitHub release notes intentionally use only the
Akkadian template. Published notes include installation, verification, source and
license information in addition to the change list. When there is no earlier
release in the current history, the list starts with the recorded history.

## References

- [Unicode cuneiform numeric signs](https://www.unicode.org/charts/PDF/U12400.pdf)
- [Oracc mathematical notation](https://oracc.museum.upenn.edu/doc/help/editinginatf/maths/)
- [GitHub Actions events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
