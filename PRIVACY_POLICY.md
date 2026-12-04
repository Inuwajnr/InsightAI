# PRIVACY POLICY

## InsightAI Offline

**Policy version:** 1.1 -- Preliminary\
**Effective date:** 12 November 2026\
**Last reviewed:** 12 November 2026

**Product:** InsightAI Offline\
**Copyright Holder:** Muhammed Abdullahi Inuwa\
**Publisher / Trading Name:** Mega-City-Tech-Hub

Mega-City-Tech-Hub is currently used as a trading name by the Copyright
Holder. This policy does not represent it as a registered company or a
separate legal person.

> **Draft status:** This policy has been updated using findings from a
> review of the uploaded InsightAI source archive and installer script.
> It remains preliminary until the final customer installer, runtime
> network behaviour, database handling, and the publisher's actual sales
> and support practices have been verified. It should be reviewed by a
> qualified Nigerian privacy/data-protection lawyer before publication.

## 1. ABOUT THIS POLICY

This Privacy Policy explains how information may be handled when you use
InsightAI Offline or contact the publisher about a purchase, licence, or
support request.

InsightAI Offline is a desktop data-analysis application designed for
local use. The reviewed source code shows that application preferences
are stored locally and that the AI features are configured to
communicate with an Ollama service at `http://localhost:11434` by
default.

The optional AI setup task in the reviewed installer can download Ollama
and the Qwen3:8b model from the internet when selected and when those
components are not already installed. Therefore, not every setup
activity is offline.

This policy describes the reviewed project archive and installer script.
A different build, configuration, third-party tool, or future version
may behave differently.

## 2. INFORMATION YOU CHOOSE TO PROCESS IN THE APPLICATION

Depending on the features you use, you may select or enter:

-   CSV and Excel datasets;
-   TXT, DOCX, and PDF documents opened in the Document Assistant;
-   questions, prompts, and instructions entered into AI Chat or
    Document Assistant;
-   analysis selections, chart settings, and export preferences; and
-   file paths and worksheet selections needed to work with your files.

Your datasets and documents may contain personal information about you
or other people. You are responsible for ensuring that you have the
authority and lawful basis required to access, use, and analyse that
information.

## 3. LOCAL SETTINGS AND DATABASE FINDINGS

### 3.1 Local settings

The reviewed source code includes a settings manager that saves
application preferences in a local JSON file.

On Windows, the settings file is stored under:

`%APPDATA%\InsightAI\settings.json`

If the Windows `APPDATA` environment variable is unavailable, the code
uses a settings folder under the user's home directory:

`~/.insightai/settings.json`

The settings structure includes preferences such as:

-   appearance mode and accent colour;
-   data preview settings, CSV delimiter, encoding, and preferred
    worksheet;
-   export format and preferred output folder;
-   session preferences, including a recent-files list and a
    restore-previous-session option;
-   performance preferences; and
-   an offline-first preference.

The reviewed source did not establish that the recent-files list is
actively populated or that previous dataset sessions are actually saved
and restored. The settings structure contains those preferences, but
their full runtime behaviour requires confirmation.

### 3.2 Database and chat-history findings

In the uploaded source archive, `database/app.db`,
`database/history.py`, and `database/sqlite.py` were empty files. The
inspected application source did not show an active SQLite database
implementation or database call sites.

The inspected AI Chat interface displays conversation text in the
application window. The source review did not identify code that saves
AI Chat messages to SQLite or another dedicated chat-history store.

These are findings about the supplied archive only. They do not
guarantee that a different build, later version, or external component
does not store information. The project should be re-audited if database
or chat-history functionality is implemented.

### 3.3 Your files and exports

The application allows you to select files to open and destinations for
exports. The reviewed source does not establish that the publisher
automatically receives a copy of the datasets or documents you open.
Files you choose to send to the publisher for support are handled
separately from ordinary local application use.

## 4. AI FEATURES AND HOW INFORMATION IS PROCESSED

### 4.1 Default local Ollama connection

The reviewed AI integration is configured to communicate with an Ollama
API at:

`http://localhost:11434`

The application sends generation requests to the local Ollama API
endpoint. With this default configuration, the request is addressed to
the Ollama service running on the same computer.

### 4.2 Information included in AI prompts

The reviewed source shows that AI-assisted dataset question processing
can include the following information in a prompt sent to Ollama:

