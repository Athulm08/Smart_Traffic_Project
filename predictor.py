def get_user_input(day_map, weather_map):
    print("\n--- NEW PREDICTION ---")
    hour = int(input("Enter Hour (0-23): "))
    print(f"Options for Day: {list(day_map.keys())}")
    day = input("Enter Day Type: ")
    print(f"Options for Weather: {list(weather_map.keys())}")
    weather = input("Enter Weather: ")
    
    # Convert text to the numbers the model expects
    day_num = day_map.get(day, 0)
    weather_num = weather_map.get(weather, 0)
    
    return [[hour, day_num, weather_num]]

def show_result(prediction, target_map):
    # Reverse the map to get text back (e.g., 2 -> 'High')
    reverse_map = {v: k for k, v in target_map.items()}
    result_text = reverse_map[prediction[0]]
    
    print(f"DEBUG: Model output code {prediction[0]}")
    print(f">>> RESULT: The predicted traffic level is: {result_text}")