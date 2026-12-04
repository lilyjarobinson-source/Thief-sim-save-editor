from ResetQuestsMenu import resetQuestsMenu
from ListFilterer import listFilterer
class storyMenu(resetQuestsMenu):
    def __init__(self):
        super().__init__()
        self.storyFilter = ""
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))

        self.icons["goToStoryButton"].bindFunction(self.goToStory)
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveStory)

        self.icons["storyOptionMenu"].bindFunctionToChange(self.getStoryFilter)
        
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToChange(self.getFilters)
        
    def initialise(self, kwargs):
        self.reload()

    def reload(self):
        self.loadFile()
        self.getStoryFilter()
        self.loadStoryQuestRelationFile()
        self.loadItemsAndQuests()
        self.loadDefaultFile()
    
    def loadFile(self):
        self.savedContracts = self.main.playerDataManager.loadData("savedContracts")
        self.savedStory = self.main.playerDataManager.loadData("savedStory")

        contents = self.main.readEditorFile("finished story")
        completedStory = contents.split("\n")
        self.completedStory = []
        for i in completedStory:
            item = {"id" : "", "isDone" : "", "dialogWasShown" : ""}
            i = i.split(":")
            item["id"] = i[0]
            item["isDone"] = i[1]
            item["dialogWasShown"] = i[2]
            self.completedStory.append(item)
        
    def getStoryFilter(self):
        storyType = self.icons["storyOptionMenu"].get()
        self.storyFilter = storyType.split(" ")[0]
        self.getFilters()

    def saveStoryQuestRelationFile(self):
        contents = ""
        for i in self.savedStory:
            contents += i["id"] + ":\n"
        file = open("editor_data/storyQuestRelationships.txt", "w")
        file.write(contents[:-1])
        file.close()

    def loadStoryQuestRelationFile(self):
        file = open("editor_data/storyQuestRelationships.txt", "r")
        contents = file.read()
        file.close()
        contents = contents.split("\n")
        self.storyQuestRelationships = {}
        for i in contents:
            item = i.split(":")
            if len(item[1]) > 0:
                self.storyQuestRelationships.update({item[0] : item[1]})

    def getFilters(self):
        filterTerm = self.icons["filterOptionMenu"].get()
        filterContents = self.icons["filterEntryBox"].get().lower()
        filterType = self.icons["filterTypeOptionMenu"].get().lower()
        self.listFilterer.getFilters(filterTerm, filterContents, filterType)
        if "id" in self.listFilterer.filters:
            self.listFilterer.filters.pop("id")
        filterDisplayList = self.listFilterer.getFilterDisplayList()
        if self.storyFilter != "All":
            self.listFilterer.getFilters("id", self.storyFilter, "starts with")
        
        self.icons["filtersDisplayListbox"].clear()
        for i in filterDisplayList:
            self.icons["filtersDisplayListbox"].append(i)

        self.applyFilters()

    def applyFilters(self):
        self.displaySavedStory = self.listFilterer.applyFilters(self.savedStory)

        self.icons["questList"].clear()
        for i in self.displaySavedStory:
            self.icons["questList"].append(i["id"])

        self.getOptionsForCompleteStoryFunctions()
            
        self.icons["storyCountLabel"].set(len(self.displaySavedStory))

    def getOptionsForCompleteStoryFunctions(self):
        storyGoToOptions = [""]
        self.storyGoToItems = []
        if self.storyFilter != "All":
            for i in self.savedStory:
                if i["id"].lower().startswith(self.storyFilter.lower()):
                    self.storyGoToItems.append(i)
                    storyGoToOptions.append(i["id"])
        self.icons["storyGoToOptionMenu"].setOptions(self.root, self.theme, storyGoToOptions)
                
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

    def goToStory(self):
        selectedItem = self.icons["storyGoToOptionMenu"].get()
        if selectedItem == "":
            return None
        resetStoryBoolean = False
        for i in range(len(self.savedStory)):
            if self.savedStory[i]["id"].lower().startswith(self.storyFilter.lower()):
                if resetStoryBoolean:
                    self.savedStory[i] = self.clearStoryItem(self.savedStory[i])
                else:
                    self.savedStory[i] = self.completeStoryItem(self.savedStory[i])
                    if self.savedStory[i]["id"] == selectedItem:
                        if self.savedStory[i]["id"] in self.storyQuestRelationships.keys():
                            for quest in self.quests:
                                if quest.Id == self.storyQuestRelationships[self.savedStory[i]["id"]]:
                                    self.resetQuestProgress(quest, False)
                                    break
                        resetStoryBoolean = True
        
    
    def completeStoryItem(self, item):
        for i in self.completedStory:
            if item["id"] == i["id"]:
                item["isDone"] = i["isDone"]
                item["dialogWasShown"] = i["dialogWasShown"]
                return item

    def clearStoryItem(self, item):
        item["isDone"] = "false"
        item["dialogWasShown"] = "false"
        if item["id"] in self.storyQuestRelationships.keys():
            for quest in self.quests:
                if quest.Id == self.storyQuestRelationships[item["id"]]:
                    self.resetQuestToUnknown(quest, False)
                    break
        return item

    def saveStory(self):
        self.saveQuests()
        self.main.playerDataManager.saveData(self.savedStory, "savedStory")
                
                
    
