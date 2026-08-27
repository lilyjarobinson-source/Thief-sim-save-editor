from ThiefMenu import menu
from os import startfile
class mainMenu(menu):
    isAffectedBySaveChange = False

    def assignIconFunctions(self):
        self.icons["itemMenuButton"].bindFunction(lambda : self.main.changeMenu(3))
        self.icons["playerMenuButton"].bindFunction(lambda : self.main.changeMenu(4))
        self.icons["otherMenuButton"].bindFunction(lambda : self.main.changeMenu(5))
        self.icons["cheatMenuButton"].bindFunction(lambda : self.main.changeMenu(6))
        self.icons["resetItemsMenuButton"].bindFunction(lambda : self.main.changeMenu(8))
        self.icons["resetQuestsMenuButton"].bindFunction(lambda : self.main.changeMenu(9))
        self.icons["storyMenuButton"].bindFunction(lambda : self.main.changeMenu(10))
        self.icons["carMenuButton"].bindFunction(lambda : self.main.changeMenu(13))
        self.icons["playerVehicalsMenuButton"].bindFunction(lambda : self.main.changeMenu(16))
        self.icons["masterListMenuButton"].bindFunction(lambda : self.main.changeMenu(7))
        self.icons["locationMenuButton"].bindFunction(lambda : self.main.changeMenu(11))
        self.icons["savedStolenItemsMenuButton"].bindFunction(lambda : self.main.changeMenu(15))
        self.icons["themeMenuButton"].bindFunction(lambda : self.main.changeMenu(12))
        self.icons["settingsMenuButton"].bindFunction(lambda : self.main.changeMenu(14))
        self.icons["openLocationButton"].bindFunction(self.openSaveLocation)
        self.icons["pathChangeButton"].bindFunction(self.main.changeSavePath)
        self.icons["changeProfileButton"].bindFunction(self.main.changeProfile)

    def initialise(self, kwargs):
        file = open(self.path + "/name_", "r")
        nameData = file.read()[4:-1]
        file.close()
        self.icons["profileLabel"].set(nameData)

    def openSaveLocation(self):
        startfile(self.path)
