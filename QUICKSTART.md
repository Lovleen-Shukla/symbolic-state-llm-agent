# 🚀 Quick Start Guide

## Installation (2 minutes)

bash
# 1. Install Python dependencies
pip install numpy matplotlib

# 2. Run the complete demo
python run_full_demo.py


That's it! No API keys, no configuration needed.

---

## Quick Tests (30 seconds each)

### Test 1: Basic Agent
bash
python main.py


### Test 2: Comparison
bash
python vanilla_llm_comparison.py


### Test 3: RL Learning
bash
python reinforcement_learning.py


### Test 4: Visualizations
bash
python visualization.py


---

## Understanding the Output

### Console Output Example

🤖 SYMBOLIC-STATE LLM AGENT - Task Execution
======================================================================

📋 Task Type: process_scheduling
🔧 Constraints: real_time

🧠 REASONING PROCESS:
   Step 1: Analyzing process scheduling requirements
   Step 2: Found 4 processes to schedule
   Step 3: Real-time constraint detected → Priority Scheduling recommended
   ✓ Explanation included!

📊 RESULT:
   Action: schedule
   Confidence: 90.0%
   ✓ High confidence!


### Files Generated
- *.json - Detailed logs (can inspect in any text editor)
- *.png - Visualizations (open with any image viewer)

---

## Key Features Demo

### 1. Explainability ✨
Every decision includes WHY it was made:
python
result['explanation']  # Full reasoning chain


### 2. Debuggability 🐛
Inspect any state at any time:
python
agent.get_state_snapshot()  # Current state
agent.debug_trace()  # Full history


### 3. Learning 📈
Transparent reinforcement learning:
python
rl_agent.rl_agent.q_table  # See Q-values
rl_agent.rl_agent.learning_history  # See updates


---

## Common Use Cases

### For Students
"Show me how scheduling algorithms work step-by-step"
→ Run main.py and follow the reasoning chains

### For Researchers
"I need explainable AI for my paper"
→ Use the symbolic state approach as a foundation

### For Developers
"I need debuggable AI for production"
→ Copy the symbolic state pattern to your project

---

## Troubleshooting

*Issue*: Import errors
*Solution*: pip install numpy matplotlib

*Issue*: No visualizations
*Solution*: Ensure matplotlib is installed

*Issue*: Want more examples
*Solution*: Modify the context dicts in main.py

---

## Next Steps

1. ✅ Run python run_full_demo.py first
2. 📖 Read README.md for details
3. 🔧 Modify parameters in code
4. 🎨 Create your own OS tasks
5. 🚀 Extend with new features

---

## Key Advantages (Remember These!)

✅ *Free* - No API costs  
✅ *Offline* - Works without internet  
✅ *Transparent* - See all reasoning  
✅ *Debuggable* - Inspect any state  
✅ *Educational* - Perfect for learning  

---

Total setup time: < 5 minutes  
Total understanding: Priceless 😊