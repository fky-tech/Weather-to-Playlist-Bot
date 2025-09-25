def map_weather_to_mood(description: str, temperature: float) -> str:
    """
    Convert weather description and temperature to a mood category.
    """
    description = description.lower()

    if "rain" in description or "drizzle" in description:
        return "melancholy"
    elif "clear" in description and temperature > 25:
        return "energetic"
    elif "clear" in description:
        return "happy"
    elif "cloud" in description:
        return "calm"
    elif "snow" in description:
        return "cozy"
    elif temperature < 10:
        return "reflective"
    else:
        return "neutral"
