"""
Visualization Module for Symbolic-State LLM Agent
Creates interactive visualizations of reasoning chains, state transitions, and comparisons
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np
from typing import List, Dict
import json

# ============================================================================
# REASONING CHAIN VISUALIZATION
# ============================================================================

def visualize_reasoning_chain(reasoning_steps: List[str], title: str = "Reasoning Chain"):
    """
    Visualize the step-by-step reasoning process
    """
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.axis('off')
    
    # Title
    ax.text(0.5, 0.95, title, ha='center', va='top', 
            fontsize=16, fontweight='bold', transform=ax.transAxes)
    
    num_steps = len(reasoning_steps)
    y_positions = np.linspace(0.85, 0.15, num_steps)
    
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, num_steps))
    
    for i, (step, y_pos) in enumerate(zip(reasoning_steps, y_positions)):
        # Step number circle
        circle = Circle((0.05, y_pos), 0.025, color=colors[i], 
                       transform=ax.transAxes, zorder=3)
        ax.add_patch(circle)
        
        ax.text(0.05, y_pos, str(i+1), ha='center', va='center',
               color='white', fontweight='bold', fontsize=10,
               transform=ax.transAxes, zorder=4)
        
        # Step description box
        bbox = FancyBboxPatch((0.1, y_pos-0.03), 0.85, 0.06,
                             boxstyle="round,pad=0.01", 
                             edgecolor=colors[i], facecolor='white',
                             linewidth=2, transform=ax.transAxes, zorder=2)
        ax.add_patch(bbox)
        
        # Step text
        step_text = step[:80] + "..." if len(step) > 80 else step
        ax.text(0.12, y_pos, step_text, ha='left', va='center',
               fontsize=9, transform=ax.transAxes, zorder=3)
        
        # Arrow to next step
        if i < num_steps - 1:
            arrow = FancyArrowPatch((0.05, y_pos-0.04), (0.05, y_positions[i+1]+0.04),
                                   arrowstyle='->', mutation_scale=20, 
                                   color='gray', linewidth=2,
                                   transform=ax.transAxes, zorder=1)
            ax.add_patch(arrow)
    
    plt.tight_layout()
    plt.savefig('reasoning_chain.png', dpi=300, bbox_inches='tight')
    print("✅ Reasoning chain visualization saved as 'reasoning_chain.png'")
    plt.close()

# ============================================================================
# STATE TRANSITION VISUALIZATION
# ============================================================================

def visualize_state_transitions(state_history: List[Dict]):
    """
    Visualize state transitions over time
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Extract data
    timestamps = [i for i in range(len(state_history))]
    confidences = [s['confidence'] * 100 for s in state_history]
    task_types = [s['task_type'] for s in state_history]
    
    # Plot 1: Confidence over states
    ax1.plot(timestamps, confidences, 'o-', linewidth=2, markersize=8, 
            color='#2E86AB', label='Confidence Level')
    ax1.axhline(y=70, color='green', linestyle='--', linewidth=1, 
               alpha=0.5, label='Threshold (70%)')
    ax1.fill_between(timestamps, confidences, alpha=0.3, color='#2E86AB')
    
    ax1.set_xlabel('State Transition', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Confidence (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Confidence Evolution Across States', 
                 fontsize=14, fontweight='bold', pad=20)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc='best', fontsize=10)
    ax1.set_ylim(0, 105)
    
    # Plot 2: Task type distribution
    task_counts = {}
    for task in task_types:
        task_counts[task] = task_counts.get(task, 0) + 1
    
    colors_tasks = ['#A23B72', '#F18F01', '#C73E1D', '#6A994E', '#2E86AB']
    ax2.bar(task_counts.keys(), task_counts.values(), color=colors_tasks[:len(task_counts)])
    ax2.set_xlabel('Task Type', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax2.set_title('Task Type Distribution', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(True, axis='y', alpha=0.3)
    
    # Rotate x labels for readability
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig('state_transitions.png', dpi=300, bbox_inches='tight')
    print("✅ State transitions visualization saved as 'state_transitions.png'")
    plt.close()

# ============================================================================
# COMPARISON VISUALIZATION
# ============================================================================

def visualize_agent_comparison():
    """
    Create comprehensive comparison visualization
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    
    # Metrics
    categories = ['Explainability', 'Debuggability', 'Transparency', 
                 'State Inspection', 'Reproducibility']
    vanilla_scores = [2, 1, 1, 0, 3]
    symbolic_scores = [9, 10, 10, 10, 10]
    
    x = np.arange(len(categories))
    width = 0.35
    
    # Plot 1: Capability Comparison
    bars1 = ax1.bar(x - width/2, vanilla_scores, width, label='Vanilla LLM',
                   color='#E63946', alpha=0.8)
    bars2 = ax1.bar(x + width/2, symbolic_scores, width, label='Symbolic-State LLM',
                   color='#06D6A0', alpha=0.8)
    
    ax1.set_ylabel('Score (0-10)', fontsize=12, fontweight='bold')
    ax1.set_title('Capability Comparison', fontsize=14, fontweight='bold', pad=15)
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, rotation=45, ha='right')
    ax1.legend(loc='upper left', fontsize=10)
    ax1.grid(True, axis='y', alpha=0.3)
    ax1.set_ylim(0, 11)
    
    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontsize=9)
    
    # Plot 2: Cost Comparison
    costs = ['Vanilla LLM\n(API Cost)', 'Symbolic-State\n(No Cost)']
    cost_values = [0.002, 0.0]
    colors_cost = ['#E63946', '#06D6A0']
    
    bars = ax2.bar(costs, cost_values, color=colors_cost, alpha=0.8)
    ax2.set_ylabel('Cost per Call ($)', fontsize=12, fontweight='bold')
    ax2.set_title('Cost Efficiency', fontsize=14, fontweight='bold', pad=15)
    ax2.grid(True, axis='y', alpha=0.3)
    
    for bar, value in zip(bars, cost_values):
        if value > 0:
            ax2.text(bar.get_x() + bar.get_width()/2., value,
                    f'${value:.4f}', ha='center', va='bottom', fontsize=10)
        else:
            ax2.text(bar.get_x() + bar.get_width()/2., 0.0001,
                    'FREE!', ha='center', va='bottom', fontsize=11, 
                    fontweight='bold', color='green')
    
    # Plot 3: Feature Availability
    features = ['Reasoning\nTrace', 'State\nInspection', 'Debug\nMode', 
               'Audit\nLog', 'Offline\nMode']
    vanilla_available = [0, 0, 0, 0, 0]
    symbolic_available = [1, 1, 1, 1, 1]
    
    x_feat = np.arange(len(features))
    bars1 = ax3.bar(x_feat - width/2, vanilla_available, width, 
                   label='Vanilla', color='#E63946', alpha=0.8)
    bars2 = ax3.bar(x_feat + width/2, symbolic_available, width,
                   label='Symbolic', color='#06D6A0', alpha=0.8)
    
    ax3.set_ylabel('Available (1) / Not Available (0)', fontsize=11, fontweight='bold')
    ax3.set_title('Feature Availability', fontsize=14, fontweight='bold', pad=15)
    ax3.set_xticks(x_feat)
    ax3.set_xticklabels(features)
    ax3.legend(loc='upper right', fontsize=10)
    ax3.set_ylim(0, 1.2)
    ax3.grid(True, axis='y', alpha=0.3)
    
    # Plot 4: Summary Score
    summary_metrics = ['Overall\nScore']
    vanilla_total = sum(vanilla_scores) / len(vanilla_scores)
    symbolic_total = sum(symbolic_scores) / len(symbolic_scores)
    
    bars = ax4.bar(['Vanilla LLM', 'Symbolic-State LLM'], 
                  [vanilla_total, symbolic_total],
                  color=['#E63946', '#06D6A0'], alpha=0.8, width=0.6)
    
    ax4.set_ylabel('Average Score (0-10)', fontsize=12, fontweight='bold')
    ax4.set_title('Overall Performance', fontsize=14, fontweight='bold', pad=15)
    ax4.set_ylim(0, 11)
    ax4.grid(True, axis='y', alpha=0.3)
    
    for bar, value in zip(bars, [vanilla_total, symbolic_total]):
        ax4.text(bar.get_x() + bar.get_width()/2., value,
                f'{value:.1f}/10', ha='center', va='bottom', 
                fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('agent_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ Agent comparison visualization saved as 'agent_comparison.png'")
    plt.close()

# ============================================================================
# Q-LEARNING VISUALIZATION
# ============================================================================

def visualize_rl_learning(episode_rewards: List[float], q_table: Dict):
    """
    Visualize reinforcement learning progress
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Plot 1: Learning Curve
    episodes = list(range(1, len(episode_rewards) + 1))
    ax1.plot(episodes, episode_rewards, 'o-', linewidth=2, markersize=6,
            color='#F18F01', label='Episode Reward')
    
    # Moving average
    if len(episode_rewards) >= 3:
        window = min(3, len(episode_rewards))
        moving_avg = np.convolve(episode_rewards, np.ones(window)/window, mode='valid')
        ax1.plot(range(window, len(episode_rewards) + 1), moving_avg, 
                '--', linewidth=2, color='#C73E1D', label=f'{window}-Episode Moving Avg')
    
    ax1.set_xlabel('Episode', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Total Reward', fontsize=12, fontweight='bold')
    ax1.set_title('Reinforcement Learning Progress', 
                 fontsize=14, fontweight='bold', pad=15)
    ax1.legend(loc='best', fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Q-Value Heatmap
    if q_table:
        states = list(q_table.keys())[:10]  # Limit to first 10 states
        actions = set()
        for state_actions in q_table.values():
            actions.update(state_actions.keys())
        actions = sorted(list(actions))
        
        if states and actions:
            q_matrix = np.zeros((len(states), len(actions)))
            for i, state in enumerate(states):
                for j, action in enumerate(actions):
                    q_matrix[i, j] = q_table[state].get(action, 0)
            
            im = ax2.imshow(q_matrix, cmap='RdYlGn', aspect='auto')
            ax2.set_xticks(np.arange(len(actions)))
            ax2.set_yticks(np.arange(len(states)))
            ax2.set_xticklabels(actions, rotation=45, ha='right')
            ax2.set_yticklabels([s[:20] + '...' if len(s) > 20 else s for s in states])
            
            ax2.set_xlabel('Actions', fontsize=12, fontweight='bold')
            ax2.set_ylabel('States', fontsize=12, fontweight='bold')
            ax2.set_title('Q-Value Heatmap', fontsize=14, fontweight='bold', pad=15)
            
            # Add colorbar
            cbar = plt.colorbar(im, ax=ax2)
            cbar.set_label('Q-Value', fontsize=10, fontweight='bold')
            
            # Add text annotations
            for i in range(len(states)):
                for j in range(len(actions)):
                    text = ax2.text(j, i, f'{q_matrix[i, j]:.2f}',
                                   ha="center", va="center", color="black", fontsize=8)
    
    plt.tight_layout()
    plt.savefig('rl_learning.png', dpi=300, bbox_inches='tight')
    print("✅ RL learning visualization saved as 'rl_learning.png'")
    plt.close()

# ============================================================================
# MAIN VISUALIZATION RUNNER
# ============================================================================

def create_all_visualizations():
    """
    Generate all visualizations for the project
    """
    print("\n" + "="*70)
    print("🎨 GENERATING VISUALIZATIONS")
    print("="*70 + "\n")
    
    # Sample data for demonstrations
    reasoning_steps = [
        "Step 1: Analyzing process scheduling requirements",
        "Step 2: Found 4 processes to schedule",
        "Step 3: Real-time constraint detected → Priority Scheduling recommended",
        "Step 4: Applying Priority algorithm",
        "Step 5: Successfully scheduled all processes"
    ]
    
    state_history = [
        {'task_type': 'process_scheduling', 'confidence': 0.85},
        {'task_type': 'memory_allocation', 'confidence': 0.92},
        {'task_type': 'process_scheduling', 'confidence': 0.78},
        {'task_type': 'deadlock_detection', 'confidence': 0.88},
        {'task_type': 'disk_scheduling', 'confidence': 0.91}
    ]
    
    episode_rewards = [5.2, 7.1, 8.5, 9.2, 10.5, 11.8, 12.3, 13.1, 13.9, 14.5]
    
    q_table = {
        'process_scheduling_2_0.85': {'schedule': 12.3, 'analyze': 8.5, 'optimize': 10.2},
        'memory_allocation_1_0.92': {'allocate': 13.1, 'analyze': 7.8, 'optimize': 9.5},
        'deadlock_detection_1_0.88': {'detect_deadlock': 11.9, 'analyze': 8.2}
    }
    
    print("📊 Creating reasoning chain visualization...")
    visualize_reasoning_chain(reasoning_steps)
    
    print("📊 Creating state transitions visualization...")
    visualize_state_transitions(state_history)
    
    print("📊 Creating agent comparison visualization...")
    visualize_agent_comparison()
    
    print("📊 Creating RL learning visualization...")
    visualize_rl_learning(episode_rewards, q_table)
    
    print("\n" + "="*70)
    print("✅ ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
    print("="*70)
    print("\nGenerated files:")
    print("  1. reasoning_chain.png")
    print("  2. state_transitions.png")
    print("  3. agent_comparison.png")
    print("  4. rl_learning.png")
    print("\n" + "="*70 + "\n")

if __name__== "__main__":
    create_all_visualizations()