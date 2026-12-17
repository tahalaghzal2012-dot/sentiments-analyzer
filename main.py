import json
import sys
import numpy as np

class FileHandler:

    def loader(self):

        try:

            with open("data/dataset.json", "r") as file:
                data = json.load(file)

            return data

        except FileNotFoundError:

            print("Data Not Found! Please Load The DataSets Then Retry Again!")
            sys.exit(1)

    def negation_loader(self):

        try:
        
            with open("data/negation.json", "r") as file:
                data = json.load(file)

            return data

        except FileNotFoundError:

            print("Data Not Found! Please Load The DataSets Then Retry Again!")
            sys.exit(1)

class prediction:

    def __init__(self, data, negation_data):

        self.data = data
        self.tokenized = []
        self.match = []
        self.score = np.array([])
        self.total = None
        self.negation_data = negation_data
        self.negation_word_list = []

    def sentcollenorm(self):

        uin = input("Insert The Sentence: ").strip().lower()
        uin = uin.split()

        for word in uin:
            self.tokenized.append(word)

        for word in self.tokenized:
            for matched_word, score in self.data.items():

                if word == matched_word:

                    self.match.append(word)
                    self.score = np.append(self.score, score)

        for word in self.negation_word_list:

            if word in self.negation_data:
            
                self.match.remove(word)
                np.delete(score)

                self.negation_word_list.append([word, score])         

        print(self.match)
        

        if not self.match:

            return "Sentence Not Recognized", 0

        else:

            temporary_score = ( np.sum(self.score) / (3 * self.score.size)) * 100
            
        self.total = temporary_score

        if 60 <= self.total <= 100:
            return "Very Positive", self.total
        
        elif 20 <= self.total <= 59:
            return "Positive", self.total
        
        elif -19 <= self.total <= 19:
            return "Neutral", self.total
        
        elif -59 <= self.total <= -20:
            return "Negative", self.total
        
        elif -60 <= self.total <= -100:
            return "Very Negative", self.total
        

Fh = FileHandler()
data = Fh.loader()
ng = Fh.negation_loader
pre = prediction(data, ng)

prediction, pourcentage = pre.sentcollenorm()
print(prediction)
print(f"Pourcentage: {pourcentage:.2F}")

        
        


                    
            
        

        

        
        
