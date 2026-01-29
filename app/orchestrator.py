from typing import Dict, Any
from app.rag_pipeline import vector_search
from app.data_access import query_div_last_month

def agentic_answer(question: str, scope: Dict[str, Any] | None = None) -> Dict[str, Any]:
    contexts = vector_search(question, top_k=3)
    product = (scope or {}).get("product", "Product A")
    region  = (scope or {}).get("region", "EU")
    rows = query_div_last_month(product, region)

    parts = [c["text"] for c in contexts]
    answer = (
        f"Here is what I found for {product} in {region}:
"
        f"DIV last month appears in the table preview below.

"
        f"**Definition snippets:**

" + "

".join(parts)
    )
    sources = [c["source"] for c in contexts]
    return {"answer": answer, "sources": sources, "data_preview": rows}
