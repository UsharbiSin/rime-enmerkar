# Contributing

## Development

Python 3.10 or newer is required for the build tools. RIME is needed only for
schema deployment and integration tests.

```sh
python3 -m unittest discover -s tests -v
python3 -m tools.build_dictionary --check
```

The dictionary is generated from the files pinned in `data/enmerkar.lock.json`
and `data/ogsl.lock.json`. Edit the generator and regenerate the entries.
Keep the primary codes aligned with the pinned US QWERTŊ layout. Add regression
tests when changing extraction, normalization or version conversion.

Do not include user dictionaries, learned frequencies, credentials or RIME
runtime databases. Release archives contain portable source schemas, not
platform-specific compiled dictionaries.

## Branches

| Purpose | Branch |
| --- | --- |
| Stable | `𒁼` |
| Development | `𒆕` |
| Feature | `𒉋/…` |
| Fix | `𒋗𒋼𒋗𒊒𒌝/…` |
| Documentation | `𒁾/…` |
| Tests | `𒁀𒀀𒊒𒌝/…` |
| Data refresh | `𒌓𒁺𒋳/…` |
| Maintenance | `𒈾𒍝𒀸/…` |
| Release | `𒊭𒉺𒊒𒌝/…` |

## Reporting problems

Include the operating system, RIME frontend and version, input sequence,
expected sign, actual candidates and relevant deployment errors. Remove any
personal text or account information from logs and screenshots.
