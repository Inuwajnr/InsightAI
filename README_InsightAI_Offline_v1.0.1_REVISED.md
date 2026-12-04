# InsightAI Offline

> Your Data. Your Intelligence. Your Insights.

InsightAI Offline is a Windows desktop application for working with
datasets, cleaning and analysing data, creating visualisations, and
exploring AI-assisted insights.

**Publisher / Trading Name:** Mega-City-Tech-Hub\
**Copyright Holder:** Muhammed Abdullahi Inuwa\
**Current reviewed release:** v1.0.1

Mega-City-Tech-Hub is currently a trading name and is not represented as
a registered company or a separate legal person.

------------------------------------------------------------------------

## Overview

InsightAI Offline brings common data-analysis workflows into a desktop
application. Users can open supported datasets, inspect and clean data,
run analyses, create charts, and use optional AI-assisted features.

The application is designed for local desktop workflows. Optional AI
features use Ollama and a locally installed language model by default.
The optional AI setup process may require an internet connection to
download the required software and model.

## Features

The reviewed project includes the following application areas:

-   Import CSV and Excel workbooks
-   Select worksheets from supported Excel workbooks
-   Preview datasets
-   Clean datasets
-   Generate descriptive statistics
-   Perform correlation analysis
-   Create charts and visualisations
-   Merge datasets
-   Use Pivot Table functionality
-   Explore data-analysis results
-   Use the Document Assistant
-   Use AI Chat with a configured Ollama service

Feature availability may depend on the application version and
configuration.

### Database status

The supplied v1.0.1 source archive contains empty database placeholder
files. The inspected application source did not establish an active
SQLite database implementation or database-backed chat-history storage.

For that reason, this README does not describe SQLite database support
as an implemented application feature.

## AI Features and Internet Requirements

InsightAI's reviewed AI integration is configured to communicate with
Ollama at:

`http://localhost:11434`

With this default configuration, prompts and relevant dataset-derived
context are sent to the Ollama service running on the same computer.

The installer includes an optional AI setup task that can install Ollama
and download the `qwen3:8b` model. Internet access is required when
these downloads are needed.

If you configure a remote Ollama endpoint or another external AI
service, prompts and dataset-derived information may be processed
outside your computer. Review the destination's terms and privacy
practices before sending confidential or personal data.

Ollama and language models are third-party products and are subject to
their own licences and terms. They may need to be installed or obtained
separately.

## Technology

The reviewed project uses or references technologies including:

-   Python
-   CustomTkinter
-   pandas
-   NumPy
-   Matplotlib
-   OpenPyXL
-   Pillow
-   Ollama integration for optional local AI features

The exact third-party components included in a particular release are
determined by that release's build and packaging configuration. Refer to
the accompanying third-party notices in an authorised distribution.

## Project Structure

The source project contains application code and supporting resources
organised into areas such as:

``` text
InsightAI/
├── core/
├── data/
├── database/
├── ui/
├── main.py
├── InsightAI.spec
└── InsightAI_Installer.iss
```

The exact files and folders may change between releases.

## Running from Source

The source archive reviewed for v1.0.1 contains an empty
`requirements.txt`. Therefore, the standard
`pip install -r requirements.txt` command is not currently a reliable
installation method for this archive.

For development:

1.  Use a compatible Python installation.
2.  Create and activate a virtual environment.
3.  Install the runtime dependencies required by the current source
    code.
4.  Install and configure Ollama separately if you want to use the AI
    features.
5.  Run the application from the project directory:

``` bash
python main.py
```

A complete, version-pinned dependency file should be maintained before
publishing reproducible developer setup instructions.

## Windows Installer

The v1.0.1 installer is built using the project's Inno Setup script:

`InsightAI_Installer.iss`

The optional AI setup task may download Ollama and the Qwen3:8b model.
Review the installer prompts and choose the optional task according to
your needs.

## Privacy and Data Handling

Application preferences are stored locally in a JSON settings file. On
Windows, the reviewed settings manager uses:

`%APPDATA%\InsightAI\settings.json`

When AI features are used, prompts and relevant dataset-derived context
are sent to the configured Ollama endpoint. The default endpoint is
local, but a remote endpoint can process that information elsewhere.

Do not send confidential or personal information to a remote AI service
unless you are authorised to do so and have reviewed the service's
privacy practices.

Refer to the accompanying Privacy Policy for further information. The
policy should be checked against the exact release and configuration
being distributed.

## Commercial Licensing

**InsightAI Offline is proprietary commercial software. All rights are
reserved by the Copyright Holder, except for rights expressly granted
under the applicable licence and any rights that cannot lawfully be
restricted.**

Use, copying, redistribution, modification, and other permissions are
governed by the applicable Proprietary Commercial Software Licence and
End User Licence Agreement supplied with an authorised release.

Third-party components remain subject to their own licence terms. The
InsightAI proprietary licence does not replace or override those
third-party licences.

Do not assume that this project is licensed under the MIT License.

## Author and Publisher

**Copyright Holder:** Muhammed Abdullahi Inuwa\
**Publisher / Trading Name:** Mega-City-Tech-Hub\
**Product:** InsightAI Offline

GitHub repository:

https://github.com/Inuwajnr/InsightAI

For purchase, licensing, or support enquiries, use the official contact
details supplied with your authorised copy or sales materials.

------------------------------------------------------------------------

**Copyright © 2026 Muhammed Abdullahi Inuwa. All rights reserved.**

Mega-City-Tech-Hub is a trading name used by the Copyright Holder.
