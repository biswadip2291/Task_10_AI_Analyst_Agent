import pandas as pd
import numpy as np

def bootstrap_ci(data, n_resamples=10000, confidence=0.95):
    """Calculates the bootstrap confidence interval for a mean."""
    means = np.array([np.random.choice(data, size=len(data), replace=True).mean() for _ in range(n_resamples)])
    lower_bound = np.percentile(means, (1-confidence)/2.0 * 100)
    upper_bound = np.percentile(means, (1-(1-confidence)/2.0) * 100)
    return lower_bound, upper_bound

def analyze_player_efficiency(df, player_name):
    """Performs statistical analysis on a specific player."""
    df['Shooting_Pct'] = df['G'] / df['Sh']
    team_avg_pct = df['G'].sum() / df['Sh'].sum()
    
    player_data = df[df['Player'] == player_name]
    if player_data.empty:
        return None, None
        
    player_row = player_data.iloc[0]
    player_goals = int(player_row['G'])
    player_shots = int(player_row['Sh'])
    
    # Create binary shot data for bootstrapping (1=goal, 0=miss)
    player_shot_data = np.array([1] * player_goals + [0] * (player_shots - player_goals))
    
    lower_ci, upper_ci = bootstrap_ci(player_shot_data)
    
    stats = {
        "team_avg_pct": team_avg_pct,
        "player_avg_pct": player_row['Shooting_Pct'],
        "player_goals": player_goals,
        "player_shots": player_shots,
    }
    
    return stats, (lower_ci, upper_ci)