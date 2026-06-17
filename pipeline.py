# pipeline.py — Master Orchestrator
# Runs all 5 agents in sequence.
# Usage:
#   python pipeline.py
#   python pipeline.py "मेरी गेहूं में पीले धब्बे हैं"

import sys, json, time

from agents.agent1_translator       import run_translator_agent
from agents.agent2_crop_doctor      import run_crop_doctor_agent
from agents.agent3_market_advisor   import run_market_advisor_agent
from agents.agent4_weather_advisor  import run_weather_advisor_agent
from agents.agent5_report_generator import run_report_generator_agent


def run_pipeline(farmer_input: str, generate_audio: bool = True) -> dict:
    print("\n" + "="*60)
    print("  🌾  RURAL FARMER ADVISORY AGENT — PIPELINE START")
    print("="*60)

    start_time = time.time()
    all_outputs = {}

    # Agent 1: Translate + extract context
    try:
        translator_output = run_translator_agent(farmer_input)
        all_outputs["translator"] = translator_output
    except Exception as e:
        return {"error": str(e)}

    context = translator_output

    # Agents 2, 3, 4: Run sequentially (swap with ThreadPoolExecutor for parallel)
    for name, fn, key, fallback in [
        ("Crop Doctor",     run_crop_doctor_agent,     "crop_doctor",     {"crop_advice": {}}),
        ("Market Advisor",  run_market_advisor_agent,  "market_advisor",  {"market_advice": {}}),
        ("Weather Advisor", run_weather_advisor_agent, "weather_advisor", {"weather_advice": {}}),
    ]:
        try:
            all_outputs[key] = fn(context)
        except Exception as e:
            print(f"\n⚠️  Agent ({name}) failed: {e}")
            all_outputs[key] = fallback

    # Agent 5: Merge into final report
    try:
        report_output = run_report_generator_agent(all_outputs, generate_audio)
        all_outputs["report"] = report_output
    except Exception as e:
        return {"error": str(e), "partial_outputs": all_outputs}

    elapsed = round(time.time() - start_time, 2)
    print(f"\n✅ PIPELINE COMPLETE ({elapsed}s)")
    print(report_output["final_report"])
    return all_outputs


if __name__ == "__main__":
    if len(sys.argv) > 1:
        farmer_input = " ".join(sys.argv[1:])
    else:
        # Default Hindi demo query
        farmer_input = "मेरी गेहूं की फसल में पीले धब्बे आ रहे हैं। क्या करूं?"

    run_pipeline(farmer_input, generate_audio=False)