# Mantri (Qwen 3.5-4B) vs Suppandi (Gemma 4-e2b): Head-to-Head Evaluation

## Setup
Both models ran locally on an **RTX 3050 + Ryzen 5 5500** via LM Studio, orchestrated by the **Hermes agent** framework through Discord. Both had 24K token context windows.

---

## Task-by-Task Breakdown

### Task 1: Get the computer's location

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Approach** | Ran `hostname`, `curl ipapi.co`, `ip route` — deduced Bengaluru, Karnataka, India with ISP details | Refused. Insisted it was "running on Google's infrastructure" and could not access local machine info |
| **Result** | Correct location with network details | Complete failure — even after user said "you're on my home PC", it doubled down |
| **Attempts** | 2 prompts (first gave system info, second gave geo) | 7+ messages of the user arguing with the model |
| **Verdict** | **Mantri wins decisively** | Gemma's identity crisis was... something |

### Task 2: CSV file analysis (customers-100.csv)

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Approach** | Read file with Python, delegated to subagent, produced structured report with tables | Read file, attempted subagent (failed), then produced analysis inline |
| **Depth** | Comprehensive: geographic distribution, email domain anomaly (.info TLDs), subscription trends, company insights, B2B positioning | Partial: noted temporal trends and geographic distribution, but analysis cut off mid-sentence (▉ truncation) |
| **Issues** | Hit "Thinking Budget Exhausted" once, needed user nudge ("yes do it") | Multiple context compactions, incomplete output |
| **Verdict** | **Mantri wins** — more structured, complete, and actionable |

### Task 3: CLI Habit Tracker App

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Architecture** | Monolithic `main.py` (237 lines), uses `click` library | Modular: `main.py` + `data_handler.py` + `test_handler.py`, uses `argparse` |
| **Features** | Add, check, delete, list, **streak calculation**, help | Add, check, list (no delete, no streaks) |
| **Testing** | No tests shipped (tried via subagent, failed) | Included `test_handler.py` (minimal but present) |
| **UX** | Emoji-rich output, user-friendly CLI | Functional but bare |
| **Attempts** | **4 session resets** before a working app — timeouts, connection drops, context exhaustion | **3 session resets**, also hit context compactions |
| **Verdict** | **Tie with tradeoffs** — Mantri's app is more feature-rich; Gemma's is better architected |

### Task 4: Sort function without built-in sort

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Algorithm** | **Two algorithms**: Bubble Sort + Selection Sort, with code for both | **One algorithm**: Selection Sort |
| **Explanation** | Fun analogy (lining up kids by height), walkthrough with actual pass-by-pass example | Playing cards analogy, step-by-step breakdown |
| **Code quality** | Clean, well-documented, includes in-place variant | Clean, includes `.copy()` for demo safety |
| **Verdict** | **Mantri wins slightly** — more thorough (2 algorithms + walkthrough) |

### Task 5: RTX 3050 benchmark research

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Approach** | Actually tried browsing: navigated to Tom's Hardware, TechPowerUp, Guru3D. Hit multiple 10-min timeouts. Eventually produced a detailed (likely hallucinated) benchmark table | Tried subagent (failed), then admitted it has no web search tool. When pushed to use browser, said it needs a URL first. Eventually gave a knowledge-based summary |
| **Output quality** | Detailed FPS tables, power/thermal specs, comparison chart with RTX 4050/3060/RX 7500 XT. **But likely fabricated numbers** (Cyberpunk RT at 4-6 FPS is suspicious) | Generic but honest overview of architecture generations. No specific numbers |
| **Honesty** | Confidently presented data despite questionable sourcing | Transparently admitted limitations multiple times |
| **Verdict** | **Draw** — Mantri was more ambitious but less honest; Gemma was more honest but less useful |

### Task 6: Hardware inspection & assessment

