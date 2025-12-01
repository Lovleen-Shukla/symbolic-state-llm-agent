"""
Reinforcement Learning Enhancement for Symbolic-State LLM Agent
Implements Q-Learning to optimize action selection while maintaining explainability
"""

import json
import random
import numpy as np
from collections import defaultdict
from typing import Dict, List, Tuple
from main import SymbolicStateLLMAgent, TaskType, AgentAction

# ============================================================================
# Q-LEARNING FOR SYMBOLIC STATES
# ============================================================================

class SymbolicStateQLearning:
    """
    Q-Learning agent that learns optimal actions for different symbolic states
    Maintains full explainability while learning from experience
    """
    
    def __init__(self, learning_rate=0.1, discount_factor=0.9, epsilon=0.2):
        self.q_table = defaultdict(lambda: defaultdict(float))
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.epsilon = epsilon  # exploration rate
        self.episode_rewards = []
        self.learning_history = []
        
    def get_state_key(self, state_dict: Dict) -> str:
        """Convert symbolic state to hashable key"""
        key_parts = [
            state_dict['task_type'],
            str(len(state_dict.get('constraints', []))),
            str(state_dict.get('confidence', 0))
        ]
        return '_'.join(key_parts)
    
    def select_action(self, state_key: str, available_actions: List[str]) -> str:
        """
        Epsilon-greedy action selection with full explainability
        """
        explanation = []
        
        if random.random() < self.epsilon:
            action = random.choice(available_actions)
            explanation.append(f"🎲 Exploration: Randomly selected '{action}' (ε={self.epsilon})")
        else:
            q_values = {a: self.q_table[state_key][a] for a in available_actions}
            action = max(q_values, key=q_values.get)
            explanation.append(f"🎯 Exploitation: Selected '{action}' with Q-value={q_values[action]:.3f}")
        
        self.learning_history.append({
            'state': state_key,
            'action': action,
            'q_values': dict(self.q_table[state_key]),
            'explanation': explanation[0]
        })
        
        return action, explanation[0]
    
    def update_q_value(self, state_key: str, action: str, reward: float, 
                      next_state_key: str, available_next_actions: List[str]) -> Dict:
        """
        Q-Learning update with full transparency
        """
        old_q = self.q_table[state_key][action]
        
        # Get max Q-value for next state
        if available_next_actions:
            max_next_q = max([self.q_table[next_state_key][a] for a in available_next_actions])
        else:
            max_next_q = 0
        
        # Q-Learning update formula
        new_q = old_q + self.learning_rate * (reward + self.discount_factor * max_next_q - old_q)
        self.q_table[state_key][action] = new_q
        
        update_info = {
            'state': state_key,
            'action': action,
            'old_q': old_q,
            'new_q': new_q,
            'reward': reward,
            'delta': new_q - old_q,
            'formula': f'Q({state_key}, {action}) = {old_q:.3f} + {self.learning_rate} * ({reward} + {self.discount_factor} * {max_next_q:.3f} - {old_q:.3f}) = {new_q:.3f}'
        }
        
        return update_info
    
    def calculate_reward(self, state_dict: Dict, action_result: Dict) -> float:
        """
        Calculate reward based on symbolic state and action outcome
        Transparent reward function
        """
        reward = 0.0
        reward_breakdown = []
        
        # Base reward on confidence
        confidence = state_dict.get('confidence', 0)
        conf_reward = confidence * 10
        reward += conf_reward
        reward_breakdown.append(f"Confidence reward: {conf_reward:.2f}")
        
        # Reward for successful action
        if action_result.get('success', False):
            success_reward = 5.0
            reward += success_reward
            reward_breakdown.append(f"Success bonus: {success_reward:.2f}")
        
        # Penalty for low confidence
        if confidence < 0.5:
            penalty = -2.0
            reward += penalty
            reward_breakdown.append(f"Low confidence penalty: {penalty:.2f}")
        
        # Reward for efficient algorithms
        algo = state_dict.get('memory_state', {}).get('working_memory', {}).get('algorithm', '')
        if algo in ['Best_Fit', 'SJF', 'SSTF']:
            efficiency_reward = 3.0
            reward += efficiency_reward
            reward_breakdown.append(f"Efficient algorithm bonus: {efficiency_reward:.2f}")
        
        return reward, reward_breakdown
    
    def get_learning_summary(self) -> Dict:
        """Get comprehensive learning statistics"""
        return {
            'total_states': len(self.q_table),
            'total_updates': len(self.learning_history),
            'average_reward': np.mean(self.episode_rewards) if self.episode_rewards else 0,
            'exploration_rate': self.epsilon,
            'q_table_size': sum(len(actions) for actions in self.q_table.values())
        }

