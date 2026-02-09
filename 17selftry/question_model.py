class Question:
	def __init__(self,q_text,q_answer):
		self.text = q_text
		self.answer = q_answer

question1 = Question("text","answer")
print(question1.text)