from ThiefMenu import menu

class resetItemsMenu(menu):
    def __init__(self):
        super().__init__()
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.displayItems = []
        self.savedItems = []
        self.itemId = ""
        self.filters = {}
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))

        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFile)
        
        self.icons["itemList"].bindFunctionToChange(self.loadItem)
        
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToChange(self.getFilters)

        self.icons["resetItemButton"].bindFunction(self.resetItem)
        self.icons["resetAllButton"].bindFunction(self.resetDisplayedItems)
        
        
    def initialise(self, kwargs):
        self.loadDefaultFile()
        self.reload()
        self.getFilters()
    
    def reload(self):
        self.savedItems = self.main.itemsDataManager.loadItems()
        self.getFilters()

    def saveFile(self):
        self.main.itemsDataManager.saveItems(self.savedItems)

    def loadDefaultFile(self):
        self.defaultSavedItems = self.main.itemsDataManager.parseItems(self.main.readEditorFile("masterList"))

    def loadItem(self):
        self.itemIndex = self.icons["itemList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            return None
        self.itemIndex = self.itemIndex[0]
        item = self.displayItems[self.itemIndex]
        self.itemId = item["id"]
        self.icons["itemAssetNameDisplayLabel"].set(item["itemAssetName"])
        self.icons["idDisplayLabel"].set(item["id"])
        self.icons["position xDisplayLabel"].set(item["position"]["x"])
        self.icons["position yDisplayLabel"].set(item["position"]["y"])
        self.icons["position zDisplayLabel"].set(item["position"]["z"])
        self.icons["rotation xDisplayLabel"].set(item["rotation"]["x"])
        self.icons["rotation yDisplayLabel"].set(item["rotation"]["y"])
        self.icons["rotation zDisplayLabel"].set(item["rotation"]["z"])
        self.icons["parentNameDisplayLabel"].set(item["parentName"])
        self.icons["stealableCarNameDisplayLabel"].set(item["stealableCarName"])
        self.icons["isPickedDisplayLabel"].set(item["isPicked"])
        self.icons["durabilityDisplayLabel"].set(item["durability"])
        self.icons["storagedInDisplayLabel"].set(item["storagedIn"])

    def resetItem(self):
        if self.itemId != "":
            self.resetItemById(self.itemId)
        self.loadItem("")
        self.applyFilters()

    def resetDisplayedItems(self):
        for i in self.displayItems:
            self.resetItemById(i["id"])
        self.loadItem("")
        self.applyFilters()

    def resetItemById(self, itemId):
        for x in range(len(self.savedItems)):
            if itemId == self.savedItems[x]["id"]:
                self.savedItems.pop(x)
                break
        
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
        else:
            self.resetFilters()

        self.applyFilters()

    def applyFilters(self):
        filtersKeys = list(self.filters.keys())
        self.displayItems = []
        for i in self.savedItems:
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
                self.displayItems.append(i)

        self.icons["itemList"].clear()
        for i in range(len(self.displayItems)):
            self.icons["itemList"].insert(i, self.displayItems[i]["itemAssetName"])

        self.icons["itemCountLabel"].set(len(self.displayItems))
                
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








        
