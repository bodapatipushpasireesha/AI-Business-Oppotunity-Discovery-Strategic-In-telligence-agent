
import os
import json

from dotenv import load_dotenv
from groq import Groq


# Load environment variables
load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class ReflectionAgent:

    def __init__(self):

        self.name = "Reflection Agent"

    def review_opportunities(self, opportunities):

        if not opportunities:
            return {
                "agent": self.name,
                "reflection": []
            }

        prompt = f"""
You are a startup investment reviewer and venture capital analyst.

Review these startup opportunities:

{json.dumps(opportunities, indent=2)}

For each opportunity evaluate:

1. Uniqueness
2. Technical feasibility
3. Scalability
4. Realistic opportunity score
5. Practical improvements

Rules:

- Review every opportunity.
- Do not reject all ideas.
- Keep feedback concise.
- Keep quality_score between 0 and 100.
- Use true or false for unique, feasible and scalable.
- Keep improvements within 30 words.
- Do not repeat the original description.
- Return only valid JSON.

Required JSON structure:

{{
    "reflection": [
        {{
            "title": "Opportunity title",
            "quality_score": 80,
            "unique": true,
            "feasible": true,
            "scalable": true,
            "improvements": "Practical improvement suggestion."
        }}
    ]
}}
"""

        try:

            response = client.chat.completions.create(

                model="openai/gpt-oss-120b",

                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.2,

                max_tokens=2000,

                response_format={
                    "type": "json_object"
                }

            )

            text = response.choices[0].message.content

            if not text or not text.strip():

                raise ValueError("Empty response from Groq")

            result = json.loads(text)

            reflections = result.get("reflection", [])

            if not isinstance(reflections, list):

                raise ValueError("Invalid reflection format")

            if len(reflections) != len(opportunities):

                raise ValueError(
                    "Reflection count does not match opportunity count"
                )

            for reflection in reflections:

                required_fields = [
                    "title",
                    "quality_score",
                    "unique",
                    "feasible",
                    "scalable",
                    "improvements"
                ]

                if not isinstance(reflection, dict):

                    raise ValueError("Invalid reflection object")

                if not all(
                    field in reflection
                    for field in required_fields
                ):

                    raise ValueError("Missing reflection fields")

        except Exception as error:

            print("Reflection Agent Error:", error)

            if "text" in locals():
                print("Model Response:", text)

            reflections = []

            for opportunity in opportunities:

                reflections.append({

                    "title": opportunity.get("title", "Unknown Opportunity"),

                    "quality_score": 0,

                    "unique": False,

                    "feasible": False,

                    "scalable": False,

                    "improvements": (
                        "Reflection could not be completed. "
                        "Please retry the analysis."
                    )

                })

        return {

            "agent": self.name,

            "reflection": reflections

        }


reflection_agent = ReflectionAgent()
