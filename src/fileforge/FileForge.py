import random
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("-a", type=int, help="File amount")
parser.add_argument("-cc", action="store_true", help="If this option is specified the files will contain content.")
parser.add_argument("-p", type=Path, default=Path("."), help="Path to Folder where the files will be created.")
parser.add_argument("-v", "--version", action="version", version="FileForge 1.0.0")
args = parser.parse_args()


fileCont = "Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam."

fileEnds = [".txt",
            ".log",
            ".csv",
            ".tsv",
            ".ini",
            ".inf",
            ".reg",
            ".bat",
            ".cmd",
            ".ps1",
            ".psm1",
            ".psd1",
            ".ps1xml",
            ".evtx",
            ".etl",
            ".blg",
            ".mof",
            ".mfl",
            ".rdp",
            ".lnk",
            ".url",
            ".manifest",
            ".wfw",
            ".cat",
            ".cer",
            ".p7b",
            ".pfx",
            ".sst",
            ".crl",
            ".req",
            ".pdf"
            ]



fileNames = ["Bank_Statement_November",
             "Work_Data_2026",
             "Shopping_List",
             "Household_Budget",
             "Vacation_Plans",
             "Meeting_Notes",
             "Internet_Bill",
             "Resume_Draft",
             "Tax_Notes_2025",
             "Moving_Checklist",
             "Banana_Bread_Recipe",
             "Birthday_Gift_Ideas",
             "Apartment_Search",
             "Car_Insurance_Details",
             "Weekend_Tasks",
             "School_Schedule",
             "Workout_Plan",
             "Book_Recommendations",
             "Home_Repair_Notes",
             "Meal_Plan_December",
             "Work_Hours_November",
             "Travel_Expenses_Berlin",
             "Mileage_Log_2026",
             "Customer_List",
             "Office_Inventory",
             "Monthly_Sales_Report",
             "Utility_Costs_2025",
             "Backup_Documents",
             "Copy_Files_To_USB",
             "Clean_Temp_Files",
             "Rename_Photos_By_Date",
             "Check_Disk_Space",
             "Map_Shared_Drive",
             "Printer_Setup",
             "Router_Settings",
             "Home_WiFi_Profile",
             "Desktop_Settings",
             "Windows_Update_Log",
             "Network_Diagnostics",
             "System_Events",
             "CPU_Usage_Report",
             "File_Sync_Settings",
             "Backup_Tools",
             "Office_Desktop",
             "Shared_Work_Folder",
             "Online_Banking",
             "Firewall_Backup",
             "Printer_Driver",
             "Company_Root_Certificate",
             "VPN_Certificate_Request"
             ]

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