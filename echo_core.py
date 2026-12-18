from typing import TypedDict

from langgraph.graph import StateGraph, END

from modules.claim_extractor import extract_claims
from modules.evidence_search import search_both_sides

from modules.vector_store import (
    create_vector_store,
    retrieve_relevant_evidence
)

from modules.verifier import verify_claim


# Define workflow state

class EchoState(TypedDict):

    text: str
    claims: list
    results: list


# NODE 1: CLAIM EXTRACTION

def claim_extraction_node(state):

    claims = extract_claims(state["text"])

    return {
        "claims": claims
    }


# ==========================================
# NODE 2: ADVANCED EVIDENCE SEARCH
# ==========================================

def evidence_node(state):

    results = []

    for item in state["claims"]:

        claim = item["claim"]

        # Search for supporting and contradicting evidence

        search_results = search_both_sides(claim)

        # Create vector store

        vector_store = create_vector_store(
            search_results
        )

        # Retrieve relevant evidence

        relevant_evidence = retrieve_relevant_evidence(
            claim,
            vector_store,
            k=5
        )

        results.append({

            "claim": claim,

            "evidence": relevant_evidence

        })

    return {

        "results": results

    }


# NODE 3: CLAIM VERIFICATION

def verification_node(state):

    final_results = []

    for item in state["results"]:

        verification = verify_claim(
            item["claim"],
            item["evidence"]
        )

        final_results.append({

            "claim": item["claim"],

            "evidence": item["evidence"],

            "verification": verification

        })

    return {
        "results": final_results
    }


# CREATE LANGGRAPH WORKFLOW

workflow = StateGraph(EchoState)


workflow.add_node(
    "extract_claims",
    claim_extraction_node
)

workflow.add_node(
    "search_evidence",
    evidence_node
)

workflow.add_node(
    "verify_claims",
    verification_node
)


# DEFINE EXECUTION ORDER

workflow.set_entry_point("extract_claims")

workflow.add_edge(
    "extract_claims",
    "search_evidence"
)

workflow.add_edge(
    "search_evidence",
    "verify_claims"
)

workflow.add_edge(
    "verify_claims",
    END
)


# COMPILE WORKFLOW

echo_app = workflow.compile()


# MAIN FUNCTION

def run_echo(text):

    result = echo_app.invoke({

        "text": text,

        "claims": [],

        "results": []

    })

    return result