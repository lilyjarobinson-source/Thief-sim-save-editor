import os
from tkinter.filedialog import askdirectory
from ThiefMenu import menu
class setUpMenu(menu):
    def __init__(self):
        super().__init__()
        self.isAffectedBySaveChange = False
        self.path = ""

    def assignIconFunctions(self):
        self.icons["setPathButton"].bindFunction(self.setPath)
        self.icons["findButton"].bindFunction(self.searchForPath)
    
    def initialise(self, kwargs):
        self.icons["warningLabel"].set("It is recommended you back up your save file as I did not employ testers")
        self.checkFileAndContinue()
        self.checkForPath()

    def checkForPath(self):
        try:
            file = open("editor_data/savePath.txt", "r")
            self.path = file.read()
            file.close()
            self.icons["pathEntry"].set(self.path)
        except:
            pass

    def setPath(self):
        self.path = self.icons["pathEntry"].get()
        thiefPath = False
        if self.path != "":
            for root, dirs, files in os.walk(self.path):
                for i in dirs:
                    if len(i) == 9 and root == self.path and i.startswith("Profile_"):
                        try:
                            if int(i[-1]) < 4:
                                thiefPath = True
                        except:
                            pass
        if thiefPath:
            file = open("editor_data/savePath.txt", "w")
            file.write(self.path)
            file.close()
        else:
            self.icons["warningLabel"].set("Not a valid path, must have thief simulator profiles!")
        self.checkFileAndContinue()


    def checkFileAndContinue(self):
        pathExists = False
        try:
            file = open("editor_data/savePath.txt", "r")
            self.path = file.read()
            file.close()
            if len(self.path) > 0:
                pathExists = True
        except:
            return None
        self.main.getSavePath()
        if pathExists:
            self.main.checkForProfile()

    def searchForPath(self):
        directory = askdirectory()
        if directory != "":
            self.icons["pathEntry"].set(directory)
