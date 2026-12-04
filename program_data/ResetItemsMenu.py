from ThiefMenu import menu
from ListFilterer import listFilterer

class resetItemsMenu(menu):
    def __init__(self):
        super().__init__()
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.displayItems = []
        self.savedItems = []
        self.itemId = ""
        self.listFilterer = listFilterer()
    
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
        self.listFilterer.getFilters(filterTerm, filterContents, filterType)
        filterDisplayList = self.listFilterer.getFilterDisplayList()
        self.icons["filtersDisplayListbox"].clear()
        for i in filterDisplayList:
            self.icons["filtersDisplayListbox"].append(i)
        self.applyFilters()

    def applyFilters(self):
        self.displayItems = self.listFilterer.applyFilters(self.savedItems)
        self.icons["itemList"].clear()
        for i in range(len(self.displayItems)):
            self.icons["itemList"].insert(i, self.displayItems[i]["itemAssetName"])
        self.icons["itemCountLabel"].set(len(self.displayItems))
                
    def resetFilters(self):
        self.icons["filtersDisplayListbox"].clear()
        self.listFilterer.resetFilters()
        self.applyFilters()

    def removeFilter(self):
        filterIndex = self.icons["filtersDisplayListbox"].getIndex()
        if len(filterIndex) > 0:
            filterToRemove = self.icons["filtersDisplayListbox"].getItemAtIndex(filterIndex[0]).split(" ")[0]
            self.listFilterer.removeFilter(filterToRemove)
            self.icons["filtersDisplayListbox"].delete(filterIndex[0])
        self.applyFilters()








        
