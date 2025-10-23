import subprocess
import os
from backend.rag_engine import query_rag

def run_shell_command(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True)
    except subprocess.CalledProcessError as e:
        return e.output

def agentic_decision(query):
    if "scrape" in query.lower():
        return run_shell_command("python scripts/scrape_zim_sites.py")
    elif "analyze" in query.lower():
        return query_rag(query)
    elif "report" in query.lower():
        return run_shell_command("python scripts/generate_report.py")
    else:
        return query_rag(query)

if __name__ == "__main__":
    print(agentic_decision("analyze Zimbabwe maize production trends"))
