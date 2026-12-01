
from ticket_analyzer import analyze_ticket
from knowledge_base.knowledge import knowledge_base
from knowledge_retriever import KnowledgeRetriever
from context_builder import build_context
from resolution_generator import generate_resolution


def run_rag_pipeline(ticket):

    # Step 1: Analyze ticket
    analysis = analyze_ticket(ticket)

    # Step 2: Retrieve relevant knowledge articles
    retriever = KnowledgeRetriever(knowledge_base)

    retrieved_docs = retriever.search(
        analysis["query"],
        top_k=3
    )

    # Step 3: Build context
    context = build_context(retrieved_docs)

    # Step 4: Generate resolution
    resolution = generate_resolution(
    ticket,
    retrieved_docs,
    context
    )

    return {
        "ticket_analysis": analysis,
        "retrieved_documents": retrieved_docs,
        "context": context,
        "resolution": resolution
    }



if __name__ == "__main__":

    ticket = {
    "id": "T-103",
    "title": "Employee Payroll Calculation Error",
    "description": "Salary calculation is incorrect.",
    "category": "Software",
    "priority": "P4"
}

    result = run_rag_pipeline(ticket)

    print("\n========== TICKET ANALYSIS ==========")
    print(result["ticket_analysis"])

    print("\n========== RETRIEVED DOCUMENTS ==========")

    for doc in result["retrieved_documents"]:
        print(doc["id"], "-", doc["title"])

    print("\n========== GENERATED RESOLUTION ==========")
    print(result["resolution"])
