from ThiefMenu import menu
from ListFilterer import listFilterer

class resetQuestsMenu(menu):
    def __init__(self):
        super().__init__()
        self.quests = []
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.displayItems = []
        self.savedItems = []
        self.itemId = ""
        self.listFilterer = listFilterer()
        self.loadedQuest = None
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        #self.icons["previousMenuButton"].bindFunction(lambda : self.main.loadMenuWithItem(masterListMenu.returnPreviousIndex(), False, True, masterListMenu.returnSelectedItemId()))
        
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFile)
        
        self.icons["questList"].bindFunctionToChange(self.loadquest)
        
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToChange(self.getFilters)

        self.icons["resetToUnknownButton"].bindFunction(self.resetQuestToUnknown)
        self.icons["resetProgressButton"].bindFunction(self.resetQuestProgress)
        self.icons["clearButtonButton"].bindFunction(self.completeQuest)
        
        self.icons["resetAllToUnknownButton"].bindFunction(self.forgetAllQuests)
        self.icons["resetAllProgressButton"].bindFunction(self.resetAllQuestProgress)
        

    def initialise(self, kwargs):
        self.reload()
        self.applyFilters()

    def reload(self):
        self.loadItemsAndQuests()
        self.loadDefaultFile()

    def loadItemsFile(self):
        self.savedItems = self.main.itemsDataManager.loadItems()

    def saveFile(self):
        self.saveItemsFile()
        self.saveQuests()
            
    def saveItemsFile(self):
        for i in self.displayItems:
            for x in range(len(self.savedItems)):
                if i["id"] == self.savedItems[x]["id"]:
                    self.savedItems[x] = i
                    break
        self.main.itemsDataManager.saveItems(self.savedItems)

    def loadDefaultFile(self):
        file = open("editor_data/masterList.txt", "r")
        contents = file.read()
        file.close()
        self.defaultSavedItems = self.main.itemsDataManager.parseItems(self.main.readEditorFile("masterList"))

    def loadItem(self):
        self.itemIndex = self.icons["itemList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            return None
        self.itemIndex = self.itemIndex[0]
        item = self.displayItems[self.itemIndex]
        self.itemId = item["itemAssetName"]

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
        self.displayQuests = self.listFilterer.applyFilters(self.quests)

        self.icons["questList"].clear()
        for i in self.displayQuests:
            self.icons["questList"].append(i["id"])

        self.icons["questCountLabel"].set(len(self.displayQuests))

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
        
    def loadQuests(self):
        contents = self.main.playerDataManager.loadData("savedHouseHints")
        
        hints = []
        for i in contents:
            i.update({"associatedItems" : []})
            hints.append(i)

        contents = self.main.readEditorFile("quests")
        self.quests = []
        
        contents = contents.split("\n")
        for i in contents:
            i = i.split(":")
            items = i[1].split(";")
            self.quests.append([i[0], items])

        for i in self.quests:
            for x in hints:
                if i[0] == x["id"]:
                    x["associatedItems"] = i[1]
                    break
        self.quests = hints

    def saveQuests(self):
        savedHouseHints = self.main.playerDataManager.loadData("savedHouseHints")
        for i in self.quests:
            for x in range(len(savedHouseHints)):
                if i["id"] == savedHouseHints[x]["id"]:
                    savedHouseHints[x]["isKnown"] = i["isKnown"]
                    savedHouseHints[x]["isDone"] = i["isDone"]
                    savedHouseHints[x]["wasSeen"] = i["wasSeen"]

        self.main.playerDataManager.saveData(savedHouseHints, "savedHouseHints")

    def loadquest(self):
        self.itemIndex = self.icons["questList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            if self.loadedQuest != None:
                return None
        self.itemIndex = self.itemIndex[0]
        self.loadedQuest = self.displayQuests[self.itemIndex]
        self.icons["IdLabel"].set(self.loadedQuest["id"])
        self.icons["IsKnownDisplayLabel"].set(self.loadedQuest["isKnown"])
        self.icons["IsDoneDisplayLabel"].set(self.loadedQuest["isDone"])
        self.icons["WasSeenDisplayLabel"].set(self.loadedQuest["wasSeen"])
        
        self.icons["associatedItemsListBox"].clear()
        for i in self.loadedQuest["associatedItems"]:
            self.icons["associatedItemsListBox"].append(self.getItemNameById(i))
        
    def resetQuestToUnknown(self, quest = True, reload = True):
        if quest == True:
            quest = self.loadedQuest
        if quest != None:
            quest.isKnown = "false"
            quest.isDone = "false"
            quest.wasSeen = "false"

            for i in quest.associatedItems:
                self.resetQuestItem(i)

            if reload:
                self.loadquest()
        
    def resetQuestProgress(self, quest=True, reload=True):
        if quest == True:
            quest = self.loadedQuest
        if quest != None:
            quest.isDone = "false"

            for i in quest.associatedItems:
                self.resetQuestItem(i)
            
            if reload:
                self.loadquest()

    def resetQuestItem(self, Id):
        itemIndexInSavedItems = -1
        itemIndexInDefaultItems = -1
        
        for i in range(len(self.savedItems)):
            if self.savedItems[i]["id"] == Id:
                itemIndexInSavedItems = i
                break
        
        for i in range(len(self.defaultSavedItems)):
            if self.defaultSavedItems[i]["id"] == Id:
                itemIndexInDefaultItems = i
                break

        if itemIndexInSavedItems == -1:
            return None
        if itemIndexInDefaultItems == -1:
            return None
        
        keysList = list(self.savedItems[itemIndexInSavedItems].keys())
        for i in keysList:
            self.savedItems[itemIndexInSavedItems][i] = self.defaultSavedItems[itemIndexInDefaultItems][i]

    def completeQuestItem(self, Id):
        itemIndexInSavedItems = -1
        for i in range(len(self.savedItems)):
            if self.savedItems[i]["id"] == Id:
                itemIndexInSavedItems = i
                break

        if itemIndexInSavedItems == -1:
            return None
        
        self.savedItems[itemIndexInSavedItems]["storagedin"] = "inventory"

    def completeQuest(self):
        if self.loadedQuest != None:
            self.loadedQuest.isKnown = "true"
            self.loadedQuest.isDone = "true"
            self.loadedQuest.wasSeen = "true"


            for i in self.loadedQuest.associatedItems:
                self.completeQuestItem(i)
        self.loadquest()

    def loadItemsAndQuests(self):
        self.loadItemsFile()
        self.loadQuests()
        if self.loadedQuest != None:
            self.loadquest()

    def saveItemsAndQuests(self):
        self.saveItemsFile()
        self.saveQuests()

    def resetAllQuestProgress(self):
        for i in self.displayQuests:
            self.resetQuestProgress(i, False)
        self.loadquest()

    def forgetAllQuests(self):
        for i in self.displayQuests:
            self.resetQuestToUnknown(i, False)
        self.loadquest()

    def getItemNameById(self, itemId):
        for i in self.defaultSavedItems:
            if i["id"] == itemId:
                return i["itemAssetName"]
        return "Unknown"







        
