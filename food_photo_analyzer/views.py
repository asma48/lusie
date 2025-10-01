import base64
import json
import os
from openai import OpenAI
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from food_photo_analyzer.serializer import ImageSerializer




client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class FoodImageAnalyzer(APIView):
    def post(self, request):
        serialize_image = ImageSerializer(data=request.data)
        if serialize_image.is_valid():
            image = serialize_image.validated_data['image']
            image_base64 = base64.b64encode(image.read()).decode("utf-8")

            prompt = """
                    You are a nutrition expert. Analyze the food in this image and estimate its nutritional values.

                    Return the result ONLY in valid JSON (no markdown, no code fences).     

                    Rules:
                    - "food_name" must be the detected food’s name. If unknown, return "Unknown".
                    - "calories" must be an estimated integer (in kcal).
                    - All nutritional values inside "nutritional_facts" must be strings with units ("g" for grams, "mg" for milligrams).
                    - Do not include any extra text or keys.

                    Example format:
                    {
                        "food_name": "string",
                        "calories": number,
                        "nutritional_facts": {
                            "protein": "Xg",
                            "carbohydrates": "Xg",
                            "total_fat": "Xg",
                            "fiber": "Xg",
                            "sodium": "Xmg"
                        }
                    }
                    """

            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": prompt},
                                {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + image_base64}},
                            ],
                        }
                    ],
                )
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_502_BAD_GATEWAY)

            raw_output = response.choices[0].message.content

            parsed = parse_food_analysis(raw_output)

            return Response(data = {"message":"Food Image Analyze Successfully",
                                    "data": [parsed]}, 
                                    status=status.HTTP_200_OK)





def parse_food_analysis(raw_output):
    try:

        parsed = json.loads(raw_output)
        
        food_name = parsed.get("food_name", "Unknown")
        calories = parsed.get("calories", 0)

        nutritional_facts = parsed.get("nutritional_facts", {})
        protein = nutritional_facts.get("protein", "0g")
        carbohydrates = nutritional_facts.get("carbohydrates", "0g")
        total_fat = nutritional_facts.get("total_fat", "0g")
        fiber = nutritional_facts.get("fiber", "0g")
        sodium = nutritional_facts.get("sodium", "0mg")

 
        result = {
            "food_name": food_name,
            "calories": calories,
            "nutritional_facts": {
                "protein": protein,
                "carbohydrates": carbohydrates,
                "total_fat": total_fat,
                "fiber": fiber,
                "sodium": sodium,
            }
        }
        return result

    except Exception:

        return {
            "food_name": "Unknown",
            "calories": 0,
            "nutritional_facts": {
                "protein": "0g",
                "carbohydrates": "0g",
                "total_fat": "0g",
                "fiber": "0g",
                "sodium": "0mg",
            }
        }
