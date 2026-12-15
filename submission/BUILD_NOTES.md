# Build notes

## ePrint revision

Built with:

```sh
cd paper
tectonic main.tex
```

Verified output: `submission/eprint-2026-3290-revision.pdf`, 25 pages.

## CiC anonymous draft

Built with:

```sh
cd paper
tectonic cic2027.tex
```

Verified output: `submission/cic2027-anonymous-longpaper-draft.pdf`, 29 pages total; bibliography starts at page 28. PDF metadata author is `hidden for submission`; text scan found no name, email, or repository identity leak.

`paper/iacrcc.cls` is the upstream 2025-12-29 v0.78 class with one local compatibility workaround: the optional PDF reference-anchor use of the pdfTeX-style `\pdfdest` primitive was removed because this machine builds through Tectonic/XeTeX. It has no visual or scientific effect. Before final submission, rebuild with official TeX Live and the unmodified upstream class if available.

`paper/lineno.sty` is the current upstream CTAN/GitHub `lineno` package, vendored because the Tectonic bundle's version did not support the `sep=11pt` option required by the class.

The source tarballs were extraction-tested in a clean scratch directory and both PDFs rebuilt successfully.

## CRYPTO draft

`submission/crypto2027-anonymous-overlength-draft.pdf` is a preliminary LNCS conversion only. It is not submission-ready because its main body is over the expected 30-page limit. Do not submit this file as-is.
