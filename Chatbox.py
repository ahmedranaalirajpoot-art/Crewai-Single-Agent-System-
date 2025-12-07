from crewai import Agent,Task,Crew,LLM


llm = LLM(model = "groq/llama-3.1-8b-instant",api_key ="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")


story_agent = Agent(
    role = "storyteller",
    goal = "Tell a horror story about a road where no one returns if they walk alone",
    backstory = "An acclaimed horror story writer known for spine-chiling tales",
    llm = llm
    
)
#single task

story_task = Task(
    description = "create a 50 line horror story",
    expected_output = "a funny horror story talking about a cat",
    agent = story_agent 

)


crew = Crew(
    agents = [story_agent],
    tasks = [story_task],

)

result = crew.kickoff()
print(result)