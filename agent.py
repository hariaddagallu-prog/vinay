import os
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory
import requests

# Set your OpenAI API key
os.environ["OPENAI_API_KEY"] = "your-openai-api-key-here"

# Define a tool for getting weather information (example integration)
def get_weather(city):
    api_key = "your-weather-api-key-here"  # e.g., from OpenWeatherMap
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        return f"Temperature: {temp}°C, Weather: {description}"
    else:
        return "Unable to fetch weather data."

weather_tool = Tool(
    name="Weather",
    func=get_weather,
    description="Get current weather information for a city."
)

# Define a tool for farming advice (simple knowledge base)
def farming_advice(query):
    # Simple responses based on keywords
    if "crop" in query.lower():
        return "For natural farming, consider crop rotation to maintain soil health. Popular crops include tomatoes, lettuce, and beans."
    elif "pest" in query.lower():
        return "Use natural pest control like neem oil or introduce beneficial insects."
    elif "soil" in query.lower():
        return "Test soil pH and use organic compost to improve fertility."
    else:
        return "I'm here to help with natural farming advice. Ask about crops, pests, soil, or weather."

advice_tool = Tool(
    name="FarmingAdvice",
    func=farming_advice,
    description="Get advice on natural farming practices."
)

# Initialize the LLM
llm = ChatOpenAI(temperature=0.7)

# Memory for conversation
memory = ConversationBufferMemory(memory_key="chat_history")

# Create the agent
agent = initialize_agent(
    tools=[weather_tool, advice_tool],
    llm=llm,
    agent="conversational-react-description",
    memory=memory,
    verbose=True
)

# Run the agent
if __name__ == "__main__":
    print("Natural Farming AI Agent")
    print("Ask me anything about natural farming, weather, or automation!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response = agent.run(user_input)
        print(f"Agent: {response}")