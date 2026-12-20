# Attribution and licensing

Original code and documentation are distributed under the MIT license in
`LICENSE`. This license does not replace the terms of third-party data or
software.

## OGSL

Sign and reading data is derived from **OGSL (Oracc Global Sign List)**,
maintained by the Oracc project.

- XML export: <https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml>
- Source repository: <https://github.com/oracc/coredata>
- Project: <https://oracc.museum.upenn.edu/ogsl/>
- Licensing policy: <https://oracc.museum.upenn.edu/doc/about/>

`data/ogsl.lock.json` records the source revision, download URL and SHA-256.
The generated dictionary extracts encoded sign strings and their direct
reading values, normalizes the keyboard codes and removes duplicate pairs.
It is a derivative dataset, not an independent lexicographical edition.

Oracc's general policy places its content under Creative Commons
Attribution-ShareAlike 3.0 Unported unless otherwise stated. The XML export
has no embedded license notice. OGSL attribution and the applicable Oracc
terms must accompany redistributed data; the project's MIT license does not
apply to that data. Consult Oracc for any source-specific licensing questions.

## Enmerkar

The primary composition table and US QWERTŊ keyboard layout are adapted from
[Enmerkar by eggrobin](https://github.com/eggrobin/Enmerkar/tree/90f3c505325328fba76f142a38033e93f6e7cb71).
[The source lock](data/enmerkar.lock.json) identifies the exact files.
Enmerkar credits the [OGSL project](https://github.com/oracc/osl)
for its sign list under CC BY-SA 3.0, with upstream adjustments.
This project adapts the US layout to use `j` for ŋ and `y` for y and supplements
the table with the OGSL export described above.
The upstream copyright and license notice is retained in
`LICENSES/Enmerkar.txt`. No upstream fonts are included.

This is an independent RIME input scheme, not an official release of
Enmerkar, Oracc or any RIME frontend.

## RIME and frontends

RIME, Fcitx5, IBus, Squirrel, Weasel, Trime and Hamster are independent
projects. Their software remains subject to their respective licenses.
