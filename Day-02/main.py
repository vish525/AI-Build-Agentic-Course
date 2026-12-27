# Parent Class
class AIAssistant:

    def respond(self):
        print("I am a general AI Assistant")


# Child Class 1
class StudentAI(AIAssistant):

    def respond(self):
        print("I help students with their studies")


# Child Class 2
class TeacherAI(AIAssistant):

    def respond(self):
        print("I help teachers prepare lessons")


# Child Class 3
class CodingAI(AIAssistant):

    def respond(self):
        print("I help users write Python code")


# Create Objects
ai1 = StudentAI()
ai2 = TeacherAI()
ai3 = CodingAI()

# Call Same Method
ai1.respond()
ai2.respond()
ai3.respond()