from datetime import datetime

def create_report(stats, ci, narrative, player_of_interest, output_path):
    """Assembles the final Markdown report from a template."""
    with open("prompts/report_template.md", "r") as f:
        template = f.read()

    report_content = template.format(
        date=datetime.now().strftime('%Y-%m-%d'),
        player_name=player_of_interest,
        team_avg_pct=f"{stats['team_avg_pct']:.1%}",
        player_avg_pct=f"{stats['player_avg_pct']:.1%}",
        player_shots=stats['player_shots'],
        ci_lower=f"{ci[0]:.1%}",
        ci_upper=f"{ci[1]:.1%}",
        llm_narrative=narrative
    )
    
    with open(output_path, "w") as f:
        f.write(report_content)