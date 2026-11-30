# FileForge

FileForge generates test files with random names and extensions.
By default, the files are empty. Use `-cc` to fill them with plain placeholder text.

## Usage

Run these commands in PowerShell from the project folder:

```powershell
mkdir test-output
python .\src\fileforge\FileForge.py -a 5 -cc -p .\test-output
```

- `-a 5` sets the number of files to generate.
- `-cc` adds placeholder text to the files.
- `-p` sets the output folder.
- `-h` shows all available options.