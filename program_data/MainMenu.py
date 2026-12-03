from ThiefMenu import menu
from os import startfile
class mainMenu(menu):
    isAffectedBySaveChange = False

    def assignIconFunctions(self):
        self.icons["itemMenuButton"].bindFunction(lambda : self.main.changeMenu("itemsFileMenu"))
        self.icons["playerMenuButton"].bindFunction(lambda : self.main.changeMenu("playerDataFileMenu"))
        self.icons["otherMenuButton"].bindFunction(lambda : self.main.changeMenu("otherFilesMenu"))
        self.icons["cheatMenuButton"].bindFunction(lambda : self.main.changeMenu("cheatMenu"))
        self.icons["resetItemsMenuButton"].bindFunction(lambda : self.main.changeMenu("resetItemsMenu"))
        self.icons["resetQuestsMenuButton"].bindFunction(lambda : self.main.changeMenu("resetQuestsMenu"))
        self.icons["storyMenuButton"].bindFunction(lambda : self.main.changeMenu("storyMenu"))
        self.icons["carMenuButton"].bindFunction(lambda : self.main.changeMenu("stealableVehicalMenu"))
        self.icons["playerVehicalsMenuButton"].bindFunction(lambda : self.main.changeMenu("playerVehicalsMenu"))
        self.icons["masterListMenuButton"].bindFunction(lambda : self.main.changeMenu("masterListMenu"))
        self.icons["locationMenuButton"].bindFunction(lambda : self.main.changeMenu("locationViewMenu"))
        self.icons["savedStolenItemsMenuButton"].bindFunction(lambda : self.main.changeMenu("savedStolenItemsMenu"))
        self.icons["themeMenuButton"].bindFunction(lambda : self.main.changeMenu("themeMenu"))
        self.icons["settingsMenuButton"].bindFunction(lambda : self.main.changeMenu("settingsMenu"))
        self.icons["openLocationButton"].bindFunction(self.openSaveLocation)
        self.icons["pathChangeButton"].bindFunction(self.main.changeSavePath)
        self.icons["changeProfileButton"].bindFunction(self.main.changeProfile)

    def initialise(self, kwargs):
        nameData = self.main.readFile("name_")[4:-1]
        self.icons["profileLabel"].set(nameData)

    def openSaveLocation(self):
        startfile(self.path)
