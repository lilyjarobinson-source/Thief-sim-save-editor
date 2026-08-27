import sys
sys.path.append(__file__.split(__file__.split("\\")[-1])[0] + "framework")
from Menu import menu
hexDigits = "0123456789abcdef"

class menu(menu):
    def __init__(self):
        super().__init__()
        self.path = ""
        self.hashFunction = None
        self.sortFunction = None
        self.getSettingsFunction = None
        self.isAffectedBySaveChange = True
        self.relevantSettings = []
    
    def activate(self, main, theme, path, hashFunction, sortFunction, getSettingsFunction, **kwargs):
        self.main = main
        self.root = main.root
        self.theme = theme
        self.path = path
        self.hashFunction = hashFunction
        self.sortFunction = sortFunction
        self.getSettingsFunction = getSettingsFunction
        for i in self.icons.values():
            i.activate(self.root, theme)
        self.assignIconFunctions()
        self.initialise(kwargs)

    def queryRelevantSettings(self):
        settingsDictionary = self.getSettingsFunction()
        results = {}
        for i in self.relevantSettings:
            if i in settingsDictionary.keys():
                results.update({i : settingsDictionary[i]["value"]})
        return results