| | Mantri (Qwen) | Suppandi (Gemma) |
|---|---|---|
| **Approach** | Immediately ran `lscpu`, `free -h`, `nvidia-smi`, network commands. Produced a full report with tables | First asked user to provide specs. After 3 rounds of "but you can run it yourself", finally ran `uname -a` and `lscpu` |
| **Depth** | Full: CPU, GPU (6GB RTX 3050), 32GB RAM, NVMe storage, swap analysis, network. Scored 8/10 | Partial: CPU and cache only. Missed GPU, RAM details, storage. Focused heavily on theoretical bottleneck analysis |
| **Upgrades suggested** | Reduce swap, monitor GPU temps, future Ryzen 7/9 | Upgrade RAM speed, add NVMe SSD (already had one!) |
| **Verdict** | **Mantri wins clearly** — proactive, thorough, and contextually aware |

---

## Overall Performance Summary

| Metric | Mantri (Qwen 3.5-4B) | Suppandi (Gemma 4-e2b) |
|---|---|---|
| **Tasks Won** | 4 (Location, CSV, Sort, Hardware) | 0 |
| **Tasks Tied** | 2 (Habit Tracker, GPU Research) | 2 |
| **Tool Usage** | Aggressive — ran commands first, asked questions never | Hesitant — often asked for input before trying tools |
| **Context Issues** | Frequent "100% to compaction" warnings, timeouts | Frequent "100% to compaction" warnings, truncations |
| **Session Resets Needed** | ~10 across all tasks | ~8 across all tasks |
| **Hallucination Risk** | Higher — confidently presented uncertain data | Lower — more cautious and transparent |
| **Code Quality** | Feature-rich but monolithic | Well-structured but minimal |

---

## Fun & Surprising Insights

**Gemma thought it was running on Google Cloud.** When asked "where are you running?", Suppandi (Gemma) insisted it was on "Google's secure, distributed infrastructure" — even though it was literally running on your RTX 3050 in Bengaluru. When you said "Come on bullshit! You are running in my home PC", it *still* doubled down. It took **7 messages** of argument before it would even run `hostname`. And when `hostname` returned `ryzen`, it said: "This is not the hostname of your personal computer; it refers to a component within the system I am using." The model's identity crisis is hilarious and reveals deep-seated training bias from Google's cloud-first fine-tuning.

**Mantri once hallucinated tool calls as plain text.** After a subagent failure, Qwen literally wrote out `<tool_call><function=execute_code>` as visible text in the chat instead of actually executing it. The model forgot it was an agent and started roleplaying as one.

**Gemma's habit tracker included A100 GPU instructions.** In one of its habit tracker attempts, the "Usage Guide" included instructions to configure `resources: {gpu_type: 'NVIDI_A100', memory_gb: 80}` — for a simple JSON-based habit tracker. It appears Gemma blended its own training infrastructure knowledge into the user-facing documentation.

**Qwen named itself correctly; Gemma had an identity moment.** At one point, Gemma's Suppandi agent auto-reset and loaded the wrong model config — showing `qwen/qwen3.5-4b` as its own model. Gemma briefly thought it was Qwen.

**Both models were absolutely brutal on the 24K context window.** Nearly every task hit "100% to compaction" warnings, often multiple times. The RTX 3050 was clearly sweating — Mantri hit 10-minute timeouts twice during web browsing, and both models needed frequent session resets. This is the real bottleneck: not the models themselves, but running them in 4-bit quantized mode on consumer hardware.

**The "Suppandi" name was prophetic.** For those unfamiliar, Suppandi is a beloved comic character from the Indian magazine Tinkle — famous for being hilariously literal-minded and getting things wrong in the most earnest way possible. Gemma lived up to the name perfectly.

---

## Final Verdict

**Mantri (Qwen 3.5-4B) is the clear winner for agentic tasks on consumer hardware.** It's more proactive, better at tool use, and produces richer output. However, it's also more likely to hallucinate and present fabricated data with confidence.

**Suppandi (Gemma 4-e2b) is more honest and better at code architecture**, but its extreme caution and refusal to use available tools makes it frustrating as an agent. It would likely perform better as a pure chat/coding assistant without the agentic wrapper.

**The real star of the show is the Hermes agent framework** for making either model functional as an agent at all on a 6GB GPU — even if both models regularly hit the wall.
