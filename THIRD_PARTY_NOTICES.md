# THIRD-PARTY NOTICES

## InsightAI Offline

**Document version:** 1.0 (preliminary dependency inventory)\
**Review date:** 12 November 2026\
**Copyright in InsightAI's original code:** © 2026 Muhammed Abdullahi
Inuwa. All rights reserved.\
**Publisher / trading name:** Mega-City-Tech-Hub

## 1. Purpose and scope

InsightAI Offline uses Python packages and other third-party software.
Those components remain governed by their own copyright notices and
licence terms. This document records third-party packages identified in
the uploaded InsightAI project archive and the package environment
contained in that archive.

This notice does **not** relicense third-party components under
InsightAI's proprietary licence. The proprietary licence applies only to
the original InsightAI material to the extent owned by the Copyright
Holder.

## 2. Important audit limitation

The uploaded project archive contains a Python virtual environment
(`myenv`), a PyInstaller build directory, and a packaged application
directory. Its `requirements.txt` is empty. The PyInstaller
specification does not list hidden imports, and the archive does not
provide a complete, authoritative software bill of materials for the
final installer.

Accordingly: - Package versions below are those recorded in the uploaded
`myenv` metadata, not a guarantee that every package is included in the
customer installer. - Some packages may be development/build tools or
unused packages. - The final installer must be inspected separately to
establish exactly which packages, fonts, assets, runtimes, and licence
texts are redistributed. - Do not treat this preliminary inventory as
proof that all third-party licence obligations have been discharged.

## 3. Direct third-party packages identified in InsightAI source imports

The following third-party packages are directly referenced by the
non-archived application source files inspected in the project archive.
Versions and licence descriptions are taken from the package metadata or
licence file in the archived virtual environment.

  ------------------------------------------------------------------------
  Component                         Recorded version Licence indicated by
                                                     package
                                                     files/metadata
  --------------------- ---------------------------- ---------------------
  CustomTkinter                                6.0.0 MIT

  pandas                                       3.0.3 BSD 3-Clause

  Matplotlib                                  3.11.0 Matplotlib License
                                                     Agreement

  NumPy                                        2.5.0 BSD-style licence;
                                                     see bundled NumPy
                                                     licence text

  Pillow                                      12.2.0 MIT-CMU

  pypdf                                       6.19.0 BSD-style licence;
                                                     see bundled licence
                                                     text

  python-docx                                  1.2.0 MIT

  requests                                    2.34.2 Apache-2.0

  seaborn                                     0.13.2 BSD

  squarify                                     0.4.4 Apache-2.0

  tksheet                                      7.6.0 MIT; includes
                                                     third-party Lucide
                                                     icon notices

  openpyxl                                     3.1.5 MIT

  OpenAI Python SDK                           3.19.2 Apache-2.0
  ------------------------------------------------------------------------

**Interpretation:** A source import shows that a package is referenced
in source code; it does not by itself prove that the package is present
in every build or installer. The exact packaged set must be confirmed
against the final release artifact.

## 4. Additional packages recorded in the archived environment

The following additional distributions were found in the archived
virtual environment. They may be transitive dependencies, optional
integrations, build utilities, or unused packages. Their presence in
`myenv` alone does not establish that they are redistributed to
customers.

  ------------------------------------------------------------------------------
  Component                               Recorded version Licence indicated by
                                                           metadata
  --------------------------- ---------------------------- ---------------------
  altgraph                                          0.17.5 MIT

  annotated-types                                    0.8.0 MIT

  anyio                                             4.15.1 Licence metadata
                                                           requires confirmation

  autocommand                                        2.2.2 LGPL-3.0

  backports.tarfile                                  1.2.0 MIT

  certifi                                        2026.7.22 MPL-2.0

  charset-normalizer                                 3.5.1 MIT

  contourpy                                          1.3.3 BSD 3-Clause

  cycler                                            0.12.1 BSD

  darkdetect                                         0.8.0 BSD-3-Clause

  et-xmlfile                                         2.0.0 MIT

  fonttools                                         4.63.0 MIT

  h11                                               0.16.0 MIT

  httpcore2                                         2.13.1 BSD

  httpx2                                            2.13.1 BSD

  idna                                                3.20 Licence metadata
                                                           requires confirmation

  importlib_metadata                                 8.7.1 Licence metadata
                                                           requires confirmation

  jaraco.context                                     6.1.0 Licence metadata
                                                           requires confirmation

  jaraco.functools                                   4.4.0 Licence metadata
                                                           requires confirmation

  jaraco.text                                        4.0.0 MIT

  jiter                                             0.17.0 Licence metadata
                                                           requires confirmation

  kiwisolver                                         1.5.0 BSD

  lxml                                               6.1.1 BSD-3-Clause

  more-itertools                                    10.8.0 Licence metadata
                                                           requires confirmation

  packaging                                  26.0 and 26.2 Licence metadata
                                                           requires confirmation

  pefile                                         2024.8.26 MIT

  pip                                               26.2.1 Licence metadata
                                                           requires confirmation

  pydantic                                          2.13.5 Licence metadata
                                                           requires confirmation

  pydantic-core                                     2.46.5 Licence metadata
                                                           requires confirmation

  PyInstaller                                       6.22.3 GPL-2.0-or-later with
                                                           PyInstaller's special
                                                           exception for
                                                           distributing non-free
                                                           programs

  pyinstaller-hooks-contrib                         2026.8 Apache-2.0 and
                                                           GPL-2.0 metadata;
                                                           review included files
                                                           and applicable terms

  pyparsing                                          3.3.2 Licence metadata
                                                           requires confirmation

  python-dateutil                              2.9.0.post0 BSD or Apache-2.0

  pywin32-ctypes                                     0.2.3 BSD-3-Clause

  six                                               1.17.0 MIT

  sniffio                                            1.3.1 MIT or Apache-2.0

  truststore                                        0.10.4 Licence metadata
                                                           requires confirmation

  typing-inspection                                  0.4.4 Licence metadata
                                                           requires confirmation

  typing_extensions                                 4.16.0 Licence metadata
                                                           requires confirmation

  tzdata                                            2026.2 Apache-2.0

  urllib3                                            2.8.0 Licence metadata
                                                           requires confirmation

  wheel                                             0.46.3 Licence metadata
                                                           requires confirmation

  zipp                                              3.23.0 Licence metadata
                                                           requires confirmation
  ------------------------------------------------------------------------------

