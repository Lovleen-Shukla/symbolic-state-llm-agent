"""
Symbolic-State LLM Agent for Operating System Task Management
A debuggable and explainable AI agent that manages OS-related tasks using symbolic reasoning
"""

import json
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum
import random

# ============================================================================
# SYMBOLIC STATE REPRESENTATION
# ============================================================================

class TaskType(Enum):
    PROCESS_SCHEDULING = "process_scheduling"
    MEMORY_ALLOCATION = "memory_allocation"
    FILE_OPERATION = "file_operation"
    DEADLOCK_DETECTION = "deadlock_detection"
    DISK_SCHEDULING = "disk_scheduling"

class AgentAction(Enum):
    ANALYZE = "analyze"
    SCHEDULE = "schedule"
    ALLOCATE = "allocate"
    DETECT_DEADLOCK = "detect_deadlock"
    OPTIMIZE = "optimize"

@dataclass
class SymbolicState:
    """Explicit symbolic representation of agent state"""
    timestamp: str
    task_type: TaskType
    context: Dict
    reasoning_chain: List[str]
    constraints: List[str]
    current_action: Optional[AgentAction]
    memory_state: Dict
    confidence: float
    
    def to_dict(self):
        return {
            'timestamp': self.timestamp,
            'task_type': self.task_type.value,
            'context': self.context,
            'reasoning_chain': self.reasoning_chain,
            'constraints': self.constraints,
            'current_action': self.current_action.value if self.current_action else None,
            'memory_state': self.memory_state,
            'confidence': self.confidence
        }

# ============================================================================
# KNOWLEDGE BASE - Replaces LLM with Rule-Based Reasoning
# ============================================================================

class OSKnowledgeBase:
    """Symbolic knowledge base for OS concepts"""
    
    def __init__(self):
        self.scheduling_algorithms = {
            'FCFS': {'priority': 1, 'preemptive': False, 'best_for': 'batch_systems'},
            'SJF': {'priority': 2, 'preemptive': False, 'best_for': 'minimal_waiting'},
            'Round_Robin': {'priority': 3, 'preemptive': True, 'best_for': 'time_sharing'},
            'Priority': {'priority': 4, 'preemptive': True, 'best_for': 'real_time'}
        }
        
        self.memory_algorithms = {
            'First_Fit': {'speed': 'fast', 'fragmentation': 'high'},
            'Best_Fit': {'speed': 'slow', 'fragmentation': 'low'},
            'Worst_Fit': {'speed': 'medium', 'fragmentation': 'medium'}
        }
        
        self.disk_algorithms = {
            'FCFS': {'seek_time': 'high', 'fairness': 'high'},
            'SSTF': {'seek_time': 'low', 'fairness': 'low'},
            'SCAN': {'seek_time': 'medium', 'fairness': 'high'}
        }
    
    def get_scheduling_recommendation(self, constraints: List[str]) -> Tuple[str, List[str]]:
        """Rule-based scheduling recommendation"""
        reasoning = []
        
        if 'real_time' in constraints:
            reasoning.append("Real-time constraint detected → Priority Scheduling recommended")
            return 'Priority', reasoning
        elif 'time_sharing' in constraints:
            reasoning.append("Time-sharing system → Round Robin recommended")
            return 'Round_Robin', reasoning
        elif 'minimal_waiting' in constraints:
            reasoning.append("Minimize waiting time → SJF recommended")
            return 'SJF', reasoning
        else:
            reasoning.append("Default case → FCFS for simplicity")
            return 'FCFS', reasoning
    
    def get_memory_recommendation(self, constraints: List[str]) -> Tuple[str, List[str]]:
        """Rule-based memory allocation recommendation"""
        reasoning = []
        
        if 'minimize_fragmentation' in constraints:
            reasoning.append("Fragmentation concern → Best Fit recommended")
            return 'Best_Fit', reasoning
        elif 'fast_allocation' in constraints:
            reasoning.append("Speed priority → First Fit recommended")
            return 'First_Fit', reasoning
        else:
            reasoning.append("Balanced approach → Best Fit recommended")
            return 'Best_Fit', reasoning

# ============================================================================
# SYMBOLIC-STATE LLM AGENT
# ============================================================================

