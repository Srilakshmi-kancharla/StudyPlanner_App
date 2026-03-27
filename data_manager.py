import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional

# Use absolute path to persist data consistently if accessed from another directory
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "study_data.json")

def load_data() -> Dict[str, Any]:
    if not os.path.exists(DATA_FILE):
        return {"tasks": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            return {"tasks": []}
        except json.JSONDecodeError:
            return {"tasks": []}

def save_data(data: Dict[str, Any]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def get_all_tasks() -> List[Dict[str, Any]]:
    data = load_data()
    tasks = data.get("tasks", [])
    if isinstance(tasks, list):
        return tasks
    return []

def add_task(subject: str, topic: str, deadline: str, priority: str) -> int:
    data = load_data()
    tasks = get_all_tasks()
    
    new_id = 1
    if tasks:
        # Safely max out existing IDs
        ids = [int(t.get("id", 0)) for t in tasks if isinstance(t, dict)]
        if ids:
            new_id = max(ids) + 1
            
    new_task: Dict[str, Any] = {
        "id": new_id,
        "subject": subject,
        "topic": topic,
        "deadline": deadline,
        "priority": priority, # "High", "Medium", "Low"
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tasks.append(new_task)
    data["tasks"] = tasks
    save_data(data)
    return new_id

def mark_completed(task_id: int) -> bool:
    data = load_data()
    tasks = get_all_tasks()
    found = False
    for t in tasks:
        if isinstance(t, dict) and t.get("id") == task_id:
            t["completed"] = True
            found = True
            break
            
    if found:
        data["tasks"] = tasks
        save_data(data)
    return found

def delete_task(task_id: int) -> None:
    data = load_data()
    tasks = get_all_tasks()
    filtered_tasks = [t for t in tasks if isinstance(t, dict) and t.get("id") != task_id]
    data["tasks"] = filtered_tasks
    save_data(data)

def calculate_progress() -> float:
    tasks = get_all_tasks()
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if isinstance(t, dict) and t.get("completed"))
    return (completed / len(tasks)) * 100.0

def suggest_next_study() -> Optional[Dict[str, Any]]:
    tasks = get_all_tasks()
    pending: List[Dict[str, Any]] = [t for t in tasks if isinstance(t, dict) and not t.get("completed")]
    
    if not pending:
        return None
        
    def priority_score(task: Dict[str, Any]) -> int:
        p_weights = {"High": 3, "Medium": 2, "Low": 1}
        priority_val = str(task.get("priority", "Medium"))
        weight = p_weights.get(priority_val, 1)
        
        try:
            deadline_str = str(task.get("deadline", ""))
            deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d").date()
            today = datetime.now().date()
            days_left = (deadline_date - today).days
        except ValueError:
            days_left = 30 
            
        urgency = max(0, 30 - days_left) if days_left >= 0 else 50
        
        score = (weight * 10) + urgency
        return score

    pending.sort(key=priority_score, reverse=True)
    if pending:
        return pending[0]
    return None
