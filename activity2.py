class flashcard:
	def __init__(self, word, meaning):
		self.word = word
		self.meaning = meaning
	def __str__(self):
		return self.word+' ( '+self.meaning+' )'

flash = []
print("welcome to flashcard application")
while(True):
	word = input("enter the word : ")
	meaning = input("enter the meaning: : ")
	flash.append(flashcard(word, meaning))
	option = int(input("enter 0 to continue:"))
	if(option):
		break

print("Your flashcards")
for i in flash:
	print(">", i)