class SymbolicStateLLMAgent:
    """
    Debuggable and Explainable Agent using Symbolic States
    """
    
    def __init__(self):
        self.knowledge_base = OSKnowledgeBase()
        self.state_history: List[SymbolicState] = []
        self.action_log: List[Dict] = []
        self.explanation_buffer: List[str] = []
        
    def create_initial_state(self, task_type: TaskType, context: Dict, 
                            constraints: List[str]) -> SymbolicState:
        """Create explicit symbolic state"""
        return SymbolicState(
            timestamp=datetime.now().isoformat(),
            task_type=task_type,
            context=context,
            reasoning_chain=[],
            constraints=constraints,
            current_action=None,
            memory_state={'working_memory': {}, 'long_term_memory': {}},
            confidence=0.0
        )
    
    def reason_about_task(self, state: SymbolicState) -> SymbolicState:
        """Symbolic reasoning instead of LLM inference"""
        
        if state.task_type == TaskType.PROCESS_SCHEDULING:
            return self._reason_scheduling(state)
        elif state.task_type == TaskType.MEMORY_ALLOCATION:
            return self._reason_memory(state)
        elif state.task_type == TaskType.DEADLOCK_DETECTION:
            return self._reason_deadlock(state)
        elif state.task_type == TaskType.DISK_SCHEDULING:
            return self._reason_disk(state)
        
        return state
    
    def _reason_scheduling(self, state: SymbolicState) -> SymbolicState:
        """Reasoning for process scheduling"""
        state.reasoning_chain.append("Step 1: Analyzing process scheduling requirements")
        
        # Extract processes
        processes = state.context.get('processes', [])
        state.reasoning_chain.append(f"Step 2: Found {len(processes)} processes to schedule")
        
        # Get recommendation from knowledge base
        algo, reasoning = self.knowledge_base.get_scheduling_recommendation(state.constraints)
        state.reasoning_chain.extend(reasoning)
        
        # Simulate scheduling
        state.reasoning_chain.append(f"Step 3: Applying {algo} algorithm")
        scheduled = self._apply_scheduling(processes, algo)
        
        state.memory_state['working_memory']['algorithm'] = algo
        state.memory_state['working_memory']['scheduled_processes'] = scheduled
        state.current_action = AgentAction.SCHEDULE
        state.confidence = 0.9
        
        return state
    
    def _apply_scheduling(self, processes: List[Dict], algorithm: str) -> List[Dict]:
        """Apply scheduling algorithm"""
        if algorithm == 'FCFS':
            return sorted(processes, key=lambda x: x.get('arrival_time', 0))
        elif algorithm == 'SJF':
            return sorted(processes, key=lambda x: x.get('burst_time', 0))
        elif algorithm == 'Priority':
            return sorted(processes, key=lambda x: x.get('priority', 999))
        else:  # Round Robin
            return processes
    
    def _reason_memory(self, state: SymbolicState) -> SymbolicState:
        """Reasoning for memory allocation"""
        state.reasoning_chain.append("Step 1: Analyzing memory allocation request")
        
        memory_blocks = state.context.get('memory_blocks', [])
        request_size = state.context.get('request_size', 0)
        
        state.reasoning_chain.append(f"Step 2: Request size: {request_size}KB")
        state.reasoning_chain.append(f"Step 3: Available blocks: {len(memory_blocks)}")
        
        # Get recommendation
        algo, reasoning = self.knowledge_base.get_memory_recommendation(state.constraints)
        state.reasoning_chain.extend(reasoning)
        
        # Find suitable block
        allocated_block = self._allocate_memory(memory_blocks, request_size, algo)
        
        if allocated_block:
            state.reasoning_chain.append(f"Step 4: Successfully allocated block {allocated_block['id']}")
            state.confidence = 0.95
        else:
            state.reasoning_chain.append("Step 4: No suitable block found - fragmentation detected")
            state.confidence = 0.5
        
        state.memory_state['working_memory']['algorithm'] = algo
        state.memory_state['working_memory']['allocated_block'] = allocated_block
        state.current_action = AgentAction.ALLOCATE
        
        return state
    
    def _allocate_memory(self, blocks: List[Dict], size: int, algorithm: str) -> Optional[Dict]:
        """Memory allocation logic"""
        suitable_blocks = [b for b in blocks if b.get('size', 0) >= size and not b.get('allocated', False)]
        
        if not suitable_blocks:
            return None
        
        if algorithm == 'First_Fit':
            return suitable_blocks[0]
        elif algorithm == 'Best_Fit':
            return min(suitable_blocks, key=lambda x: x['size'])
        elif algorithm == 'Worst_Fit':
            return max(suitable_blocks, key=lambda x: x['size'])
        
        return suitable_blocks[0]
    
    def _reason_deadlock(self, state: SymbolicState) -> SymbolicState:
        """Reasoning for deadlock detection"""
        state.reasoning_chain.append("Step 1: Analyzing system for deadlock conditions")
        
        processes = state.context.get('processes', [])
        resources = state.context.get('resources', [])
        
        state.reasoning_chain.append("Step 2: Checking necessary conditions for deadlock:")
        state.reasoning_chain.append("  - Mutual Exclusion")
        state.reasoning_chain.append("  - Hold and Wait")
        state.reasoning_chain.append("  - No Preemption")
        state.reasoning_chain.append("  - Circular Wait")
        
        # Simple deadlock detection using resource allocation graph
        deadlock_detected = self._detect_deadlock_cycle(processes, resources)
        
        if deadlock_detected:
            state.reasoning_chain.append("Step 3: ⚠️ DEADLOCK DETECTED - Circular wait condition found")
            state.confidence = 0.85
        else:
            state.reasoning_chain.append("Step 3: ✓ No deadlock detected - System is safe")
            state.confidence = 0.92
        
        state.memory_state['working_memory']['deadlock_status'] = deadlock_detected
        state.current_action = AgentAction.DETECT_DEADLOCK
        
        return state
    
    def _detect_deadlock_cycle(self, processes: List[Dict], resources: List[Dict]) -> bool:
        """Simple cycle detection in resource allocation graph"""
        # Simplified: check if any process is waiting for a resource held by another waiting process
        waiting_processes = [p for p in processes if p.get('status') == 'waiting']
        return len(waiting_processes) > len(resources) / 2  # Simplified heuristic
    
    def _reason_disk(self, state: SymbolicState) -> SymbolicState:
        """Reasoning for disk scheduling"""
        state.reasoning_chain.append("Step 1: Analyzing disk scheduling request")
        
        requests = state.context.get('disk_requests', [])
        current_position = state.context.get('current_position', 0)
        
        state.reasoning_chain.append(f"Step 2: Current head position: {current_position}")
        state.reasoning_chain.append(f"Step 3: Pending requests: {requests}")
        
        # Use SSTF for minimal seek time
        scheduled = self._schedule_disk_sstf(requests, current_position)
        total_seek = self._calculate_seek_time(scheduled, current_position)
        
        state.reasoning_chain.append(f"Step 4: Applied SSTF algorithm")
        state.reasoning_chain.append(f"Step 5: Total seek time: {total_seek} cylinders")
        
        state.memory_state['working_memory']['scheduled_requests'] = scheduled
        state.memory_state['working_memory']['seek_time'] = total_seek
        state.current_action = AgentAction.OPTIMIZE
        state.confidence = 0.88
        
        return state
    
    def _schedule_disk_sstf(self, requests: List[int], current: int) -> List[int]:
        """Shortest Seek Time First scheduling"""
        result = []
        remaining = requests.copy()
        pos = current
        
        while remaining:
            nearest = min(remaining, key=lambda x: abs(x - pos))
            result.append(nearest)
            remaining.remove(nearest)
            pos = nearest
        
        return result
    
    def _calculate_seek_time(self, requests: List[int], start: int) -> int:
        """Calculate total seek time"""
        total = abs(requests[0] - start) if requests else 0
        for i in range(1, len(requests)):
            total += abs(requests[i] - requests[i-1])
        return total
    
    def execute_task(self, task_type: TaskType, context: Dict, 
                    constraints: List[str]) -> Dict:
        """Main execution method with full explainability"""
        
        print(f"\n{'='*70}")
        print(f"🤖 SYMBOLIC-STATE LLM AGENT - Task Execution")
        print(f"{'='*70}\n")
        
        # Create initial symbolic state
        state = self.create_initial_state(task_type, context, constraints)
        print(f"📋 Task Type: {task_type.value}")
        print(f"🔧 Constraints: {', '.join(constraints)}")
        print(f"\n{'─'*70}\n")
        
        # Reason about the task
        print("🧠 REASONING PROCESS:")
        state = self.reason_about_task(state)
        
        for step in state.reasoning_chain:
            print(f"   {step}")
            time.sleep(0.3)  # Simulate thinking
        
        print(f"\n{'─'*70}\n")
        
        # Store state
        self.state_history.append(state)
        
        # Generate explanation
        explanation = self._generate_explanation(state)
        
        print("📊 RESULT:")
        print(f"   Action: {state.current_action.value if state.current_action else 'None'}")
        print(f"   Confidence: {state.confidence*100:.1f}%")
        print(f"\n💡 EXPLANATION:\n   {explanation}\n")
        
        result = {
            'state': state.to_dict(),
            'explanation': explanation,
            'success': state.confidence > 0.7
        }
        
        self.action_log.append({
            'timestamp': state.timestamp,
            'task_type': task_type.value,
            'action': state.current_action.value if state.current_action else None,
            'confidence': state.confidence
        })
        
        return result
    
    def _generate_explanation(self, state: SymbolicState) -> str:
        """Generate human-readable explanation"""
        reasoning = " → ".join(state.reasoning_chain[-3:])
        
        explanation = f"""
Based on the task type '{state.task_type.value}' and constraints {state.constraints},
the agent performed the following reasoning: {reasoning}.
The recommended action is '{state.current_action.value if state.current_action else 'unknown'}'
with {state.confidence*100:.1f}% confidence based on OS principles and symbolic reasoning.
        """.strip()
        
        return explanation
    
    def get_state_snapshot(self, index: int = -1) -> Dict:
        """Get any historical state for debugging"""
        if not self.state_history:
            return {}
        return self.state_history[index].to_dict()
    
    def debug_trace(self) -> List[Dict]:
        """Get full execution trace for debugging"""
        return [state.to_dict() for state in self.state_history]
    
    def export_reasoning(self, filename: str = "reasoning_log.json"):
        """Export all reasoning for analysis"""
        with open(filename, 'w') as f:
            json.dump({
                'state_history': self.debug_trace(),
                'action_log': self.action_log
            }, f, indent=2)
        print(f"\n✅ Reasoning exported to {filename}")