-   the user's question;
-   dataset row and column counts;
-   column names and data types; and
-   sampled values from dataset columns.

For explanatory AI responses, the user's question and a relevant
analysis result may also be included in the prompt.

This means that dataset-derived information and user prompts may be
processed by the configured Ollama service when you use AI features.

### 4.3 Remote Ollama configurations

The default configuration uses localhost. If you change the Ollama
server address to a remote computer or hosted service, prompts and
dataset-derived context may be transmitted to and processed by that
remote destination.

You are responsible for checking the destination and its privacy and
security practices before sending personal, confidential, commercially
sensitive, or regulated information to a remote endpoint.

### 4.4 Ollama and language models

Ollama and language models, including Qwen model variants, are
third-party software. They may need to be installed or downloaded
separately and are governed by their own terms, licences, and privacy
practices.

The reviewed installer includes an optional AI setup task. If selected,
its setup script can download the Ollama installer from the official
Ollama download address and retrieve the `qwen3:8b` model using Ollama's
model-pull command when the relevant components are not already
installed.

These downloads require internet access. This policy does not claim that
installing, downloading, updating, or using third-party AI software is
always network-free.

### 4.5 Other external APIs

The archived development environment contains the OpenAI Python SDK.
However, the inspected customer application source and visible packaged
distribution tree did not establish an active OpenAI API call in the
reviewed release materials.

The presence of an SDK in a development environment is not proof that
customer prompts or datasets are sent to OpenAI. The final executable
and its runtime network behaviour must be tested before making a
definitive statement about every possible integration.

## 5. INFORMATION THE PUBLISHER MAY RECEIVE

The reviewed application source did not establish a publisher-operated
account system, telemetry endpoint, automatic dataset-upload service, or
analytics service.

This is a limited source-code finding. It is not a guarantee about
future releases, third-party software, external integrations, or the
publisher's separate sales and support operations.

When you contact the publisher, request a quote, purchase a licence, or
ask for support, you may choose to provide information such as:

-   your name and contact details;
-   organisation or business name, if applicable;
-   purchase, invoice, or licence reference;
-   edition purchased and installation details needed to verify a
    purchase or provide support; and
-   details, screenshots, logs, or files that you choose to send with a
    support request.

The publisher should request only information reasonably necessary for
the relevant sales, licence administration, or support purpose. Do not
send passwords, licence secrets, confidential datasets, or sensitive
personal information unless genuinely necessary and an appropriate
secure method has been provided.

The publisher's actual sales, payment, licence administration, and
support channels must be confirmed and documented before this policy is
issued as final.

## 6. PURPOSES FOR USING INFORMATION

Information provided directly to the publisher may be used, where
applicable, to:

-   respond to enquiries and support requests;
-   process orders and issue invoices or purchase confirmations;
-   verify purchases and administer licences;
-   provide updates and technical support during an included or renewed
    support period;
-   investigate faults and improve product reliability; and
-   comply with applicable legal obligations and resolve disputes.

Information processed locally by the application is used to provide the
feature you choose, such as loading, cleaning, analysing, visualising,
or exporting data, or generating an AI-assisted response.

## 7. DISCLOSURE AND SHARING

The reviewed source archive did not identify an automatic function that
uploads the datasets you open to the publisher. The reviewed source also
did not establish an active SQLite history store.

Information may nevertheless be processed or shared:

-   by the local Ollama service when you use AI features;
-   by a remote Ollama endpoint or other external service if you
    configure or choose one;
-   by third-party providers when you independently install or use their
    software or services;
-   when you choose to send information to the publisher for support;
-   with professional advisers or service providers who need information
    for a legitimate business purpose and are subject to appropriate
    confidentiality obligations; or
-   where disclosure is required by applicable law or a lawful
    authority.

Any future cloud, telemetry, crash-reporting, licence-verification,
payment, or analytics feature must be assessed and this policy updated
before that feature is released.

## 8. DATA SECURITY

The application stores certain preferences locally. The security of
local datasets, documents, settings, exports, and any local AI
installation also depends on your operating system, account permissions,
device security, backups, and third-party software configuration.

You should:

-   protect your computer with an appropriate password and security
    updates;
