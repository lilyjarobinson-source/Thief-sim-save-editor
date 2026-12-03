from sys import path
classPath = __file__.split(__file__.split("\\")[-2])[0]
path.append(classPath + "program_data/framework")
from Main import main
from sorting import Sort
from time import time
from PlayerDataManager import playerDataManager
from ItemsDataManager import itemsDataManager
from tkinter import Tk, Label, Button

class main(main):
    def __init__(self, title, geometry):
        super().__init__(title, geometry)
        self.itemPosition = None
        self.profile = ""
        self.oldHash = 0
        self.changeRaised = False
        self.sortClass = Sort()
        self.settingsDictionary = {}
        self.path = ""
        self.playerDataManager = playerDataManager(self)
        self.itemsDataManager = itemsDataManager(self)

    def initialise(self):
        super().initialise()
        #self.root.iconbitmap(classPath + "/editor_data/images/icon32.ico")
        self.root.bind('<FocusIn>', lambda event : self.checkSaveChange())
        self.root.resizable(False, False)

    def activate(self, startingMenuKey):
        self.loadSettings()
        super().activate(startingMenuKey)
        
    def reloadMenu(self):
        self.loadSettings()
        super().reloadMenu()

    def changeMenu(self, targetMenu, ignoreHistory=True):
        self.loadSettings()
        super().changeMenu(targetMenu, ignoreHistory)
        
    def loadProfile(self, profile):
        self.profile = profile
        try:
            self.readFile("name_")
        except:
            self.changeProfile()
            return None
        self.writeEditorFile("loadedProfile", profile)
        self.changeMenu("mainMenu")

    def checkForProfile(self):
        try:
            profile = self.readEditorFile("loadedProfile")
        except:
            profile = "None"
            self.writeEditorFile("loadedProfile", profile)
        if profile != "None":
            self.loadProfile(profile)
        else:
            self.changeMenu("profileSelectMenu")

    def changeProfile(self):
        self.profile = "None"
        self.writeEditorFile("loadedProfile", self.profile)
        self.playerDataManager.profile = ""
        self.changeMenu("profileSelectMenu")

    def changeSavePath(self):
        self.writeEditorFile("savePath", "")
        self.profile = "None"
        self.writeEditorFile("loadedProfile", self.profile)
        self.changeMenu("setUpMenu")

    def getSavePath(self):
        try:
            self.path = self.readEditorFile("savePath")
            return self.path
        except:
            return None

    def copyItemPosition(self):
        self.itemPosition = self.currentMenu.copyPosition()

    def pasteItemPosition(self):
        if self.itemPosition == None:
            return None
        self.currentMenu.pastePosition(self.itemPosition)

    def checkSaveChange(self):
        if self.currentMenu.isAffectedBySaveChange and self.settingsDictionary["changeWarning"]["value"] == "True":
            if self.changeRaised:
                try:
                    self.errorRoot.state()
                    self.changeRaised = True
                except:
                    self.changeRaised = False
            if self.changeRaised:
                self.errorRoot.focus_force()
            else:
                newHash = self.hashSave()
                if self.oldHash != newHash and not (self.oldHash == 0 or self.oldHash == None):
                    self.raiseChange()
                self.updateHash()

    def raiseChange(self):
        self.changeRaised = True
        self.errorRoot = Tk()
        self.errorRoot.geometry("250x150")
        self.errorRoot.title("Vinny")
        self.errorRoot.iconbitmap("editor_data/images/vinny.ico")
        label = Label(self.errorRoot, text="The Lombardies have detected save change")
        label.place(x=7, y=20, width=236, height=19)
        reloadButton = Button(self.errorRoot, text="Reload", borderwidth=1, relief="solid", command=self.reloadSave)
        reloadButton.place(x=20, y=80, width=80, height=19)
        reloadButton = Button(self.errorRoot, text="Don't reload", borderwidth=1, relief="solid", command=self.lowerChange)
        reloadButton.place(x=140, y=80, width=80, height=19)

    def reloadSave(self):
        self.currentMenu.reload()
        self.lowerChange()

    def lowerChange(self):
        newHash = self.hashSave()
        self.changeRaised = False
        self.errorRoot.destroy()

    def readFile(self, fileName):
        file = open(f"{self.getPath()}/{fileName}", "r")
        data = file.read()
        file.close()
        return data

    def readEditorFile(self, fileName):
        file = open(f"editor_data/{fileName}.txt", "r")
        data = file.read()
        file.close()
        return data

    def writeFile(self, fileName, content):
        #'''
        file = open(f"{self.getPath()}/{fileName}", "r")
        contents = file.read()[3:]
        file.close()
        correct = True
        for i in range(len(content)):
            if content[i] != contents[i]:
                print("different at : " + str(i) + "\nWhere :     " + str(content[i-20:i+20]) + "\nShould be : " + str(contents[i-20:i+20]))
                correct = False
                break
        print("Correct Yippee!") if correct else None
        #'''
        #self.writeFileStealth(fileName, content)
        self.updateHash()

    def writeFileStealth(self, fileName, content):
        file = open(self.getPath() + "/" + fileName, "w")
        file.write("ï»¿" + content)
        file.close()

    def writeEditorFile(self, fileName, content):
        file = open(f"editor_data/{fileName}.txt", "w")
        file.write(content)
        file.close()
        
    def updateHash(self):
        self.oldHash = self.hashSave()
        print("Hash updated!")

    def hashSave(self):
        if len(self.path) > 0 and len(self.profile) > 0:
            files = ["items", "playerdata", "name_", "position_", "scene_", "slottedItems", "vehicleposition_", "vehiclerotation_"]
            hashTotal = ""
            for i in files:
                hashTotal += self.readFile(i)
            return hash(hashTotal)

    def assignSortingClass(self, sort):
        self.sort = sort

    def loadSettings(self):
        self.settingsDictionary = self.parseSettings(self.readEditorFile("settings"))

    def parseSettings(self, contents):
        settingsDictionary = {}
        contents = contents.split("\n")[:-1]
        for i in contents:
            i = i.split(":")
            item = {"name": i[0], "id" : i[1], "value" : i[2], "description" : i[3], "possibleValues" : []}
            for x in range(4, len(i)):
                item["possibleValues"].append(i[x])
            settingsDictionary.update({item["id"] : item})
        return settingsDictionary

    def getSettings(self):
        return self.settingsDictionary

    def loadMenuWithItem(self, menuKey, default, itemId):
        if itemId == None or default == None:
            return None
        self.loadSettings()
        self.loadTheme()
        self.currentMenu.deactivate()
        if not self.futureStack.isEmpty():
            self.futureStack.clear()
        self.historyStack.push(self.currentMenu)
        self.currentMenuKey = menuKey
        self.currentMenu = self.menus[menuKey]
        self.currentMenu.activate(self, self.theme, default = default, itemId = itemId)

    def loadTheme(self):
        try:
            file = open("editor_data/themes/theme.txt", "r")
            theme = file.read()
            file.close()
            
            file = open("editor_data/themes/" + theme + ".txt", "r")
            content = file.read()
            file.close()
            
            self.theme = {
                "name" : "",
                "bg" : "",
                "buttonBg" : "",
                "buttonTx" : "",
                "labelBg" : "",
                "labelTx" : "",
                "entryBg" : "",
                "entryTx" : "",
                "optionBoxBg" : "",
                "optionBoxTx" : "",
                "listBoxBg" : "",
                "listBoxTx" : "",
                "canvasBg" : "",
                "canvasTx" : "",
            }
            
            content = content.split("\n")
            keys = list(self.theme.keys())
            for i in range(len(content)):
                self.theme[keys[i]] = content[i]
        except:
            self.theme = {
                "name" : "default",
                "bg" : "SystemButtonFace",
                "buttonBg" : "#e0e0e0",
                "buttonTx" : "#000000",
                "labelBg" : "SystemButtonFace",
                "labelTx" : "#000000",
                "entryBg" : "#ffffff",
                "entryTx" : "#000000",
                "optionBoxBg" : "SystemButtonFace",
                "optionBoxTx" : "#000000",
                "listBoxBg" : "#ffffff",
                "listBoxTx" : "#000000",
                "canvasBg" : "#ffffff",
                "canvasTx" : "#000000",
            }
        self.changeBgColour(self.theme["bg"])

    def getPath(self):
        return f"{self.path}/{self.profile}"
            

