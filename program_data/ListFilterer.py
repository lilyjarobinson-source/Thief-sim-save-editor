class listFilterer:
    def __init__(self):
        self.filters = {}

    def applyFilters(self, listToFilter):
        filtersKeys = list(self.filters.keys())
        filteredList = []
        for i in listToFilter:
            criteria = 0
            for x in filtersKeys:
                match self.filters[x][1]:
                    case "includes":
                        if self.filters[x][0] in i[x].lower():
                            criteria += 1
                    case "doesn't include":
                        if not self.filters[x][0] in i[x].lower():
                            criteria += 1
                    case "is":
                        if self.filters[x][0] == i[x].lower():
                            criteria += 1
                    case "isn't":
                        if not self.filters[x][0] == i[x].lower():
                            criteria += 1
                    case "starts with":
                        if i[x].lower().startswith(self.filters[x][0]):
                            criteria += 1
                    case "ends with":
                        if i[x].lower().endswith(self.filters[x][0]):
                            criteria += 1
                    case "is null":
                        if len(i[x]) == 0:
                            criteria += 1
                    case "is not null":
                        if len(i[x]) > 0:
                            criteria += 1
            if criteria == len(self.filters):
                filteredList.append(i)
        return filteredList

    def getFilters(self, filterTerm, filterContents, filterType):
        if filterContents == "" and not (filterType == "is null" or filterType == "is not null"):
            if filterTerm in list(self.filters.keys()):
                self.filters.pop(filterTerm)
        else:
            self.filters.update({filterTerm : [filterContents.lower(), filterType]})

    def getFilterDisplayList(self):
        filterDisplayList = []
        if len(self.filters) > 0:
            filtersKeys = list(self.filters.keys())
            for i in range(len(self.filters)):
                if self.filters[filtersKeys[i]][1] == "is null" or self.filters[filtersKeys[i]][1] == "is not null":
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1]
                else:
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1] + " " + self.filters[filtersKeys[i]][0]
                filterDisplayList.append(filterLabelContent)
            
        return filterDisplayList

    def resetFilters(self):
        self.filters = {}

    def removeFilter(self, filterToRemove):
        self.filters.pop(filterToRemove)
