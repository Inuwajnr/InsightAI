#define MyAppName "InsightAI Offline"
#define MyAppVersion "1.0.1"
#define MyAppPublisher "InsightAI"
#define MyAppExeName "InsightAI Offline.exe"

[Setup]
AppId={{8F6E7E5A-2B42-4A6D-9A4E-123456789ABC}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

LicenseFile=installer\legal\EULA.txt

DefaultDirName={autopf}\InsightAI Offline
DefaultGroupName={#MyAppName}

OutputDir=installer
OutputBaseFilename=InsightAI_Offline_Setup

Compression=lzma
SolidCompression=yes

ArchitecturesInstallIn64BitMode=x64

SetupIconFile=assets\insightai.ico
UninstallDisplayIcon={app}\{#MyAppExeName}

PrivilegesRequired=admin

[Tasks]
Name: "installai"; Description: "Install local AI assistant (Ollama and Qwen3:8b; requires internet)"; Flags: unchecked

[Files]
Source: "dist\InsightAI Offline\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

Source: "scripts\setup_ai.ps1"; DestDir: "{app}\scripts"; Flags: ignoreversion

Source: "installer\legal\*"; DestDir: "{app}\legal"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{app}\scripts\setup_ai.ps1"""; Description: "Set up the local AI assistant"; Tasks: installai; Flags: postinstall waituntilterminated runasoriginaluser

Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: nowait postinstall skipifsilent