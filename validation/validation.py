from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be a string.")
    # Check for empty and length
    if len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    return title
    
def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be a string.")
    # Check for empty and length
    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    return description   
    
def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string in YYYY-MM-DD format.")
    try:
        date = datetime.strptime(due_date, "%Y-%m-%d").date()
    except ValueError: 
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    return str(date) # Return as string for storage