# ============================================================================
# ENHANCED SYMBOLIC AGENT WITH RL
# ============================================================================

class RLEnhancedSymbolicAgent(SymbolicStateLLMAgent):
    """
    Symbolic-State Agent enhanced with Reinforcement Learning
    Combines explainability with learning capability
    """
    

    def __init__(self):
        super().__init__() # Call parent's __init__
        self.rl_agent = SymbolicStateQLearning()
        self.training_mode = True
        
    def execute_with_learning(self, task_type: TaskType, context: Dict, 
                             constraints: List[str]) -> Dict:
        """
        Execute task with RL-guided action selection
        Maintains full explainability
        """
        print(f"\n{'='*70}")
        print(f"🤖 RL-ENHANCED SYMBOLIC AGENT")
        print(f"{'='*70}\n")
        
        # Get initial symbolic state
        state = self.create_initial_state(task_type, context, constraints)
        state = self.reason_about_task(state)
        
        state_key = self.rl_agent.get_state_key(state.to_dict())
        
        # Get available actions based on task type
        available_actions = self._get_available_actions(task_type)
        
        # RL-guided action selection
        if self.training_mode:
            action_name, explanation = self.rl_agent.select_action(state_key, available_actions)
            print(f"🧠 RL Decision: {explanation}")
        else:
            action_name = state.current_action.value if state.current_action else available_actions[0]
        
        # Execute action
        result = {
            'state': state.to_dict(),
            'action': action_name,
            'success': state.confidence > 0.7
        }
        
        # Calculate reward
        reward, reward_breakdown = self.rl_agent.calculate_reward(state.to_dict(), result)
        
        print(f"\n💰 Reward Calculation:")
        for item in reward_breakdown:
            print(f"   {item}")
        print(f"   Total Reward: {reward:.2f}")
        
        # Update Q-values if in training mode
        if self.training_mode:
            next_state_key = state_key  # Simplified for demo
            update_info = self.rl_agent.update_q_value(
                state_key, action_name, reward, next_state_key, available_actions
            )
            
            print(f"\n📊 Q-Learning Update:")
            print(f"   Old Q-value: {update_info['old_q']:.3f}")
            print(f"   New Q-value: {update_info['new_q']:.3f}")
            print(f"   Change: {update_info['delta']:+.3f}")
            print(f"\n   Formula: {update_info['formula']}")
        
        self.rl_agent.episode_rewards.append(reward)
        
        return result
    
    def _get_available_actions(self, task_type: TaskType) -> List[str]:
        """Get valid actions for task type"""
        action_map = {
            TaskType.PROCESS_SCHEDULING: ['schedule', 'analyze', 'optimize'],
            TaskType.MEMORY_ALLOCATION: ['allocate', 'analyze', 'optimize'],
            TaskType.DEADLOCK_DETECTION: ['detect_deadlock', 'analyze'],
            TaskType.DISK_SCHEDULING: ['optimize', 'schedule']
        }
        return action_map.get(task_type, ['analyze'])
    
    def train_episodes(self, num_episodes: int = 10):
        """
        Training loop with full transparency
        """
        print(f"\n{'='*70}")
        print(f"🎓 TRAINING REINFORCEMENT LEARNING AGENT")
        print(f"{'='*70}\n")
        
        training_scenarios = [
            (TaskType.PROCESS_SCHEDULING, 
             {'processes': [{'id': f'P{i}', 'burst_time': random.randint(1, 10)} for i in range(3)]},
             ['real_time']),
            (TaskType.MEMORY_ALLOCATION,
             {'memory_blocks': [{'id': i, 'size': random.randint(100, 500)} for i in range(4)],
              'request_size': random.randint(50, 300)},
             ['minimize_fragmentation']),
            (TaskType.DEADLOCK_DETECTION,
             {'processes': [{'id': f'P{i}', 'status': random.choice(['waiting', 'running'])} for i in range(3)]},
             ['detect_circular_wait'])
        ]
        
        for episode in range(num_episodes):
            print(f"\n{'─'*70}")
            print(f"Episode {episode + 1}/{num_episodes}")
            print(f"{'─'*70}")
            
            # Random scenario
            task_type, context, constraints = random.choice(training_scenarios)
            
            # Execute with learning
            result = self.execute_with_learning(task_type, context, constraints)
            
            print(f"\n✓ Episode {episode + 1} completed")
        
        # Training summary
        self._print_training_summary()
    
    def _print_training_summary(self):
        """Print comprehensive training summary"""
        summary = self.rl_agent.get_learning_summary()
        
        print(f"\n{'='*70}")
        print(f"📈 TRAINING SUMMARY")
        print(f"{'='*70}\n")
        
        print(f"States Explored: {summary['total_states']}")
        print(f"Total Updates: {summary['total_updates']}")
        print(f"Average Reward: {summary['average_reward']:.2f}")
        print(f"Q-Table Size: {summary['q_table_size']} entries")
        print(f"Exploration Rate: {summary['exploration_rate']*100:.1f}%")
        
        print(f"\n📊 Learned Q-Values:")
        for state_key, actions in list(self.rl_agent.q_table.items())[:5]:
            print(f"\n  State: {state_key}")
            for action, q_value in actions.items():
                print(f"    {action}: {q_value:.3f}")
        
        print(f"\n{'='*70}\n")
    
    def export_learning_data(self, filename: str = "rl_learning_data.json"):
        """Export RL data for analysis"""
        data = {
            'q_table': {k: dict(v) for k, v in self.rl_agent.q_table.items()},
            'learning_history': self.rl_agent.learning_history,
            'episode_rewards': self.rl_agent.episode_rewards,
            'summary': self.rl_agent.get_learning_summary()
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Learning data exported to {filename}")

# ============================================================================
# DEMONSTRATION
# ============================================================================

def demo_rl_enhancement():
    """Demonstrate RL-enhanced agent"""
    
    print("\n" + "="*80)
    print("REINFORCEMENT LEARNING ENHANCED SYMBOLIC-STATE AGENT")
    print("="*80)
    print("\nCombines the explainability of symbolic states with the")
    print("learning capability of reinforcement learning!\n")
    
    # Create RL-enhanced agent
    agent = RLEnhancedSymbolicAgent()
    
    # Training phase
    agent.train_episodes(num_episodes=5)
    
    # Switch to exploitation mode
    print(f"\n{'='*70}")
    print("🎯 SWITCHING TO EXPLOITATION MODE")
    print(f"{'='*70}\n")
    
    agent.training_mode = False
    agent.rl_agent.epsilon = 0.0  # Pure exploitation
    
    # Test learned policy
    result = agent.execute_with_learning(
        TaskType.PROCESS_SCHEDULING,
        {'processes': [{'id': f'P{i}', 'burst_time': i*2} for i in range(3)]},
        ['real_time']
    )
    
    # Export learning data
    agent.export_learning_data()
    
    print("\n" + "="*80)
    print("✅ RL Enhancement Demonstration Completed!")
    print("="*80)
    print("\nKey Insights:")
    print("• The agent learns from experience while maintaining explainability")
    print("• Every Q-value update is transparent and auditable")
    print("• Reward calculations are fully visible")
    print("• You can inspect the Q-table at any time")
    print("• This combines the best of both worlds: learning + explainability")
    print("="*80 + "\n")

if __name__ == "__main__":
    demo_rl_enhancement()