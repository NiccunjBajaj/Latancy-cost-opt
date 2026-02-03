# Sys1 or Sys2: Dual-Process AI Router

A research-inspired AI orchestration system that routes user queries between two "systems" based on complexity:
- **System 1 (Fast/Intuitive):** Optimized for low-latency, mechanical tasks, and tool usage (e.g., formatting, extraction).
- **System 2 (Slow/Analytical):** Optimized for complex reasoning, multi-step planning, and nuanced responses.

This project demonstrates how to use an "Intent Classifier" and "Response Validator" to minimize costs and latency while maintaining high performance for complex tasks.

## 🚀 Features
- **Smart Routing:** Uses a Pydantic-powered classifier to decide which system handles a request.
- **Auto-Escalation:** If System 1 produces a response that is too short or uncertain, the system automatically escalates to System 2.
- **Contextual Summarization:** Summarizes long conversations every 2 turns to keep the routing context concise and cost-effective.
- **Dual Interfaces:** Includes both a CLI version and a modern Streamlit Web UI.
- **Structured Outputs:** Utilizes the OpenAI `.parse()` API for guaranteed JSON schema adherence.

## 🛠️ Project Structure
```text
sys1_or_sys2/
├── main.py              # CLI entry point
├── streamlit_app.py     # Web UI entry point
├── config.py            # API client and model configuration
├── router.py            # The core routing logic
├── classifier.py        # Intent classification (System 1 vs 2)
├── system1.py           # Fast system with tool support
├── system2.py           # Reasoning system for complex tasks
├── summarizer.py        # Context management/summarization
├── validator.py         # Response quality checker
└── tools/               # Mock tools for System 1
    ├── extractor.py
    └── formatter.py
```

## ⚙️ Setup

### 1. Prerequisites
- Python 3.10+
- OpenAI API Key (configured in `config.py` or via environment)

### 2. Install Dependencies
```bash
pip install openai streamlit pydantic
```

### 3. Configuration
Open `config.py` and ensure your `MODEL`, `endpoint`, and `token` are correctly set.
*Note: The system currently defaults to `gpt-4o` for all operations.*

## 🖥️ Usage

### Run the CLI
```bash
python main.py
```

### Run the Streamlit UI
```bash
streamlit run streamlit_app.py
```

## 🧠 How it Works
1. **Classification:** Every user message is analyzed by the `classifier.py` to determine if it's "simple" or "complex".
2. **Execution:**
   - **Simple:** Routed to `system1.py`. It has access to tools like `format_text`.
   - **Complex:** Routed to `system2.py`. It uses higher-reasoning prompts.
3. **Validation:** System 1 responses are checked. If they are too brief (under 20 characters) or the classifier confidence was low, the `router.py` will re-run the query through System 2 automatically.
4. **Memory:** The `summarizer.py` periodically condenses the chat history to ensure the router doesn't get overwhelmed by token limits.

## 📝 License
MIT
