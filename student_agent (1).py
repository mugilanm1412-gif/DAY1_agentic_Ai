#Artificial Intelligence (AI) is a branch of computer science that enables machines to think, learn, and perform tasks that normally require human intelligence.
#An AI agent is an autonomous entity that perceives its environment, makes decisions, and takes actions to achieve specific goals.
#A chatbot primarily conducts rule- or pattern-based text conversations, whereas an AI agent can plan, use external tools, and execute multi-step tasks independently.
#Autonomous decision-making is the ability of a system to evaluate information and choose a course of action on its own without requiring human intervention.


def student_agent(question):
    question = question.lower()

    # Existing capabilities
    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # New Capability 1: Course Recommendations
    elif "course" in question or "courses" in question:
        return """Recommended courses:
1. Python Programming
2. Data Structures and Algorithms
3. Machine Learning
4. Web Development
5. SQL and Database Management"""

    # New Capability 2: Interview Preparation
    elif "interview" in question:
        return """Interview Preparation:
1. Tell me about yourself.
2. What is Python?
3. Explain OOPS concepts.
4. What is SQL?
5. What is the difference between list and tuple in Python?
Practice technical and HR questions regularly."""

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")
print("Type 'exit' to stop the assistant.")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)

#Reflect on Agent Behaviour:

#No. The current program cannot independently plan multiple actions. It only checks keywords in the user's question and returns predefined responses using if-elif-else statements.
#No. The current program does not connect to external tools or APIs. It provides answers using predefined information stored in the Python code.
#No. The program does not have memory. Each question is processed independently, and previous conversations are not stored.
#Adding memory, task planning, API integration, course recommendations, study timetables, and decision-making can make the AI Student Assistant more autonomous.

"""
Feature 1: Course Recommendations
Added a feature to suggest useful courses such as Python, SQL, Web Development, and Machine Learning based on student interests.

Feature 2: Interview Preparation
Added a feature to provide common interview questions and help students prepare for job interviews.
"""


"""
1. Answer: B – Work toward a goal by observing, deciding and acting.

2. Answer: A – Tool.

3. Answer: B – Retain relevant previous information.

4. Answer: C – Python.

5. Answer: A – It can plan and take actions using tools."""




#Short Explanation of AI Agent:
"""The AI Student Assistant is developed using Python programming. 
It takes questions from the user as input and checks for specific keywords. 
Based on the keywords, it provides suitable answers. It can give college timing, assignment details, 
exam tips, and placement guidance. I also added course recommendations and interview preparation features. 
The program uses if-elif-else conditions to select responses. It continues running until the user types exit."""

#1.Understanding how to use Python conditions and add new features to the program was the most challenging part.
#2.I would add a study timetable feature to help students plan their studies and prepare for exams.
#3.An AI agent can help students manage their studies, track deadlines, and prepare for exams automatically.