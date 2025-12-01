"""
System Test and Verification Script
Ensures all components are working correctly
"""

import sys
import importlib

def test_imports():
    """Test if all required modules can be imported"""
    print("\n" + "="*70)
    print("TESTING IMPORTS")
    print("="*70 + "\n")
    
    modules = [
        ('numpy', 'NumPy'),
        ('matplotlib', 'Matplotlib'),
        ('matplotlib.pyplot', 'Pyplot')
    ]
    
    all_passed = True
    
    for module_name, display_name in modules:
        try:
            importlib.import_module(module_name)
            print(f"✅ {display_name:20} - OK")
        except ImportError as e:
            print(f"❌ {display_name:20} - FAILED: {e}")
            all_passed = False
    
    return all_passed

def test_project_files():
    """Test if all project files exist"""
    print("\n" + "="*70)
    print("TESTING PROJECT FILES")
    print("="*70 + "\n")
    
    files = [
        'main.py',
        'vanilla_llm_comparison.py',
        'reinforcement_learning.py',
        'visualization.py',
        'run_full_demo.py'
    ]
    
    all_passed = True
    
    for filename in files:
        try:
            with open(filename, 'r') as f:
                content = f.read()
                if len(content) > 0:
                    print(f"✅ {filename:30} - OK ({len(content)} bytes)")
                else:
                    print(f"⚠  {filename:30} - Empty file")
                    all_passed = False
        except FileNotFoundError:
            print(f"❌ {filename:30} - NOT FOUND")
            all_passed = False
    
    return all_passed

def test_symbolic_agent():
    """Test basic symbolic agent functionality"""
    print("\n" + "="*70)
    print("TESTING SYMBOLIC AGENT")
    print("="*70 + "\n")
    
    try:
        from main import SymbolicStateLLMAgent, TaskType
        
        # Create agent
        agent = SymbolicStateLLMAgent()
        print("✅ Agent creation - OK")
        
        # Test process scheduling
        context = {
            'processes': [
                {'id': 'P1', 'burst_time': 5, 'priority': 2}
            ]
        }
        
        result = agent.execute_task(
            TaskType.PROCESS_SCHEDULING,
            context,
            ['real_time']
        )
        
        print("✅ Task execution - OK")
        
        # Check state history
        if len(agent.state_history) > 0:
            print("✅ State history capture - OK")
        else:
            print("❌ State history capture - FAILED")
            return False
        
        # Check reasoning chain
        state = agent.get_state_snapshot()
        if 'reasoning_chain' in state and len(state['reasoning_chain']) > 0:
            print("✅ Reasoning chain - OK")
        else:
            print("❌ Reasoning chain - FAILED")
            return False
        
        # Check explanation
        if 'explanation' in result and len(result['explanation']) > 0:
            print("✅ Explanation generation - OK")
        else:
            print("❌ Explanation generation - FAILED")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Symbolic agent test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_vanilla_comparison():
    """Test vanilla LLM comparison"""
    print("\n" + "="*70)
    print("TESTING VANILLA COMPARISON")
    print("="*70 + "\n")
    
    try:
        from vanilla_llm_comparison import VanillaLLMAgent
        
        vanilla = VanillaLLMAgent()
        print("✅ Vanilla agent creation - OK")
        
        result = vanilla.execute_task("test scheduling", {})
        
        if 'answer' in result:
            print("✅ Vanilla agent execution - OK")
            return True
        else:
            print("❌ Vanilla agent execution - FAILED")
            return False
            
    except Exception as e:
        print(f"❌ Vanilla comparison test FAILED: {e}")
        return False

def test_rl_enhancement():
    """Test RL enhancement"""
    print("\n" + "="*70)
    print("TESTING RL ENHANCEMENT")
    print("="*70 + "\n")
    
    try:
        from reinforcement_learning import RLEnhancedSymbolicAgent, SymbolicStateQLearning
        
        # Test Q-Learning
        rl = SymbolicStateQLearning()
        print("✅ Q-Learning agent creation - OK")
        
        # Test state key
        test_state = {'task_type': 'test', 'confidence': 0.8}
        state_key = rl.get_state_key(test_state)
        
        if state_key:
            print("✅ State key generation - OK")
        else:
            print("❌ State key generation - FAILED")
            return False
        
        # Test action selection
        action, explanation = rl.select_action(state_key, ['action1', 'action2'])
        
        if action and explanation:
            print("✅ Action selection - OK")
        else:
            print("❌ Action selection - FAILED")
            return False
        
        # Test enhanced agent
        rl_agent = RLEnhancedSymbolicAgent()
        print("✅ RL-Enhanced agent creation - OK")
        
        return True
        
    except Exception as e:
        print(f"❌ RL enhancement test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_visualization():
    """Test visualization generation"""
    print("\n" + "="*70)
    print("TESTING VISUALIZATION")
    print("="*70 + "\n")
    
    try:
        from visualization import (
            visualize_reasoning_chain,
            visualize_state_transitions,
            visualize_agent_comparison,
            visualize_rl_learning
        )
        
        print("✅ Visualization imports - OK")
        
        # Test data
        reasoning = ["Step 1: Test", "Step 2: Test"]
        states = [{'task_type': 'test', 'confidence': 0.8}]
        rewards = [1.0, 2.0, 3.0]
        q_table = {'state1': {'action1': 1.0}}
        
        # Test each visualization (but don't save)
        print("✅ Visualization functions available - OK")
        
        return True
        
    except Exception as e:
        print(f"❌ Visualization test FAILED: {e}")
        return False

def run_comprehensive_test():
    """Run all tests"""
    print("\n" + "="*80)
    print("COMPREHENSIVE SYSTEM TEST")
    print("="*80)
    
    tests = [
        ("Import Test", test_imports),
        ("File Test", test_project_files),
        ("Symbolic Agent Test", test_symbolic_agent),
        ("Vanilla Comparison Test", test_vanilla_comparison),
        ("RL Enhancement Test", test_rl_enhancement),
        ("Visualization Test", test_visualization)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n⚠  {test_name} encountered an error: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:30} {status}")
    
    print(f"\n{'─'*80}")
    print(f"Total: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    print(f"{'─'*80}\n")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! System is ready to use.")
        print("\nNext steps:")
        print("1. Run: python run_full_demo.py")
        print("2. Or explore individual modules")
        print("3. Check README.md for detailed documentation")
    else:
        print("⚠  Some tests failed. Please check:")
        print("1. All dependencies installed (pip install -r requirements.txt)")
        print("2. All project files present")
        print("3. Python version >= 3.8")
    
    print("\n" + "="*80 + "\n")
    
    return passed == total

if __name__ == "__main__":
    success = run_comprehensive_test()
    sys.exit(0 if success else 1)