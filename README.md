# 🪝 HookGen AI 
> 

HookGen AI is a high-speed, open-source tool built to solve a specific problem: **The blank-page syndrome.** It takes your raw, technical thoughts and re-engineers them into "scroll-stopping" LinkedIn hooks using psychological frameworks and the power of **Llama 3 (70B)**.

---

## 💡 The Problem
Most developers and creators have great ideas but struggle with the "Hook"—the first two lines of a post that determine whether someone clicks "See more" or keeps scrolling. 

## ✅ The Solution
HookGen doesn't just "write a post." It uses **Structured Output (Pydantic)** and **Chain-of-Thought** prompting to:
1.  **Analyze** your input for core "value hooks."
2.  **Apply** viral frameworks like **AIDA** (Attention, Interest, Desire, Action) or **Contrarian** thinking.
3.  **The Unique Twist:** It provides a **Virality Score** and an **AI Critique**, explaining the marketing psychology behind why the generated hook actually works.

---

## 🛠️ The Tech Stack
- **Backend:** [Flask](https://flask.palletsprojects.com/) (Python)
- **Orchestration:** [LangChain](https://www.langchain.com/) 
- **Inference Engine:** [Groq](https://groq.com/)- *Average latency: < 0.8s*
- **Package Manager:** [uv](https://github.com/astral-sh/uv) (The fast, modern alternative to pip)
- **Frontend:** HTML5, Tailwind CSS, and AJAX (for a zero-page-reload experience)

---

## 🚀 Getting Started

### Prerequisites
Make sure you have `uv` installed. If not, get it here: [astral.sh/uv](https://astral.sh/uv)

### Installation
1. **Clone the repository**
   ```bash
   git clone https://github.com/10486-JosephMutua/hookgen.git
   cd hookgen-aicls

2.  **Sync dependencies**
    ```bash
    uv sync

3.  **Set up your environment**
    Create a .env file in the root directory and add your Groq API Key
    ```bash
    GROQ_API_KEY=gsk_your_key_here

4. **Run the application**
    ```bash
    uv run app.py



