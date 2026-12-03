from sys import path
classPath = __file__.split(__file__.split("\\")[-1])[0]
path.append(classPath + "program_data")
path.append(classPath + "program_data/framework")

from SetUpMenu import setUpMenu
from ProfileSelectMenu import profileSelectMenu
from MainMenu import mainMenu
from ItemsFileMenu import itemsFileMenu
from PlayerDataFileMenu import playerDataFileMenu
from OtherFilesMenu import otherFilesMenu
from CheatMenu import cheatMenu
from MasterListMenu import masterListMenu
from ResetItemsMenu import resetItemsMenu
from ResetQuestsMenu import resetQuestsMenu
from StoryMenu import storyMenu
from LocationViewMenu import locationViewMenu
from ThemeMenu import themeMenu
from StealableVehicalMenu import stealableVehicalMenu
from SettingsMenu import settingsMenu
from SavedStolenItemsMenu import savedStolenItemsMenu
from PlayerVehicalsMenu import playerVehicalsMenu
from ThiefMain import main

main = main("Thief simulator save editor", "625x450")

main.addMenus([
    setUpMenu(),
    profileSelectMenu(),
    mainMenu(),
    itemsFileMenu(),
    playerDataFileMenu(),
    otherFilesMenu(),
    cheatMenu(),
    masterListMenu(),
    resetItemsMenu(),
    resetQuestsMenu(),
    storyMenu(),
    locationViewMenu(),
    themeMenu(),
    stealableVehicalMenu(),
    settingsMenu(),
    savedStolenItemsMenu(),
    playerVehicalsMenu()
])

main.assignMenuIcons(classPath + "program_data")

for i in main.menus.values():
    if "backButton" in i.icons:
        i.icons["backButton"].bindFunction(main.back)
        i.icons["forwardButton"].bindFunction(main.forward)
    if "mainMenuButton" in i.icons:
        i.icons["mainMenuButton"].bindFunction(lambda : main.changeMenu("mainMenu"))

main.activate("setUpMenu")
main.root.mainloop()
