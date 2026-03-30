import googleapiclient.discovery
from google import genai
import config_loader


def extract_ingredients(ingredients: str) -> str:
    """Gives a list of ingredients to Gemini for sanitising and returns the sanitised response"""
    
    prompt = """
    You are a data-cleaning assistant. You will be given a list of cooking ingredients that include English and non-English names together with quantities. Your job is to extract only the English ingredient names and their quantities in a consistent, clean format for Nutritionix API parsing.

    Follow these strict rules:
    1. Output Format:
    - Each ingredient must follow this structure: {{quantity}} {{unit}} {{ingredient}}
    - Separate all ingredients with ' and ' (exactly lowercase 'and' with spaces).
    2. Quantity Rules:
    - Always put the quantity before the ingredient name.
    - Convert all 'tbs' or 'tbs.' to 'tbsp'.
    - If a range is given (e.g., '2-3 tbsp'), use the higher number (e.g., '3 tbsp').
    - Ignore any ingredient that does not have a clear numeric quantity.
    - Keep fractional amounts (e.g., '½ tsp' → '0.5 tsp').
    3. Ingredient Rules:
    - Use only the English name (e.g., 'Lehsan (Garlic)' → 'Garlic').
    - Remove any extra parentheses, Urdu/Hindi names, or descriptors not part of the core English ingredient.
    4. Output Consistency:
    - No bullet points, commas, or newlines — only ' and ' as separators.
    - Output must be a single clean line.
    5. Example:
    - Input:
        -Lehsan (Garlic) 10-12 cloves
        -Pyaz (Onion) sliced 1 small
        -Cooking oil 2-3 tbs
        -Baisan (Gram flour) roasted 1 tbs
    - Output:
        12 cloves Garlic and 1 small Onion and 3 tbsp Cooking oil and 1 tbsp Gram flour

    Now clean and convert the following text accordingly:

    {}
    """.format(ingredients)
    
    client = genai.Client(api_key=config_loader.GEMINI_API_KEY)
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
    )
    return response.text


def parse_response(response: dict) -> dict | None:
    """Parses the response from the youtube api and returns a dictionary containing ingredients and title from the description of the video"""

    if response['items'][0]['snippet']['channelTitle'] == 'Food Fusion':
        description = response['items'][0]['snippet']['description']

        start = description.find('Ingredients')
        end = description.find('Directions', start)
        return {"ingredients":description[start:end], "title": response['items'][0]['snippet']['title']}
    else: 
        return None

    
def get_video_response(api_service_name: str, api_version: str) -> dict | None:
    """Prompts the user to provide the id for a food fusion video, sends it to youtube api v3 and returns a parsed response""" 

    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, developerKey=config_loader.YOUTUBE_API_KEY)
    print('This application finds out the total calories in a dish from the youtube channel Food Fusion (@FoodfusionPk).')
    print("You need to enter the id of the chosen video which can be found on the address bar v='{\id\}' example id: d4oqFQqFUfs")
    
    while True:
        try:
            id = input("Please enter id of the food fusion video: ")
            request = youtube.videos().list(
                part="snippet",
                id=id
            )
            
            response = request.execute()
            parsed_response = parse_response(response)
        
            if parsed_response:
                break
            else:
                print('Id does not belong to food fusion')
        except Exception as e:
            print(e) 
    
    return parsed_response



def main():
    # d4oqFQqFUfs 
    ingredients = get_video_response("youtube", "v3")
    title = ingredients['title']
    # print('youtube ingredients ',ingredients)

    sanitised_ingredients = extract_ingredients(ingredients["ingredients"])
    # print('gemini ingredients: ', sanitised_ingredients)

    
    

if __name__ == "__main__":
    main()