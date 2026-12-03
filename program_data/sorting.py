class Sort:
    sortByPosition = False
    key1 = None
    key2 = None
    ascending = True
    def sortListByKey(self, list1, key1, key2=None, ascending=True):
        if key2 != None:
            self.sortByPosition = True
            self.key1 = key1
            self.key2 = key2
        else:
            self.sortByPosition = False
            self.key1 = key1
        self.ascending = ascending

        return self.sort(list1.copy())
        

    def sort(self, list1):
        halfIndex = int(len(list1)/2)
        
        half1 = list1[:halfIndex]
        if len(half1) > 1:
            half1 = self.sort(list1[:halfIndex])
            
        half2 = list1[halfIndex:]
        if len(half2) > 1:
            half2 = self.sort(list1[halfIndex:])
        
        indexOfSorting1 = 0
        indexOfSorting2 = 0
        indexToSortTo = 0
        while indexOfSorting1 < len(half1) and indexOfSorting2 < len(half2):
            if self.comparator(half2[indexOfSorting2], half1[indexOfSorting1]):
                list1[indexToSortTo] = half1[indexOfSorting1]
                indexOfSorting1 += 1
            else:
                list1[indexToSortTo] = half2[indexOfSorting2]
                indexOfSorting2 += 1
            indexToSortTo += 1
        
        for x in range(indexOfSorting1, len(half1)):
            list1[indexToSortTo] = half1[x]
            indexToSortTo += 1
        for x in range(indexOfSorting2, len(half2)):
            list1[indexToSortTo] = half2[x]
            indexToSortTo += 1
        
        return list1

    def comparator(self, item1, item2):
        returnValue = False
        if self.sortByPosition:
            if float(item1[self.key1][self.key2]) > float(item2[self.key1][self.key2]):
                returnValue = True
        elif item1[self.key1] > item2[self.key1]:
            returnValue = True
        if self.ascending:
            return returnValue
        return not returnValue
