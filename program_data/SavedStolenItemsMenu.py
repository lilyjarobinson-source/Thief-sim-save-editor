from ThiefMenu import menu
class savedStolenItemsMenu(menu):
    def __init__(self):
        super().__init__()
        self.preData = ""
        self.stolenItemsSaved = []
        self.savedItems = []
        self.defaultSavedItems = []
        self.itemId = None
        self.itemDefault = None
        self.itemAsSaved = None
        self.keyList = {"parentName", "stealableCarName", "isPicked", "durability", "storagedIn"}
        self.xyz = {"x", "y", "z"}
        self.keyListAsSaved = {"parentNameAsSaved", "stealableCarNameAsSaved", "isPickedAsSaved", "durabilityAsSaved", "storagedInAsSaved"}
        self.stolenItemsDictionary = {}
        self.displayStolenItemsDictionary = {}
        self.filters = {}

    def assignIconFunctions(self):
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFile)

        self.icons["itemList"].bindFunctionToChange(self.loadItem)

        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        
        self.icons["loadItemInOptionBox"].bindFunctionToChange(self.setMenuChoice)

        self.icons["loadItemInButton"].bindFunction(self.showItemIn)
        
        self.icons["removeFromListButton"].bindFunction(self.removeSingleItem)
        self.icons["removeAllFromListButton"].bindFunction(self.removeDisplayedItems)


    def initialise(self, kwargs):
        self.reload()
        if "itemId" in kwargs:
            if kwargs["itemId"] != "":
                self.loadItem(kwargs["itemId"])
    
    def loadStolenItemsSaved(self):
        self.stolenItemsSaved = self.main.playerDataManager.loadData("stolenItemsSaved")

    def loadItemsFile(self):
        self.savedItems = self.main.itemsDataManager.loadItems()

    def loadDefaultFile(self):
        self.defaultSavedItems = self.main.itemsDataManager.parseItems(self.main.readEditorFile("masterList"))

    def saveFile(self):
        self.saveItemsFile()
        self.saveStolenItemsSavedFile()

    def saveItemsFile(self):
        self.main.itemsDataManager.saveItems(self.savedItems, "items")
    
    def saveStolenItemsSavedFile(self):
        self.main.playerDataManager.saveData(self.stolenItemsSaved, "stolenItemsSaved")

    def reload(self):
        self.loadStolenItemsSaved()
        self.loadDefaultFile()
        self.loadItemsFile()
        self.findItemNames()
        self.getFilters()

    def findItemNames(self):
        self.stolenItemsDictionary = {}        
        for i in self.stolenItemsSaved:
            self.itemDefault = None
            self.itemAsSaved = None
            for x in self.defaultSavedItems:
                if x["id"] == i["id"]:
                    self.itemDefault = x
                    break
            for x in self.savedItems:
                if x["id"] == i["id"]:
                    self.itemAsSaved = x
                    break
            if self.itemAsSaved != None:
                self.stolenItemsDictionary.update({i["id"] : self.itemAsSaved})
            elif self.itemDefault != None:
                self.stolenItemsDictionary.update({i["id"] : self.itemDefault})
            else:
                self.stolenItemsDictionary.update({i["id"] : {"itemAssetName":"Unknown"}})
            

    def populateListBox(self):
        self.icons["itemList"].clear()
        for i in self.displayStolenItemsDictionary.values():
            self.icons["itemList"].append(i["itemAssetName"])
        self.icons["itemCountLabel"].set(len(self.displayStolenItemsDictionary))

    def loadItem(self, givenId=""):
        if givenId == "":
            item = self.icons["itemList"].getIndex()
            if len(item) == 0:
                return None
            self.itemId = list(self.displayStolenItemsDictionary.keys())[item[0]]
        else:
            self.itemId = givenId
        
        self.itemDefault = None
        self.itemAsSaved = None
        for i in self.defaultSavedItems:
            if i["id"] == self.itemId:
                self.itemDefault = i
                break
        for i in self.savedItems:
            if i["id"] == self.itemId:
                self.itemAsSaved = i
                break
        self.populateItemDetails()

    def populateItemDetails(self):
        self.icons["id"].set(self.itemId)
        if self.itemDefault != None:
            self.icons["itemAssetName"].set(self.itemDefault["itemAssetName"])
            for i in self.keyList:
                self.icons[i + "Default"].set(self.itemDefault[i])

            for i in self.itemDefault["position"].keys():
                self.icons["defaultPos" + i.upper()].set(self.itemDefault["position"][i])
                self.icons["defaultRot" + i.upper()].set(self.itemDefault["rotation"][i])
        else:
            if self.itemAsSaved != None:
                self.icons["itemAssetName"].set(self.itemAsSaved["itemAssetName"])
            else:
                self.icons["itemAssetName"].set("Item not in either list")
            for i in self.keyList:
                self.icons[i + "Default"].set("")

            for i in self.xyz:
                self.icons["defaultPos" + i.upper()].set("")
                self.icons["defaultRot" + i.upper()].set("")
            
        
        if self.itemAsSaved != None:
            for i in self.keyList:
                self.icons[i + "AsSaved"].set(self.itemAsSaved[i])

            for i in self.itemAsSaved["position"].keys():
                self.icons["asSavedPos" + i.upper()].set(self.itemAsSaved["position"][i])
                self.icons["asSavedRot" + i.upper()].set(self.itemAsSaved["rotation"][i])
        else:
            for i in self.keyList:
                self.icons[i + "AsSaved"].set("")

            for i in self.xyz:
                self.icons["asSavedPos" + i.upper()].set("")
                self.icons["asSavedRot" + i.upper()].set("")

    def getFilters(self):
        filterTerm = self.icons["filterOptionMenu"].get()
        filterContents = self.icons["filterEntryBox"].get().lower()
        filterType = self.icons["filterTypeOptionMenu"].get().lower()
        if filterContents == "" and not (filterType == "is null" or filterType == "is not null"):
            if filterTerm in list(self.filters.keys()):
                self.filters.pop(filterTerm)
        else:
            self.filters.update({filterTerm : [filterContents, filterType]})

        self.icons["filtersDisplayListbox"].clear()
        if len(self.filters) > 0:
            filtersKeys = list(self.filters.keys())
            for i in range(len(self.filters)):
                if filterType == "is null" or filterType == "is not null":
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1] + "\n"
                else:
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1] + " " + self.filters[filtersKeys[i]][0] + "\n"
                self.icons["filtersDisplayListbox"].append(filterLabelContent)
        self.applyFilters()

    def applyFilters(self):
        filtersKeys = list(self.filters.keys())
        self.displayStolenItemsDictionary = {}
        values = list(self.stolenItemsDictionary.values())
        keys = list(self.stolenItemsDictionary.keys())
        for y in range(len(self.stolenItemsDictionary)):
            i = values[y]
            criteria = 0
            for x in filtersKeys:
                if self.filters[x][1] == "includes":
                    if self.filters[x][0] in i[x].lower():
                        criteria += 1
                if self.filters[x][1] == "doesn't include":
                    if not self.filters[x][0] in i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "is":
                    if self.filters[x][0] == i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "isn't":
                    if not self.filters[x][0] == i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "starts with":
                    if i[x].lower().startswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "ends with":
                    if i[x].lower().endswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "is null":
                    if len(i[x]) == 0:
                        criteria += 1
                elif self.filters[x][1] == "is not null":
                    if len(i[x]) > 0:
                        criteria += 1
            if criteria == len(self.filters):
                self.displayStolenItemsDictionary.update({keys[y] : i})

        self.populateListBox()
        
    
    def resetFilters(self):
        self.icons["filtersDisplayListbox"].clear()

        self.filters = {}

        self.applyFilters()

    def removeFilter(self):
        filterIndex = self.icons["filtersDisplayListbox"].getIndex()
        if len(filterIndex) > 0:
            filterToRemove = self.icons["filtersDisplayListbox"].getItemFromIndex(filterIndex[0]).split(" ")[0]
            self.filters.pop(filterToRemove)
            self.icons["filtersDisplayListbox"].delete(filterIndex[0])
        self.applyFilters()

    def setMenuChoice(self):
        self.icons["listLabel"].raiseObj()
        match self.icons["loadItemInOptionBox"].get():
            case "Item list":
                self.icons["listLabel"].set("From items list")
            case "Master list":
                self.icons["listLabel"].set("From default list")
            case "Map":
                self.icons["listOptionBox"].raiseObj()

    def showItemIn(self):
        menuChoice = ""
        fromMasterList = False
        match self.icons["loadItemInOptionBox"].get():
            case "Item list":
                menuChoice = "itemsFileMenu"
            case "Master list":
                menuChoice = "masterListMenu"
            case "Map":
                menuChoice = "locationViewMenu"
                fromMasterList = self.icons["listOptionBox"].get() == "From master list"
        self.main.loadMenuWithItem(menuChoice, fromMasterList, self.itemId)

    def removeSingleItem(self):
        if self.itemId != None:
            self.removeItem(self.itemId)
            self.findItemNames()
            self.applyFilters()

    def removeItem(self, itemId):
        for i in self.stolenItemsSaved:
            if i["id"] == itemId:
                self.stolenItemsSaved.remove(i)
                break

    def removeDisplayedItems(self):
        for i in self.displayStolenItemsDictionary:
            self.removeItem(i)
        self.findItemNames()
        self.applyFilters()
        
        












