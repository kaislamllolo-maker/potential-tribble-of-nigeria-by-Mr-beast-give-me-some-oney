class flashcard:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning
    def __str__ (self):
        return self.word+'('+self.meaning+')'
flash = []
print("WSELFZOMYTR TO flASH CARD APPLICTINON")
while(True):
    word = input('enter the name you want to add to flahcard:')
    meaning = input("enter the meaning of the world")
    flash.append(flashcard(word, meaning))
    option = int(input("enter 0,if you want to adddddddddddddddddddddddddd another flashcard otherwise enter 1 : "))
    if(option):
        break
print("\nYour flashcard")
for i in flash:
    print(">",i)