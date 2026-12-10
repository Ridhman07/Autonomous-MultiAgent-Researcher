import asyncio
import os
from gpt_researcher import GPTResearcher

async def generate_technical_report(query: str, report_type: str = "research_report"):
    """
    Executes a multi-agent planner -> crawler -> synthesizer workflow
    to produce a cited technical research report.
    """
    researcher = GPTResearcher(query=query, report_type=report_type)
    print(f"[*] Gathering and cross-verifying sources for: {query}")
    await researcher.conduct_research()

    print("[*] Synthesizing structured report with citations...")
    report = await researcher.write_report()

    os.makedirs("sample_outputs", exist_ok=True)
    output_path = os.path.join("sample_outputs", "latest_research_report.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"[+] Report saved to {output_path}")
    return report

if __name__ == "__main__":
    sample_query = "Comparative analysis of hybrid transformer ensembles vs single-model baselines in NLP classification"
    asyncio.run(generate_technical_report(sample_query))