from ResetQuestsMenu import resetQuestsMenu
class storyMenu(resetQuestsMenu):
    def __init__(self):
        super().__init__()
        self.filters = {}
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

        file = open("editor_data/finished story.txt", "r")
        contents = file.read()
        file.close()
        savedStory = contents.split("\n")
        self.completedStory = []
        for i in savedStory:
            item = {"id" : "", "isDone" : "", "dialogWasShown" : ""}
            i = i.split(":")
            item["id"] = i[0]
            item["isDone"] = i[1]
            item["dialogWasShown"] = i[2]
            self.completedStory.append(item)
        
    def getStoryFilter(self):
        storyType = self.icons["storyOptionMenu"].get()
        self.storyFilter = storyType.split(" ")[0]
        self.applyFilters()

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

        self.getStoryFilter()

    def applyFilters(self):
        filtersKeys = list(self.filters.keys())
        self.displaySavedStory = []
        for i in self.savedStory:
            if self.storyFilter != "All":
                if not i["id"].lower().startswith(self.storyFilter.lower()):
                    continue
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
                self.displaySavedStory.append(i)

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

        self.filters = {}

        self.applyFilters()

    def removeFilter(self):
        filterIndex = self.icons["filtersDisplayListbox"].getIndex()
        if len(filterIndex) > 0:
            filterToRemove = self.icons["filtersDisplayListbox"].getItemFromIndex(filterIndex[0]).split(" ")[0]
            self.filters.pop(filterToRemove)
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
                
                
    
