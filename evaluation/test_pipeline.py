import json
import time

from agents.graphrag_investigation import investigate

transaction_id = "TXN0022"

start = time.time()
result = investigate(transaction_id)
latency = time.time() - start

assert result["transaction_id"] == transaction_id
assert isinstance(result["graph_context"], dict)
assert isinstance(result["similar_evidence"], list)

print("Pipeline test: PASSED")
print(f"Execution time: {latency:.2f} seconds")
print(f"Graph context available: {bool(result['graph_context'])}")
print(f"Retrieved evidence: {len(result['similar_evidence'])}")