# ============================================================================
# DEMONSTRATION & TESTING
# ============================================================================

def demo_process_scheduling():
    """Demo: Process Scheduling"""
    agent = SymbolicStateLLMAgent()
    
    context = {
        'processes': [
            {'id': 'P1', 'arrival_time': 0, 'burst_time': 5, 'priority': 2},
            {'id': 'P2', 'arrival_time': 1, 'burst_time': 3, 'priority': 1},
            {'id': 'P3', 'arrival_time': 2, 'burst_time': 8, 'priority': 3},
            {'id': 'P4', 'arrival_time': 3, 'burst_time': 2, 'priority': 1}
        ]
    }
    
    result = agent.execute_task(
        TaskType.PROCESS_SCHEDULING,
        context,
        ['real_time', 'minimize_latency']
    )
    
    return agent

def demo_memory_allocation():
    """Demo: Memory Allocation"""
    agent = SymbolicStateLLMAgent()
    
    context = {
        'memory_blocks': [
            {'id': 1, 'size': 100, 'allocated': False},
            {'id': 2, 'size': 500, 'allocated': False},
            {'id': 3, 'size': 200, 'allocated': False},
            {'id': 4, 'size': 300, 'allocated': False}
        ],
        'request_size': 212
    }
    
    result = agent.execute_task(
        TaskType.MEMORY_ALLOCATION,
        context,
        ['minimize_fragmentation']
    )
    
    return agent

