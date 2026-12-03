import sys
sys.path.append(__file__.split(__file__.split("\\")[-1])[0] + "framework")
from Menu import menu
hexDigits = "0123456789abcdef"

class menu(menu):
    def __init__(self):
        super().__init__()
        self.isAffectedBySaveChange = True
        self.relevantSettings = []
    
    def activate(self, main, theme, **kwargs):
        self.main = main
        self.root = main.root
        self.theme = theme
        for i in self.icons.values():
            i.activate(self.root, theme)
        self.assignIconFunctions()
        self.initialise(kwargs)

    def queryRelevantSettings(self):
        results = {}
        for i in self.relevantSettings:
            if i in self.main.settingsDictionary.keys():
                results.update({i : self.main.settingsDictionary[i]["value"]})
        return results
