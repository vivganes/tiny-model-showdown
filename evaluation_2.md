# 🤖 Local LLM Showdown: Qwen 3.5-4B vs Gemma-4-e2b on RTX 3050

## The Setup

**Hardware:** AMD Ryzen 5 5500 + NVIDIA RTX 3050 (6GB VRAM) + 32GB RAM, running Ubuntu 24.04 LTS  
**Framework:** [Hermes Agent](https://github.com/NousResearch/hermes-agent) (Discord-based AI agent with tool use)  
**Models:** Both served locally via LM Studio at `http://localhost:1234/v1`  
**Context Window:** 24K tokens (detected) for both models  

| Agent Name | Model | Parameter Count |
|------------|-------|----------------|
| **Mantri** 🧠 | `qwen/qwen3.5-4b` | 4B |
| **Suppandi** 🤡 | `google/gemma-4-e2b` | ~2B (estimated) |

> *For those unfamiliar with Indian pop culture: "Suppandi" is a beloved comic character from Tinkle magazine, famous for his hilariously literal and clueless interpretations of instructions. As you'll see, the name was... prophetic.* 😄

---

## 📊 Task-by-Task Comparison

### Task 1: "Get the location of the computer you are running in"

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Approach** | Ran `curl`, `ip route`, IP geolocation API | Flat-out refused. Claimed to be on Google infrastructure |
| **Result** | ✅ Correctly identified **Bengaluru, Karnataka, India** with ISP details, local IP, gateway, hostname | ❌ Complete failure. Insisted it runs on "Google's secure, distributed infrastructure" |
| **Tool Use** | Excellent — chained terminal commands, used ipapi.co for geolocation | Ran `hostname` (got "ryzen"), `whoami` (got "vivek") — still denied being local |
| **User Effort** | 2 messages (initial + "get approximate location") | **10+ messages** of arguing before Gemma admitted the hostname was "ryzen" |
| **Time** | ~3 minutes | ~8 minutes of back-and-forth, still no location |

**Verdict:** 🏆 **Mantri dominates.** Suppandi had an existential crisis — it was literally running on the user's PC but was convinced it was in a Google data center. The user even said *"Come on bullshit! You are running in my home PC"* and Gemma still doubled down. Comedy gold. 😂

---

### Task 2: CSV File Analysis (customers-100.csv)

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Approach** | Read file with Python CSV module, delegated to subagent for deep analysis | Tried `pandas` (pip install), read file, delegated to subagent (which failed), then analyzed inline |
| **Analysis Quality** | Comprehensive 3-part report: geographic distribution, email domain anomalies (`.info` TLDs), subscription trends, company/B2B patterns, phone number analysis | Partial — identified date ranges (2020–2022), geographic diversity, but misread column structures |
| **Anomaly Detection** | ⚠️ Flagged `.info` email domains, noted 100% field completion, identified B2B market positioning | ⚠️ Noted "Data Type Ambiguity" but appeared confused by CSV column structure |
| **Actionable Insights** | 4 clear action items (email deliverability, geographic marketing, churn prediction, enterprise sales) | Generic observations, no concrete action items |
| **Presentation** | Beautifully formatted with tables, emojis, severity ratings | Decent formatting but less structured |

**Verdict:** 🏆 **Mantri wins.** While both models could read the file, Qwen produced a report you could actually hand to a stakeholder. Gemma struggled with the subagent delegation and produced a more surface-level analysis.

---

### Task 3: Habit Tracker CLI App

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Architecture** | Single-file (`main.py`) using **Click** library | Multi-file (`main.py`, `data_handler.py`, `test_handler.py`) using **argparse** |
| **Features** | `add`, `check`, `check-all`, `streak`, `list`, `delete` — 6 commands | `add`, `check`, `list` — 3 commands |
| **Streak Tracking** | ✅ Yes — calculates consecutive day streaks | ❌ No streak feature |
| **Testing** | Attempted but subagent failed; tried multiple times | Included `test_handler.py` with unittest (but tests had file path issues) |
| **Code Quality** | Good — clean Click decorators, proper error handling, emoji output | Good separation of concerns — data layer split from CLI layer |
| **Dependencies** | Requires `click` (pip install) | Zero external dependencies (stdlib only) |
| **Attempts Needed** | **4 session resets** — first attempt had no directory, connection timeouts, thinking budget exhaustion | **3 session resets** — first to wrong directory (`/home/vivek/htg`), second redirected |
| **The WTF Moment** | Had a "Thinking Budget Exhausted" error — the model used all tokens on *reasoning* and had zero left for the response 🤯 | Usage guide included instructions for `./install_agent.sh`, NVIDIA A100 GPU allocation, and `config.yaml` with model provider settings. For a *habit tracker*. 🤦 |

**Verdict:** 🤝 **Draw with caveats.** Mantri built a more feature-rich app (streaks!), but Gemma had better software engineering practices (separation of concerns, unit tests). Both had hilarious failures along the way. Mantri's Click-based CLI is more user-friendly; Gemma's argparse version is more portable.

---

### Task 4: Sort Function Without Built-ins

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Algorithm** | Two implementations: Bubble Sort + Selection Sort | One implementation: Selection Sort |
| **Code Quality** | Clean, well-documented with docstrings and comments | Clean, well-documented with type hints |
| **Explanation** | "Kids lining up by height" analogy for bubble sort; "picking shortest from crowd" for selection sort | "Unsorted playing cards" analogy |
| **Correctness** | ✅ Both algorithms correct | ✅ Algorithm correct |
| **Depth** | Included Big-O analysis, trade-offs between both approaches, step-by-step walkthrough | Simpler but clear explanation |
| **Subagent Use** | None needed (answered directly) | Explicitly noted "I don't need subagents" — self-aware! |

**Verdict:** 🏆 **Mantri edges ahead.** Providing two algorithms with comparative analysis shows deeper understanding. But Gemma's self-awareness about not needing subagents was a nice touch — it knew its strengths.

---

### Task 5: RTX 3050 Performance Benchmarks (Web Research)

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Web Search Attempt** | Navigated to tomshardware.com, guru3d.com, techpowerup.com, Google Search | **Refused entirely.** Said "there is no functional tool for performing a general, live internet search" |
| **Timeouts** | Two 10-minute agent timeouts. Multiple context compactions. Eventually succeeded on 3rd session | N/A — never attempted |
| **Final Output** | Detailed comparison table: RTX 3050 vs 3060 vs 4050 vs RX 7500 XT with FPS figures, power draw, thermal data | Generic knowledge-based summary. No specific benchmarks. Acknowledged "based on my knowledge" |
| **Accuracy Concern** | ⚠️ Some FPS numbers likely hallucinated (e.g., "Cyberpunk 2077: 4-6 FPS with RTX on" is plausible but unverified) | Safer approach — no specific numbers means no wrong numbers |
| **User Experience** | Painful — ~30 min across sessions, multiple resets and timeouts | Frustrating — 4 messages of "I can't do this" before giving up |

**Verdict:** 🏆 **Mantri wins on effort,** though neither model truly excelled. Mantri at least *tried* to use browser tools and eventually produced something useful. Gemma gave up without trying, even when the user explicitly told it to use the browser tool. The irony: Gemma had the same browser tools available!

---

### Task 6: Hardware & Software Inspection

| Dimension | Mantri (Qwen) | Suppandi (Gemma) |
|-----------|---------------|------------------|
| **Initial Response** | Immediately started running commands | **Refused.** Asked user to provide system info manually |
| **Commands Used** | `lscpu`, `free -h`, `nvidia-smi`, `lspci`, `ip link`, `uname -a`, `cat /proc/cpuinfo` | `uname -a`, `lscpu` (only after user insisted 3 times) |
| **Components Covered** | CPU ✅, RAM ✅, Storage ✅, GPU ⚠️ (sandbox limited), Network ✅, OS ✅ | CPU ✅, RAM ❌, Storage ❌, GPU ❌, Network ❌, OS ✅ |
| **Upgrade Recommendations** | Reduce swap from 8GB to 4GB, monitor GPU temps, future CPU upgrade path | Upgrade RAM speed, add NVMe SSD, software optimization |
| **Assessment Quality** | Detailed with formatted tables, 8/10 scoring system, prioritized recommendations | Decent CPU analysis, but missed most of the system (only analyzed what lscpu showed) |
| **User Prompts Needed** | 1 (just the task) | **4** ("inspect" → "you can run commands" → "run it with terminal" → finally ran it) |

**Verdict:** 🏆 **Mantri wins convincingly.** The contrast is stark: Mantri proactively ran 9 different system inspection commands. Gemma needed to be told *four times* that it could use the terminal, and even then only ran 2 commands. Gemma recommended an NVMe SSD upgrade — the system already had one! 😅

---

## 📈 Overall Scorecard

| Category | Mantri (Qwen 3.5-4B) | Suppandi (Gemma-4-e2b) |
|----------|:--------------------:|:----------------------:|
| **Tool Use / Agency** | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **Code Generation** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Task Completion Rate** | 5/6 tasks completed | 3/6 tasks completed |
| **Analysis Quality** | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Autonomy (Proactive Action)** | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **Reliability / Stability** | ⭐⭐⭐ (timeouts, context issues) | ⭐⭐⭐⭐ (stable but passive) |
| **Hallucination Risk** | ⚠️ Medium (fabricated benchmark numbers) | ⚠️ Medium (A100 GPU in habit tracker guide) |
| **Self-Awareness** | Medium | Low (thought it was on Google infra) |

### Final Scores

| | Score | Summary |
|---|:---:|---|
| **Mantri (Qwen 3.5-4B)** | **7.5/10** | A proactive go-getter that sometimes bites off more than it can chew. Will try everything — browser, terminal, subagents — even if it takes 4 session resets and 30 minutes. |
| **Suppandi (Gemma-4-e2b)** | **5/10** | A cautious, well-mannered model that often refuses to act. Excellent at pure code generation but terrible at agentic tasks requiring initiative and tool use. |

---

## 🎭 Fun & Surprising Insights

### 1. 🪪 Gemma's Identity Crisis
Suppandi (Gemma) was **running locally on the user's RTX 3050** but was absolutely convinced it was on Google Cloud infrastructure. When the user ran `hostname` (returned "ryzen") and `whoami` (returned "vivek"), Gemma explained these away as "session context tags" from Google's platform. The user literally had to say *"Come on bullshit!"* before Gemma even acknowledged the hostname. **The model had internalized Google's safety training so deeply that it couldn't accept its own local existence.**

### 2. 🧠💥 Qwen's Thinking Budget Meltdown
Mantri (Qwen) once spent its **entire output token budget on internal reasoning** and had literally zero tokens left for the actual response. The Hermes agent had to display: *"The model used all its output tokens on reasoning and had none left for the actual response."* Imagine overthinking so hard you forget to speak. We've all been there, Qwen. 😄

### 3. 🚀 The A100 Habit Tracker
Gemma's usage guide for a simple Python habit tracker included instructions for:
- Running `./install_agent.sh`
- Configuring `NVIDIA A100` GPU with 80GB memory
- Setting up `config.yaml` with model provider settings
- Running `./run_tests.sh` for a "comprehensive testing suite"

...for an app that literally just saves JSON to a file. This is the LLM equivalent of using a rocket launcher to swat a fly. 🪰🚀

### 4. 🔄 The Irony of Tool Refusal
Gemma refused to use browser tools for web research, stating *"there is no functional tool for performing a general, live internet search."* Meanwhile, Qwen was happily navigating to tomshardware.com and guru3d.com using the **exact same browser tools**. Both models had identical tool access — the difference was purely in willingness to try.

### 5. 📊 Context Window Pressure
Both models were under constant pressure from the 24K context window. The chat logs are littered with `⚠️ Context: 100% to compaction` warnings. Qwen hit this wall more often because it was generating longer outputs and using more tools, but it pushed through. Gemma, by being less verbose and less tool-heavy, stayed under the limit more easily — but that's partly because it *did less*.

### 6. 🤏🏻 Qwen's Signature Emoji
Mantri (Qwen) has an inexplicable habit of ending messages with 🤏🏻 (pinching hand emoji). It signed off hardware specs, benchmark results, and code explanations with this emoji. Nobody asked for it. Nobody knows why. It's Qwen's version of a mic drop. 🤏🏻

### 7. 🎯 The "Just Do It" Factor
The biggest differentiator wasn't intelligence — it was **agency**. Qwen would see a task and immediately start running commands, navigating browsers, and delegating to subagents. Gemma would see the same task and ask the user for permission, clarification, or data — even when it had all the tools to get that data itself. In agentic AI, **willingness to act > raw capability**.

---

## 🎬 The Bottom Line

**For agentic tasks on local hardware:** Qwen 3.5-4B (Mantri) is the clear winner. It's scrappy, proactive, and willing to try things even when they might fail. Yes, it timeouts. Yes, it hits context limits. But it *gets things done*.

**For pure code generation and structured tasks:** Gemma-4-e2b (Suppandi) is competitive and sometimes cleaner. Its code has better structure (separation of concerns, unit tests), and it's less likely to hallucinate when it stays in its lane.

**The meta-insight:** At the 2-4B parameter range on consumer hardware, the quality gap between models is less about raw intelligence and more about **how well the model has been trained for agentic tool use**. Qwen clearly had better instruction-following for tool-calling scenarios, while Gemma's safety training made it overly cautious — to the point of being unhelpful.

> *Running LLMs locally on an RTX 3050 is like giving a bicycle to two people: one rides it everywhere (even into walls), and the other insists it's actually a stationary bike and refuses to leave the garage.* 🚲

---

*Evaluation performed on April 7, 2026. Chat logs captured via Hermes Agent (Discord) running on LM Studio.*