-   restrict access to folders containing confidential data;
-   keep backups of important datasets and analysis outputs;
-   avoid using shared or public computers for sensitive information;
-   review the destination before exporting files; and
-   avoid sending confidential material to remote AI services unless
    authorised and appropriate safeguards are in place.

No software or storage method can be guaranteed to be completely secure.

## 9. RETENTION AND DELETION

Information stored in the local settings file remains on your computer
until you or your system remove it, subject to the application's
behaviour and your backups.

The reviewed settings manager includes a reset function for application
preferences. The source states that resetting settings does not delete
datasets or other files.

The database files in the supplied archive were empty, and no active
database persistence was identified in the inspected application source.
If a database, chat-history, or activity-history feature is introduced
in a later version, this section must be reviewed and updated to explain
what is stored and how it can be deleted.

Information sent directly to the publisher for sales, licence
administration, or support should be retained only for as long as
reasonably necessary for those purposes, applicable legal obligations,
accounting requirements, and dispute resolution. The publisher must
define and document actual retention periods before this policy is
finalised.

Deleting information from your computer does not delete information you
previously sent to a third-party provider or to the publisher.

## 10. YOUR PRIVACY RIGHTS

Depending on the circumstances and applicable law, you may have rights
to request access to personal information, correction, deletion,
restriction or objection to certain processing, or to make a complaint
to the relevant data-protection authority.

Requests concerning information held by the publisher should be made
using the contact details provided with your purchase or on official
InsightAI Offline sales materials. The publisher should verify the
identity and authority of the requester before disclosing or changing
personal information.

Where Nigeria's data-protection laws apply, requests will be handled in
accordance with applicable requirements, including the Nigeria Data
Protection Act 2023.

## 11. CHILDREN

InsightAI Offline is a general-purpose data-analysis tool and is not
specifically designed to collect personal information from children. If
you are a parent, guardian, school, or organisation using the Software
with children's information, you are responsible for ensuring that the
use and disclosure of that information comply with applicable law and
appropriate permissions.

## 12. INTERNATIONAL PROCESSING

The default Ollama configuration reviewed in the source sends generation
requests to a local endpoint on the same computer. This does not
describe or control a remote Ollama server or other external service
that you may configure or independently use.

If the publisher uses service providers located outside Nigeria to
process personal information received for sales, licensing, or support,
any applicable international transfer requirements must be addressed
under data-protection law.

## 13. CHANGES TO THIS POLICY

This policy may be updated when the Software's features, data practices,
third-party integrations, or legal requirements change. The version and
effective date will be updated when a revised policy is issued. Material
changes should be communicated through the product's official
distribution or support channels where reasonably practicable.

## 14. CONTACT

For privacy enquiries or requests concerning information held by the
publisher, use the contact details supplied with your purchase or on the
official InsightAI Offline sales materials.

**Copyright Holder:** Muhammed Abdullahi Inuwa\
**Publisher / Trading Name:** Mega-City-Tech-Hub\
**Product:** InsightAI Offline

**Contact details to insert before publication:**

-   Privacy contact email: \[Add official email address\]
-   Support or postal contact: \[Add appropriate contact details\]

------------------------------------------------------------------------

## 15. FINAL CHECKS REQUIRED BEFORE PUBLICATION

This policy must not be treated as final until the following matters are
confirmed:

1.  The exact runtime behaviour of the final customer installer and
    executable, including network connections.
2.  Whether the final release contains any external API integration not
    established by the source review.
3.  Whether users can configure a remote Ollama endpoint and how that
    setting is presented.
4.  Whether any future version introduces database storage, chat-history
    persistence, telemetry, crash reports, analytics, update checks, or
    licence verification.
5.  The actual information collected for purchases, payment, licence
    administration, and technical support.
6.  The identity of any payment processor, hosting provider, support
    platform, or other service provider that receives customer
    information.
7.  The publisher's retention periods and process for responding to
    privacy requests.
8.  The final privacy contact details.
9.  Whether any customer information is transferred outside Nigeria and
    what safeguards are used.
10. Whether any customer support workflow asks users to send datasets,
    logs, screenshots, or other potentially sensitive information.

**Draft status:** Preliminary working draft based on inspection of the
uploaded source archive and installer script. It is not a complete
runtime privacy audit or legal opinion. Have a qualified Nigerian
data-protection/privacy lawyer review it and verify the final
application and business practices before distributing it to customers.
