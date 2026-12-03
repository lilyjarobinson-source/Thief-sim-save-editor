from ThiefMenu import menu
class settingsMenu(menu):
    def __init__(self):
        super().__init__()
        self.selectedItem = None
        self.settingsDictionary = {}
        self.isAffectedBySaveChange = False

    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        
        self.icons["saveButton"].bindFunction(self.saveSettings)
        self.icons["loadButton"].bindFunction(self.loadSettings)
        self.icons["settingsListBox"].bindFunctionToChange(self.selectSetting)
        
        self.icons["settingFieldDisplayOptionBox"].bindFunctionToChange(self.changeSetting)

        
    def initialise(self, kwargs):
        self.loadSettings()
        self.displaySettings()

    def saveSettings(self):
        contents = ""
        for i in self.settingsDictionary:
            contents += i
            contents += f":{self.settingsDictionary[i]['value']}:{self.settingsDictionary[i]['description']}"
            for x in self.settingsDictionary[i]["possibleValues"]:
                contents += f":{x}"
            contents += "\n"
        self.main.writeEditorFile("settings", contents)

    def loadSettings(self):
        self.settingsDictionary = self.main.parseSettings(self.main.readEditorFile("settings"))

    def changeSetting(self):
        value = self.icons["settingFieldDisplayOptionBox"].get()
        if self.selectedItem != None:
            self.settingsDictionary[self.selectedItem]["value"] = value

    def displaySettings(self):
        self.icons["settingsListBox"].clear()
        for i in self.settingsDictionary.values():
            self.icons["settingsListBox"].append(i["name"])

    def selectSetting(self):
        itemName = self.icons["settingsListBox"].getValue()
        if itemName == None:
            self.selectedItem = None
            return None
        self.selectedItem = self.getSettingsFromName(itemName)
        self.icons["settingNameDisplayLabel"].set(self.selectedItem["name"])
        self.icons["settingFieldDisplayOptionBox"].setOptions(self.root, self.theme, self.selectedItem["possibleValues"])
        self.icons["settingFieldDisplayOptionBox"].setSelectedOption(self.selectedItem["value"])
        self.icons["settingDescriptionDisplayLabel"].set(self.selectedItem["description"])

    def getSettingsFromName(self, name):
        for i in self.settingsDictionary.values():
            if i["name"] == name:
                return i
