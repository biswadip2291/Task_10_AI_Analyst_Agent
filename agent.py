#### **File: `agent.py`**
import os
from modules import data_handler, analysis, llm_interaction, report_generator

def main():
    """Main orchestration script for the AI Data Analyst Agent."""
    
    print("--- Starting AI Data Analyst Agent ---")
    
    # Define file paths
    source_data_path = "data/player_stats.csv"
    sanitized_data_path = "output/sanitized_player_stats.csv"
    report_output_path = "output/Generated_Report.md"
    
    # --- STAGE 1: Data Handling ---
    print("\n[1/5] Loading and sanitizing data...")
    sanitized_df = data_handler.load_and_sanitize(source_data_path, sanitized_data_path)
    if sanitized_df is None:
        print("Agent stopped due to data loading error.")
        return
    print("Data handling complete.")
    
    # --- STAGE 2: Statistical Analysis ---
    print("\n[2/5] Performing statistical analysis and uncertainty quantification...")
    player_of_interest = "Player G" # Corresponds to Joely Caramelli
    stats, ci = analysis.analyze_player_efficiency(sanitized_df, player_of_interest)
    print("Statistical analysis complete.")
    
    # --- STAGE 3: LLM Narrative Generation ---
    print("\n[3/5] Generating narrative summary with LLM...")
    narrative = llm_interaction.generate_narrative(sanitized_df, stats, ci, player_of_interest)
    print("LLM narrative generation complete.")
    
    # --- STAGE 4: Report Generation ---
    print("\n[4/5] Assembling final stakeholder report...")
    report_generator.create_report(
        stats=stats,
        ci=ci,
        narrative=narrative,
        player_of_interest=player_of_interest,
        output_path=report_output_path
    )
    print(f"Report generation complete. See: {report_output_path}")
    
    # --- STAGE 5: Completion ---
    print("\n[5/5] Agent workflow finished successfully. ---")

if __name__ == "__main__":
    # Ensure output directory exists
    os.makedirs("output", exist_ok=True)
    main()