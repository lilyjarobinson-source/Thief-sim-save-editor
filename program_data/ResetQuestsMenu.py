from ThiefMenu import menu

class quest:
    def __init__(self, Id, isKnown, isDone, wasSeen, associatedItems = []):
        self.Id = Id
        self.isKnown = isKnown
        self.isDone = isDone
        self.wasSeen = wasSeen
        self.name = ""
        self.associatedItems = associatedItems
        self.filterData = {"id" : Id, "isKnown" : isKnown, "isDone" : isDone, "wasSeen" : wasSeen}

    def setName(self, name):
        self.name = name

    def toSaveFormat(self):
        items = ""
        for i in self.associatedItems:
            items += i + ";"
        return self.Id + ":" + items[:-1]


class resetQuestsMenu(menu):
    def __init__(self):
        super().__init__()
        self.quests = []
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.displayItems = []
        self.savedItems = []
        self.itemId = ""
        self.filters = {}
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
        self.loadItemsAndQuests()
        self.applyFilters()
        self.loadDefaultFile()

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
        self.displayQuests = []
        for i in self.quests:
            criteria = 0
            for x in filtersKeys:
                if self.filters[x][1] == "includes":
                    if self.filters[x][0] in i.filterData[x].lower():
                        criteria += 1
                if self.filters[x][1] == "doesn't include":
                    if not self.filters[x][0] in i.filterData[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "is":
                    if self.filters[x][0] == i.filterData[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "isn't":
                    if not self.filters[x][0] == i.filterData[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "starts with":
                    if i.filterData[x].lower().startswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "ends with":
                    if i.filterData[x].lower().endswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "is null":
                    if len(i.filterData[x]) == 0:
                        criteria += 1
                elif self.filters[x][1] == "is not null":
                    if len(i.filterData[x]) > 0:
                        criteria += 1
            if criteria == len(self.filters):
                self.displayQuests.append(i)

        self.icons["questList"].clear()
        for i in self.displayQuests:
            self.icons["questList"].append(i.Id)

        self.icons["questCountLabel"].set(len(self.displayQuests))
                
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

    def initialiseQuests(self):
        file = open("default saves/playerdata full story", "r")
        contents = file.read()
        file.close()

        contents = contents.split("savedHouseHints")[1].split("savedStealableCar")[0]

        contents = contents.split("}")
        contents.pop(-1)
        
        self.hints = []
        for i in contents:
            Id = i.split('"id"')[1].split(",")[0][2:-1]
            isKnown = i.split("isKnown")[1].split(",")[0][2:]
            isDone = i.split("isDone")[1].split(",")[0][2:]
            wasSeen = i.split("wasSeen")[1].split(",")[0][2:]
            self.hints.append(quest(Id, isKnown, isDone, wasSeen))

    def createQuestData(self):

        contents = self.main.playerDataManager.loadData("savedHouseHints")
        
        hints = []
        for i in contents:            
            hints.append(quest(i["id"], i["isKnown"], i["isDone"], i["wasSeen"]))

        file = open("editor_data/quests.txt", "r")
        contents = file.read()
        file.close()
        self.quests = []
        
        contents = contents.split("\n")
        for i in contents:
            i = i.split(":")
            items = i[1].split(";")
            self.quests.append(quest(i[0], False, False, False, items))

        for i in self.quests:
            for x in hints:
                if i.Id == x.Id:
                    i.isKnown = x.isKnown
                    i.isDone = x.isDone
                    i.wasSeen = x.wasSeen
                    break
        
        
        
    def loadQuests(self):
        self.createQuestData()
        '''
        try:
            file = open("editor_data/" + self.path + " quests.txt", "r")
            contents = file.read()
            file.close()
            self.quests = []
            
            contents = contents.split("\n")
            for i in contents:
                i = i.split(":")
                items = i[4].split(";")
                self.quests.append(quest(i[0], i[1], i[2], i[3], items))
        except:
            self.createQuestData()
        #'''

    def saveQuests(self):
        savedHouseHints = self.main.playerDataManager.loadData("savedHouseHints")
        for i in self.quests:
            for x in range(len(savedHouseHints)):
                if i.Id == savedHouseHints[x]["id"]:
                    savedHouseHints[x]["isKnown"] = i.isKnown
                    savedHouseHints[x]["isDone"] = i.isDone
                    savedHouseHints[x]["wasSeen"] = i.wasSeen

        self.main.playerDataManager.saveData(savedHouseHints, "savedHouseHints")

    def loadquest(self):
        self.itemIndex = self.icons["questList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            if self.loadedQuest != None:
                return None
        self.itemIndex = self.itemIndex[0]
        self.loadedQuest = self.displayQuests[self.itemIndex]
        self.icons["IdLabel"].set(self.loadedQuest.Id)
        self.icons["IsKnownDisplayLabel"].set(self.loadedQuest.isKnown)
        self.icons["IsDoneDisplayLabel"].set(self.loadedQuest.isDone)
        self.icons["WasSeenDisplayLabel"].set(self.loadedQuest.wasSeen)
        
        self.icons["associatedItemsListBox"].clear()
        for i in self.loadedQuest.associatedItems:
            self.icons["associatedItemsListBox"].append(i)
        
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
        self.createQuestData()
        if self.loadedQuest != None:
            self.loadquest("")

    def saveItemsAndQuests(self):
        self.saveItemsFile()
        self.saveQuests()

    def resetAllQuestProgress(self):
        for i in self.displayQuests:
            self.resetQuestProgress(i, False)
        self.loadquest("")

    def forgetAllQuests(self):
        for i in self.displayQuests:
            self.resetQuestToUnknown(i, False)
        self.loadquest("")







        