The phrase "licence metadata requires confirmation" is intentional. The
archive's package metadata did not provide a sufficiently clear licence
identifier in the fields inspected. Before redistributing a package,
retain and review its actual licence file and notices rather than
guessing its licence.

## 5. Components requiring special attention before commercial distribution

### 5.1 PyMuPDF

The archived environment contains **PyMuPDF 1.27.2.3**. Its package
metadata identifies dual licensing under **GNU AGPL v3.0 or the Artifex
Commercial Licence**.

The inspected application source import scan did not identify a direct
`fitz`/PyMuPDF import in the non-archived application files. This does
not prove that PyMuPDF is absent from the final build. Confirm whether
it is bundled or used by any dynamically loaded module. If it is
distributed, obtain legal review and determine the applicable licence
path before release. Do not assume that InsightAI's proprietary licence
overrides PyMuPDF's terms.

### 5.2 PyInstaller

The archived environment contains **PyInstaller 6.22.3**. Its metadata
states GPL-2.0-or-later with a special exception allowing PyInstaller to
build and distribute non-free programs, including commercial ones.
Preserve the applicable PyInstaller notices and confirm the terms for
the exact version used in the release build.

### 5.3 CustomTkinter and tksheet assets

The archived environment includes CustomTkinter and tksheet. The tksheet
licence file also contains a separate notice for Lucide Icons assets.
Preserve the relevant notices when those assets are included in a
redistributed build.

### 5.4 Matplotlib fonts and other bundled assets

The archive includes Matplotlib font licence files, including DejaVu and
STIX notices, and Tcl/Tk licence material in the packaged application
directory. These notices must be retained if the corresponding
fonts/runtime components are redistributed. Inspect the final installer
for all bundled font and asset notices.

### 5.5 Optional AI software and models

The source includes integration code for external AI tooling. Optional
software such as Ollama and language models (including Qwen variants, if
used) may be separately installed or obtained. They are not
automatically covered by this document. Each separately distributed or
recommended model/runtime must be checked against its own licence, use
restrictions, and redistribution conditions. If InsightAI downloads or
bundles a model, document that exact model and version separately.

## 6. Required redistribution practice

Before publishing or supplying a customer installer:

1.  Generate a software bill of materials from the exact release build,
    not merely from the development virtual environment.
2.  Confirm every package, native library, font, icon set, runtime, and
    other asset actually shipped.
3.  Preserve required copyright, licence, attribution, and disclaimer
    notices.
4.  Include the full licence texts where the applicable licence requires
    them or where needed to satisfy its notice obligations.
5.  Verify the licences of any optional AI model/runtime and any
    downloaded components.
6.  Keep the InsightAI proprietary licence separate from third-party
    notices.
7.  Recheck this document whenever dependencies or bundled assets
    change.

## 7. Source archive observations

The uploaded source archive contains an empty `requirements.txt` and a
virtual environment. For reproducible commercial builds, maintain a
reviewed dependency lock or requirements file that records the exact
direct dependencies and versions. Keep development/build-only
dependencies separate from runtime dependencies.

The source archive also contains build and environment folders. A clean
source release should be prepared separately and should not expose local
databases, virtual environments, Git history, or build outputs unless
there is a deliberate reason to distribute them.

## 8. Disclaimer

This document is a preliminary third-party component inventory based on
the uploaded project archive. It is not a legal opinion, a complete
SBOM, or confirmation that the final installer complies with every
third-party licence. A qualified software-licensing lawyer should review
the final packaged component list and required notices before commercial
distribution.

------------------------------------------------------------------------

**Product:** InsightAI Offline\
**Copyright Holder:** Muhammed Abdullahi Inuwa\
**Publisher / Trading Name:** Mega-City-Tech-Hub
