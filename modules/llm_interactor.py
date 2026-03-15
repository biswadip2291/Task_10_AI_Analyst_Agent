import os
import openai

def generate_narrative(df, stats, ci, player_name):
    """Generates a bias-mitigated narrative using an LLM."""
    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Bias Mitigation Strategy: Role-playing and demanding balance
    system_prompt = (
        "You are an objective, neutral data analyst. Your sole purpose is to "
        "summarize statistical findings in plain English for a non-technical audience. "
        "Provide a balanced analysis, citing both strengths (high opportunity creation) and "
        "weaknesses (low conversion rate) based ONLY on the data provided. Do not speculate."
    )
    
    user_prompt = f"""
    Here is a sanitized dataset of player performance:
    {df.to_string()}

    Here are the key statistical findings for {player_name}:
    - Team Average Shooting %: {stats['team_avg_pct']:.1%}
    - {player_name}'s Average Shooting %: {stats['player_avg_pct']:.1%}
    - {player_name} took {stats['player_shots']} shots, which is a high volume.
    - A 95% confidence interval for {player_name}'s true shooting % is [{ci[0]:.1%}, {ci[1]:.1%}].

    Based on this, provide a 1-2 paragraph summary explaining {player_name}'s performance.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2, # Low temperature for factual tasks
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling LLM API: {e}")
        return "Failed to generate narrative due to an API error."