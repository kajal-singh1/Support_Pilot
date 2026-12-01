
def build_context(results):

    context = ""

    for result in results:

        context += f"""
Knowledge Base Article:
ID: {result['id']}
Title: {result['title']}
Relevance: {result['score']:.2f}

{result['content']}

--------------------------------
"""

    return context

if __name__ == "__main__":

    from knowledge_base.knowledge import knowledge_base
    from knowledge_retriever import KnowledgeRetriever

    retriever = KnowledgeRetriever(knowledge_base)

    results = retriever.search(
        "VPN connection timeout on corporate network",
        top_k=2
    )

    context = build_context(results)

    print(context)
