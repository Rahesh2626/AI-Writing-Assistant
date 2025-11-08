import os
from google import genai
from google.genai import types
import config
from colorama import init, Fore, Style
init(autoreset = True)
client = genai.client(api_key = config.GEMINI_API_KEY)
def generate_response(prompt, temperature = 0.3):
    try:
        contents = [types.Content(role = "user", parts = [types.Part.from_text(text = prompt)])]
        config_params = types.GenerateContentConfig(temperature = temperature)
        response = client.models.generate_content(model = "Gemini-2.0-Flash", contents = contents, config_params)
        return response.text
    except Exception:
        return "Error"
def get_essay_details():
    print(Fore.CYAN + "AI Writing Assitant" )
    topic = input(Fore.YELLOW + "What is the topic of essay")
    essay_type = input("What type of essay are you writing (Descriptive, Arguementative)")
    print(Fore.GREEN + "Select the desizred essay word count")
    print(Fore.GREEN + "1. 300 Words")
    print(Fore.GREEN + "2. 900 Words")
    print(Fore.GREEN + "3. 1200 Words")
    print(Fore.GREEN + "4. 300 Words")
    print(Fore.GREEN + "5. 2000 Words")
    word_count_choice = input("Please Enter the number corresponding to tyour choice")
    word_count_dict = {"1": "300", "2": "900", "3" : "1200", "4" : "2000"}
    length = word_count_dict.get(word_count_choice, "300")
    target_audience = input(Fore.YELLOW + "Who is the target audience for your essay (High School Students, Collage Profesers")
    specific_points = input(Fore.YELLOW + "Do you have any specific points which must be included in essay")
    stance = input( "Which is your stance on the topic (for, against, neutral)")
    reference = input("Are there any sources or references to include")
    writing_style = input("Dou you have any preference for writing style (formal, conventional)")
    outline_needed = input(Fore.YELLOW + "Do you like to suggest a outline first (Yes/No)").lower()
    return{
        "topic": topic,
        "essay_type": essay_type,
        "length": length,
        "target_audience" : target_audience,
        "specific_points" : specific_points,
        
    }