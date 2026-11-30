import random
import argparse
from .file_data import fileNames, fileEnds, fileCont
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("-a", type=int, help="File amount")
parser.add_argument("-cc", action="store_true", help="If this option is specified the files will contain content.")
parser.add_argument("-p", type=Path, default=Path("."), help="Path to Folder where the files will be created.")
parser.add_argument("-v", "--version", action="version", version="FileForge 1.0.0")
args = parser.parse_args()




def genName():
    rN = random.randint(0, len(fileNames)) -1
    rE = random.randint(0, len(fileEnds)) -1

    fileName = fileNames[rN] + fileEnds[rE]
    return fileName

def main():

    try:
        for i in range(args.a):
            file_path = args.p / genName()
            print(file_path)
            with file_path.open('w', encoding="utf-8") as file:
                if args.cc:
                    file.write(fileCont)
    except:
        print("start with correct args")
        print("-h or --help")

    


if __name__ == "__main__":
    main()