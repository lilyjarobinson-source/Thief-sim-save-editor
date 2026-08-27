from ThiefMenu import menu
class settingsMenu(menu):
    def __init__(self):
        super().__init__()
        self.selectedItem = None
        self.settingsDictionary = {}
        self.isAffectedBySaveChange = False

    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))
        
        self.icons["saveButton"].bindFunction(self.saveSettings)
        self.icons["loadButton"].bindFunction(self.loadSettings)
        self.icons["settingsListBox"].bindFunctionToChange(self.selectSetting)
        
        self.icons["settingFieldDisplayOptionBox"].bindFunctionToKeypress(self.changeSetting)

        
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
        file = open("editor_data/settings.txt", "w")
        file.write(contents)
        file.close()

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

    def changeSetting(self):
        value = self.icons["settingFieldDisplayOptionBox"].get()
        if self.selectedItem != None:
            self.settingsDictionary[self.selectedItem]["value"] = value

    def displaySettings(self):
        self.icons["settingsListBox"].clear()
        for i in self.settingsDictionary.keys():
            self.icons["settingsListBox"].append(i)

    def selectSetting(self):
        itemName = self.icons["settingsListBox"].getValue()
        if itemName == None:
            self.selectedItem = None
            return None
        self.selectedItem = itemName
        item = self.settingsDictionary[itemName]
        self.icons["settingNameDisplayLabel"].set(itemName)
        self.icons["settingFieldDisplayOptionBox"].setOptions(self.root, self.theme, item["possibleValues"])
        self.icons["settingFieldDisplayOptionBox"].setSelectedOption(item["value"])
        self.icons["settingDescriptionDisplayLabel"].set(item["description"])
        
