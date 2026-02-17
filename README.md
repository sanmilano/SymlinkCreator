# Symlink Creator

> **Context**: Many AI and Machine Learning workflows involve managing massive model files (Checkpoints, LoRAs, VAEs) across multiple tools. Relocating these gigabytes of data is inefficient and wastes storage. **Symbolic Links** are the elegant solution, effectively mirroring files without duplication. However, Windows doesn't make creating them intuitive.
>
> I built the **Symlink Creator** to solve this frustration: a simple, one-click interface to link your models and folders exactly where you need them, instantly.

![Symlink Creator Screenshot](UI.png)

## Features

-   **One-Click Symlinks**: Easily create symbolic links for files or folders.
-   **Modern Dark UI**: A clean, Windows 11-style interface.
-   **Auto-Admin Execution**: Automatically handles the necessary permissions (UAC) to create system links.
-   **Smart Inputs**: Auto-fills link names and validates paths before creation.

## Important Note on Permissions

**This is a Windows-only application.**

Creating symbolic links on Windows is a system-level operation that requires **Administrator Privileges**.
-   When you launch or use the app, Windows will prompt you with a **User Account Control (UAC)** dialog.
-   **This is normal and safe.** The app only uses these rights to execute the `os.symlink` command.

## Pre-requisites

-   **Operating System**: Windows 10 or Windows 11.
-   **Python**: You need Python 3.8+ installed. [Download Python](https://www.python.org/downloads/)

## Installation

### Option 1: The Easy Way (Recommended)

1.  Clone or download this repository.
2.  Double-click `run_symlink_creator.bat`.
3.  The script will automatically:
    -   Create a secure virtual environment.
    -   Install all dependencies.
    -   Launch the application.

### Option 2: Manual Installation

If you prefer to manage it yourself via terminal:

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/symlink-creator.git
    cd symlink-creator
    ```

2.  **Create a Virtual Environment** (Optional but recommended):
    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the App**:
    ```bash
    python symlink_creator_gui.py
    ```

## Usage

1.  **Select Source**: Choose the folder or file you want to link FROM (e.g., your actual heavy model file).
2.  **Select Destination**: Choose the folder where you want the link to appear (e.g., the `models` folder of another AI tool).
3.  **Name Your Link**: Give it a name (defaults to the original filename).
4.  **Create**: Click the big blue button. Done!

## License

**License Type**: MIT License with Non-Sale Clause

This project is open source and strictly intended to remain free.
-   You **CAN** use this for personal or commercial workflows (e.g., in your job).
-   You **CAN** modify, fork, and build upon this code.
-   You **CANNOT** sell this application or its derivatives as a standalone commercial product.

See [LICENSE](LICENSE) for details.
