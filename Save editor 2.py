import sys
classPath = __file__.split(__file__.split("\\")[-1])[0]
sys.path.append(classPath + "program_data")
sys.path.append(classPath + "program_data/framework")
from Menu import obj, button, label, entry, optionBox, listBox, canvas, image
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

setUpMenu = setUpMenu()
profileSelectMenu = profileSelectMenu()
mainMenu = mainMenu()
itemsFileMenu = itemsFileMenu()
playerDataFileMenu = playerDataFileMenu()
otherFilesMenu = otherFilesMenu()
cheatMenu = cheatMenu()
masterListMenu = masterListMenu()
resetItemsMenu = resetItemsMenu()
resetQuestsMenu = resetQuestsMenu()
storyMenu = storyMenu()
locationViewMenu = locationViewMenu()
themeMenu = themeMenu()
stealableVehicalMenu = stealableVehicalMenu()
settingsMenu = settingsMenu()
savedStolenItemsMenu = savedStolenItemsMenu()
playerVehicalsMenu = playerVehicalsMenu()

main = main("Thief simulator save editor", "625x450")

main.assignMenus([setUpMenu, profileSelectMenu, mainMenu, itemsFileMenu, playerDataFileMenu, otherFilesMenu, cheatMenu, masterListMenu, resetItemsMenu, resetQuestsMenu, storyMenu, locationViewMenu, themeMenu, stealableVehicalMenu, settingsMenu, savedStolenItemsMenu, playerVehicalsMenu])
main.assignIconFileLocation(classPath + "program_data")
main.activate()
#main.changeMenu(3)
#main.root.destroy()
main.root.mainloop()
