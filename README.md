# SecScript

![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**A scripting language for security-focused tasks.**

SecScript is a Python-based scripting language designed to simplify common security operations and make security-related workflows easier to write and automate.

It brings together functionality for networking, web requests, cryptography, and remote connections in one scripting environment, with the goal of reducing repetitive code and making security tasks more straightforward.

## Official Website:

For more information about this project, view [Sec-Script official Website](https://acdr-code.github.io/Sec-Script-Website/)

## Features

- **Networking:** DNS operations, network scanning, and banner-related functionality.
- **Traffic Analysis:** ARP operations and packet sniffing.
- **Web:** HTTP requests and web indexing.
- **Cryptography:** Hashing utilities.
- **Remote Connections:** SSH client functionality.
- **Certificates:** TLS certificate checking.

SecScript also includes its own grammar, AST builder, interpreter, and error-handling system.

## Installation

SecScript provides installation scripts for Windows, Linux, and macOS.

### 1. Download the installer

Open the [SecScript Releases](https://github.com/acdr-code/Sec-Script/releases) page.

1. Select the release you want to install.
2. Expand the **Assets** section.
3. Download the installer matching your operating system:

| Operating System | Installer |
|---|---|
| Windows | `install.ps1` |
| Linux | `install.sh` |
| macOS | `install-macos.sh` |

### 2. Run the installer

Open a terminal in the directory where you downloaded the installer.

**Windows (PowerShell):**

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
.\install.ps1
```

**Linux:**

```bash
bash ./install.sh
```

**macOS:**

```bash
bash ./install-macos.sh
```

The installer handles the required dependencies and installs SecScript.

### 3. Verify the installation

After installation, run:

```bash
seclang --help
```

If the command is not recognized, open a new terminal session and try again.

## Usage

After installation, run a SecScript file using:

```bash
seclang path/to/file.secs
```

For example:

```bash
seclang tests/ex.secs
```

You can also use an absolute path:

```bash
seclang /path/to/project.secs
```

## Project Structure

```text
SecScript/
├── .github/
│   └── workflows/
│       ├── linux.yml
│       ├── macos.yml
│       ├── windows.yml
│       ├── workflow.sectest
│       └── module_test.sectest
│
├── core/
│   ├── ASTBuild.py
│   ├── ASTNode.py
│   ├── errorHandler.py
│   ├── Grammar.py
│   └── interpreter.py
│
├── fileio/
│
├── installers/
│   ├── install.sh
│   ├── install.ps1
│   └── install-macos.sh
│
├── security/
│   ├── cert/
│   ├── crypto/
│   ├── network/
│   ├── remote/
│   ├── traffic/
│   └── web/
│
├── tests/
│
├── utills/
│
├── main.py
├── pyproject.toml
├── requirements.txt
├── BUILD.md
├── README.md
└── LICENSE
```

SecScript also uses GitHub Actions to test both released installers and the current repository source across supported operating systems.

## Development

Clone the repository:

```bash
git clone https://github.com/acdr-code/Sec-Script.git
cd Sec-Script
```

Install the project in editable mode:

```bash
pipx install --editable .
```

Changes to the source code will then be reflected without reinstalling the package.

## Roadmap

- [ ] Expand networking capabilities
- [ ] Improve service detection and banner functionality
- [ ] Add malware analysis features
- [ ] Add digital forensics helpers
- [ ] Build a proper documentation website

## License

SecScript is licensed under the [Apache License 2.0](LICENSE).