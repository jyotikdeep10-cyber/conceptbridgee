# ConceptBridge - GATE EE Concept Dependency Graph

CONCEPT_GRAPH = {
    "KVL KCL": {
        "prerequisites": [],
        "leads_to": ["Network Theorems", "Mesh Analysis", "Node Analysis"],
        "gate_weightage": "High",
        "your_book": "Ravish Singh Chapter 1"
    },
    "Network Theorems": {
        "prerequisites": ["KVL KCL"],
        "leads_to": ["Two Port Networks", "Laplace Transform"],
        "gate_weightage": "Very High",
        "your_book": "Ravish Singh Chapter 3"
    },
    "Laplace Transform": {
        "prerequisites": ["Network Theorems"],
        "leads_to": ["Transfer Functions", "Network Functions"],
        "gate_weightage": "Very High",
        "your_book": "Ravish Singh Chapter 5"
    },
    "Network Functions": {
        "prerequisites": ["Laplace Transform"],
        "leads_to": ["Network Synthesis", "Two Port Networks"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 4"
    },
    "Two Port Networks": {
        "prerequisites": ["Network Theorems", "Network Functions"],
        "leads_to": ["ABCD Parameters", "Z Parameters", 
                     "Y Parameters", "H Parameters"],
        "gate_weightage": "Very High",
        "your_book": "Ravish Singh Chapter 8"
    },
    "Z Parameters": {
        "prerequisites": ["Two Port Networks"],
        "leads_to": ["ABCD Parameters"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 6"
    },
    "Y Parameters": {
        "prerequisites": ["Two Port Networks"],
        "leads_to": ["ABCD Parameters"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 6"
    },
    "H Parameters": {
        "prerequisites": ["Two Port Networks"],
        "leads_to": ["G Parameters", "ABCD Parameters"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 6"
    },
    "G Parameters": {
        "prerequisites": ["H Parameters"],
        "leads_to": ["ABCD Parameters"],
        "gate_weightage": "Medium",
        "your_book": "SK Bhattacharya Chapter 6"
    },
    "ABCD Parameters": {
        "prerequisites": ["Z Parameters", "Y Parameters", "H Parameters"],
        "leads_to": ["Transmission Lines", "Network Synthesis"],
        "gate_weightage": "Very High",
        "your_book": "Ravish Singh Chapter 8"
    },
    "Network Synthesis": {
        "prerequisites": ["Network Functions", "Laplace Transform"],
        "leads_to": ["Foster Form", "Cauer Form"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 7"
    },
    "Foster Form": {
        "prerequisites": ["Network Synthesis"],
        "leads_to": ["Cauer Form"],
        "gate_weightage": "High",
        "your_book": "SK Bhattacharya Chapter 7"
    },
    "Cauer Form": {
        "prerequisites": ["Foster Form"],
        "leads_to": [],
        "gate_weightage": "Very High",
        "your_book": "SK Bhattacharya Chapter 7"
    },
    "Basic Electromagnetics": {
        "prerequisites": [],
        "leads_to": ["Maxwell Equations", "Electrostatics"],
        "gate_weightage": "High",
        "your_book": "Sadiku Chapter 3"
    },
    "Electrostatics": {
        "prerequisites": ["Basic Electromagnetics"],
        "leads_to": ["Maxwell Equations"],
        "gate_weightage": "High",
        "your_book": "Sadiku Chapter 4"
    },
    "Maxwell Equations": {
        "prerequisites": ["Electrostatics"],
        "leads_to": ["Poynting Vector", "Transmission Lines"],
        "gate_weightage": "Very High",
        "your_book": "Sadiku Chapter 9"
    },
    "Poynting Vector": {
        "prerequisites": ["Maxwell Equations"],
        "leads_to": ["Transmission Lines"],
        "gate_weightage": "High",
        "your_book": "Sadiku Chapter 10"
    },
    "Transmission Lines": {
        "prerequisites": ["ABCD Parameters", "Poynting Vector"],
        "leads_to": [],
        "gate_weightage": "Very High",
        "your_book": "Sadiku Chapter 11"
    },
}

def get_prerequisites(topic):
    if topic not in CONCEPT_GRAPH:
        return []
    return CONCEPT_GRAPH[topic]["prerequisites"]

def get_missing_prerequisites(topic, studied_topics):
    prereqs = get_prerequisites(topic)
    return [p for p in prereqs if p not in studied_topics]

def get_study_order(topic):
    order = []
    def dfs(t):
        for prereq in CONCEPT_GRAPH.get(t, {}).get("prerequisites", []):
            dfs(prereq)
        if t not in order:
            order.append(t)
    dfs(topic)
    return order