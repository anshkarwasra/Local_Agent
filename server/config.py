

MODEL_REGISTRY = {
    "chat"        : {"model": "qwen2.5-coder:7b","num_ctx":8192},
    "autocomplete": {"model": "qwen2.5-coer:1.5b","num_ctx":2048},
    "agent"       : {"model": "qwen2.5-coer:7b","num_ctx":8192,"tools":True},
    "embed"       : {"model": "nomic-embed-text"},
}
