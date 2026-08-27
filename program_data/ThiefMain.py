import sys
classPath = __file__.split(__file__.split("\\")[-2])[0]
sys.path.append(classPath + "program_data/framework")
from Main import main
from sorting import Sort
from time import time

class main(main):
    itemPosition = None
    profile = ""
    oldHash = 0
    changeRaised = False
    sortClass = Sort()
    settingsDictionary = {}
    path = ""

    def __init__(self, title, geometry):
        super().__init__(title, geometry)

    def initialise(self):
        super().initialise()
        #self.root.iconbitmap(classPath + "/editor_data/images/icon32.ico")
        self.root.bind('<FocusIn>', lambda event: self.checkSaveChange())
        self.root.resizable(False, False)

    def activate(self):
        self.initialise()
        self.loadSettings()
        self.loadTheme()
        self.currentMenu = self.menus[self.currentMenuIndex]
        self.currentMenu.activate(self, self.theme, self.path + "/" + self.profile, self.updateHash, self.sortClass.sortListByKey, self.getSettings)


    def reloadMenu(self):
        self.loadSettings()
        self.loadTheme()
        self.currentMenu.deactivate()
        self.currentMenu.activate(self, self.theme, self.path + "/" + self.profile, self.updateHash, self.sortClass.sortListByKey, self.getSettings)

    def changeMenu(self, targetIndex):
        self.loadSettings()
        self.loadTheme()
        self.menus[self.currentMenuIndex].deactivate()
        self.currentMenuIndex = targetIndex
        self.currentMenu = self.menus[targetIndex]
        self.currentMenu.activate(self, self.theme, self.path + "/" + self.profile, self.updateHash, self.sortClass.sortListByKey, self.getSettings)

    def loadProfile(self, profile):
        self.profile = profile
        try:
            file = open(self.path + "/" + self.profile + "/name_", "r")
            nameData = file.read()
            file.close()
        except:
            self.changeProfile()
            return None
        file = open("editor_data/loadedProfile.txt", "w")
        file.write(profile)
        file.close()
        self.changeMenu(2)
        

    def checkForProfile(self):
        try:
            file = open("editor_data/loadedProfile.txt", "r")
            profile = file.read()
            file.close()
        except:
            file = open("editor_data/loadedProfile.txt", "w")
            file.write("None")
            profile = "None"
            file.close()
        if profile != "None":
            self.loadProfile(profile)
        else:
            self.changeMenu(1)

    def changeProfile(self):
        file = open("editor_data/loadedProfile.txt", "w")
        file.write("None")
        file.close()
        self.profile = ""
        self.changeMenu(1)

    def changeSavePath(self):
        file = open("editor_data/savePath.txt", "w")
        file.write("")
        file.close()
        self.path = ""
        file = open("editor_data/loadedProfile.txt", "w")
        file.write("None")
        file.close()
        self.profile = ""
        self.changeMenu(0)

    def getSavePath(self):
        try:
            file = open("editor_data/savePath.txt", "r")
            self.path = file.read()
            file.close()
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
        if self.currentMenu.isAffectedBySaveChange:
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
                self.oldHash = newHash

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
        
    def updateHash(self):
        self.oldHash = self.hashSave()

    def hashSave(self):
        if len(self.path) > 0 and len(self.profile) > 0:
            files = ["items", "playerdata", "name_", "position_", "scene_", "slottedItems", "vehicleposition_", "vehiclerotation_"]
            hashTotal = ""
            for i in files:
                file = open(self.path + "\\" + self.profile + "\\" + i, "r")
                contents = file.read()
                file.close()

                hashTotal += contents
            return hash(hashTotal)

    def assignSortingClass(self, sort):
        self.sort = sort

    def loadSettings(self):
        self.settingsDictionary = {}
        file = open("editor_data/settings.txt", "r")
        contents = file.read()
        file.close()

        contents = contents.split("\n")[:-1]
        for i in contents:
            i = i.split(":")
            item = {"value" : i[1], "description" : i[2], "possibleValues" : []}
            for x in range(3, len(i)):
                item["possibleValues"].append(i[x])
            self.settingsDictionary.update({i[0] : item})

    def getSettings(self):
        return self.settingsDictionary

    def loadMenuWithItem(self, menuIndex, inbound, default, itemId):
        if itemId == None or default == None:
            return None
        self.loadSettings()
        self.loadTheme()
        self.menus[self.currentMenuIndex].deactivate()
        previousIndex = self.currentMenuIndex
        self.currentMenuIndex = menuIndex
        self.currentMenu = self.menus[menuIndex]
        self.currentMenu.activate(self, self.theme, self.path + "/" + self.profile, self.updateHash, self.sortClass.sortListByKey, self.getSettings, inbound = inbound, default = default, itemId = itemId, previousIndex = previousIndex)
        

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
            