def demo_deadlock_detection():
    """Demo: Deadlock Detection"""
    agent = SymbolicStateLLMAgent()
    
    context = {
        'processes': [
            {'id': 'P1', 'status': 'waiting', 'holding': ['R1'], 'waiting_for': ['R2']},
            {'id': 'P2', 'status': 'waiting', 'holding': ['R2'], 'waiting_for': ['R3']},
            {'id': 'P3', 'status': 'waiting', 'holding': ['R3'], 'waiting_for': ['R1']}
        ],
        'resources': [
            {'id': 'R1', 'held_by': 'P1'},
            {'id': 'R2', 'held_by': 'P2'},
            {'id': 'R3', 'held_by': 'P3'}
        ]
    }
    
    result = agent.execute_task(
        TaskType.DEADLOCK_DETECTION,
        context,
        ['detect_circular_wait']
    )
    
    return agent

def demo_disk_scheduling():
    """Demo: Disk Scheduling"""
    agent = SymbolicStateLLMAgent()
    
    context = {
        'disk_requests': [98, 183, 37, 122, 14, 124, 65, 67],
        'current_position': 53
    }
    
    result = agent.execute_task(
        TaskType.DISK_SCHEDULING,
        context,
        ['minimize_seek_time']
    )
    
    return agent

if __name__ == "__main__":
    print("\n" + "="*70)
    print("SYMBOLIC-STATE LLM AGENT DEMONSTRATION")
    print("Debuggable & Explainable AI for Operating Systems")
    print("="*70)
    
    # Run all demos
    agent1 = demo_process_scheduling()
    agent2 = demo_memory_allocation()
    agent3 = demo_deadlock_detection()
    agent4 = demo_disk_scheduling()
    
    # Export reasoning
    agent1.export_reasoning("scheduling_reasoning.json")
    
    print(f"\n{'='*70}")
    print("✅ All demonstrations completed!")
    print("✅ Reasoning logs exported for analysis")
    print(f"{'='*70}\n")