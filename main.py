from agents import Agent, Runner, RunContextWrapper, trace
from connection import config
import asyncio
import rich
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# class Person(BaseModel):
#     name:str
#     user_level:str

# personOne = Person(name="Ali", user_level="junior")

# async def my_dynamic_instructions(ctx: RunContextWrapper[Person], agent: Agent):
#     if ctx.context.user_level.lower == "junior" or ctx.context.user_level.lower == "mid":
#         return "keep your response simple and easy to understand"
#     elif ctx.context.user_level.lower == "senior":
#         return "Keep your vocabulary advanced and technical like you are talking to a PHD holder"

# personalAgent = Agent(
#     name="Agent",
#     instructions=my_dynamic_instructions,
# )

# async def main():
#     with trace("Dynamic instructions practice"):
#         result = await Runner.run(
#             personalAgent,
#             "What is light?",
#             run_config=config,
#             context=personOne
#         )
#     rich.print(result.final_output)


# ------------------------------------------------------------------------------------------------------------------------------------


#Exercise 1: Medical Consultation Assistant (Intermediate)

# class Hospital(BaseModel):
#     user_type: str

# Person = Hospital(user_type = "Doctor")

# async def hospital_dynamic_instructions(ctx: RunContextWrapper[Hospital], agent: Agent):
#     if ctx.context.user_type.lower() == "patient":
#         return "Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring. explain in 1 paragraph"
#     elif ctx.context.user_type.lower() == "medical student":
#         return "Use moderate medical terminology with explanations. Include learning opportunities. Be clear and educational. explain in 1 paragraph"
#     elif ctx.context.user_type.lower() == "doctor":
#         return "Use full medical terminology, abbreviations, and clinical language. Be concise and professional. explain in 1 paragraph"

# MedicalAgent = Agent(
#     name="MedicalAgent",
#     instructions=hospital_dynamic_instructions,
# )

# async def main():
#     with trace("Hospital Agent"):
#         result = await Runner.run(
#             MedicalAgent,
#             "Explain the symptoms and treatment fever.",
#             run_config=config,
#             context=Person
#         )
#     rich.print(result.final_output)


# if __name__ == "__main__":
#     asyncio.run(main())


#----------------------------------------------------------------------------------------------------------------------------------

#Exercise 2: Airline Seat Preference Agent (Intermediate-Advanced)

#Requirement: Build a dynamic instructions system for an airline booking agent that customizes responses based on 
# seat_preference and travel_experience.

# Window + First-time: Explain window benefits, mention scenic views, reassure about flight experience 
# Middle + Frequent: Acknowledge the compromise, suggest strategies, offer alternatives 
# Any + Premium: Highlight luxury options, upgrades, priority boarding

# Context Fields: seat_preference (window/aisle/middle/any), travel_experience (first_time/occasional/frequent/premium)

# class AirlinePassenger(BaseModel):
#     seat_preference: str
#     travel_experience: str

# passenger = AirlinePassenger(seat_preference="middle", travel_experience="frequent")

# async def airline_dynamic_instructions(ctx: RunContextWrapper[AirlinePassenger], agent: Agent):
#     if ctx.context.seat_preference.lower() == "window" and ctx.context.travel_experience.lower() == "first_time":
#         return "Explain the benefits of a window seat, mention scenic views, and reassure about the flight experience."
#     elif ctx.context.seat_preference.lower() == "middle" and ctx.context.travel_experience.lower() == "frequent":
#         return "Acknowledge the compromise of a middle seat, suggest strategies to make it comfortable, and offer alternatives if available."
#     elif ctx.context.seat_preference.lower() == "any" and ctx.context.travel_experience.lower() == "premium":
#         return "Highlight luxury options, upgrades, and priority boarding benefits."
#     else:
#         return "Provide general information about seat options and travel tips."

# AirlineAgent = Agent(
#     name="AirlineAgent",
#     instructions=airline_dynamic_instructions,
# )

# async def airline_main():
#     with trace("Airline Agent"):
#         result = await Runner.run(
#             AirlineAgent,
#             "What are the benefits of my seat choice?",
#             run_config=config,
#             context=passenger
#         )
#     rich.print(result.final_output)

# if __name__ == "__main__":
#     asyncio.run(airline_main())


#----------------------------------------------------------------------------------------------------------------------------------

# Exercise 3: Travel Planning Assistant (Intermediate-Advanced)
# Requirement: Build a dynamic instructions system for a travel planning agent that customizes recommendations based on trip_type and 
# traveler_profile.

# Adventure + Solo: Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people. 
# Cultural + Family: Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations. 
# Business + Executive: Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges. 
# medical_student/doctor

class travelProfile(BaseModel):
    trip_type: str
    traveler_profile: str
    budget: str = "moderate"
    days: int = 2

traveler = travelProfile(trip_type="adventure", traveler_profile="solo")

async def travel_dynamic_instructions(ctx: RunContextWrapper[travelProfile], agent: Agent):
    if ctx.context.trip_type.lower() == "adventure" and ctx.context.traveler_profile.lower() == "solo":
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people."
    elif ctx.context.trip_type.lower() == "cultural" and ctx.context.traveler_profile.lower() == "family":
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."
    elif ctx.context.trip_type.lower() == "business" and ctx.context.traveler_profile.lower() == "executive":
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."
    else:
        return "Provide general travel recommendations and tips."

travelAgent = Agent(
    name="travelAgent",
    instructions=travel_dynamic_instructions,
)

async def travel_main():
    with trace("Travel Agent"):
        result = await Runner.run(
            travelAgent,
            "Plan a trip for me in lahore.",
            run_config=config,
            context=traveler
        )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(travel_main())


