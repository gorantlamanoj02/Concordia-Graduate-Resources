from pathlib import Path


def detect_project_root() -> Path:
    script_parent = Path(__file__).resolve().parent
    candidates = [
        script_parent.parents[2],
        Path.home() / "Downloads" / "INSE6120_Project",
        Path.home() / "Desktop" / "INSE6120_Project",
        Path.cwd().resolve(),
    ]

    for candidate in candidates:
        if (candidate / "01_FINAL_PROJECT_FILES").exists():
            return candidate

    return candidates[0]


PROJECT_DIR = detect_project_root()
FINAL_PROJECT_DIR = PROJECT_DIR / "01_FINAL_PROJECT_FILES"
CAPTURES_DIR = FINAL_PROJECT_DIR / "02_Original_Captures" / "captures"
PRIMARY_DATA_DIR = FINAL_PROJECT_DIR / "05_Primary_Dataset" / "step3_primary_network_dataset"
STEP4_DIR = FINAL_PROJECT_DIR / "06_Analysis_Results" / "step4_domain_analysis"
STEP5_DIR = FINAL_PROJECT_DIR / "06_Analysis_Results" / "step5_http_status"
STEP6_DIR = FINAL_PROJECT_DIR / "06_Analysis_Results" / "step6_endpoint_analysis"
STEP8_DIR = FINAL_PROJECT_DIR / "06_Analysis_Results" / "step8_payload_analysis"
STEP9_DIR = FINAL_PROJECT_DIR / "06_Analysis_Results" / "step9_consolidated_results"

_OUTPUT_DIR_BY_SCRIPT = {
    "01_inventory_har.py": FINAL_PROJECT_DIR / "04_Capture_Inventory",
    "02_extract_har.py": PRIMARY_DATA_DIR,
    "03_domain_analysis.py": STEP4_DIR,
    "04_endpoint_analysis.py": STEP6_DIR,
    "05_status_analysis.py": STEP5_DIR,
    "06_domain_classification.py": STEP4_DIR,
    "07_payload_analysis.py": STEP8_DIR,
    "08_test_string_detection.py": STEP8_DIR,
    "09_generate_graphs.py": STEP9_DIR,
    "10_improve_graphs.py": STEP9_DIR,
}

_GRAPH_OUTPUT_DIR_BY_SCRIPT = {
    "09_generate_graphs.py": STEP9_DIR,
    "10_improve_graphs.py": STEP9_DIR,
}


def get_data_dir(script_name: str) -> Path:
    target_dir = _OUTPUT_DIR_BY_SCRIPT.get(script_name)
    if target_dir is not None:
        target_dir.mkdir(parents=True, exist_ok=True)
        return target_dir
    fallback = PROJECT_DIR / "data"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def get_results_dir(script_name: str) -> Path:
    target_dir = _GRAPH_OUTPUT_DIR_BY_SCRIPT.get(script_name)
    if target_dir is not None:
        target_dir.mkdir(parents=True, exist_ok=True)
        return target_dir
    fallback = PROJECT_DIR / "results"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback

