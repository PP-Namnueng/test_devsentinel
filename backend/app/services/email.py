import time

# ISSUE 1: Race Condition / Global State Mutation
# In a concurrent web framework (like FastAPI), multiple requests will share this global state.
# This will lead to data corruption, lost emails, or sending the wrong email to the wrong user.
global_email_queue = []

def queue_email(user_email: str, content: str):
    global global_email_queue
    global_email_queue.append({"to": user_email, "body": content})
    
    # ISSUE 2: Resource Leak (File Descriptor Leak)
    # Opening a file without a 'with' block or an explicit .close() call.
    # In a long-running application, this will eventually crash the app by exhausting file descriptors.
    log_file = open("email_activity.log", "a")
    log_file.write(f"Queued email to {user_email}\n")
    
    # Simulate network delay for sending email
    time.sleep(0.5)
    
    # ISSUE 3: Unsafe mutation of shared state
    # If another request came in during the sleep, clearing the queue here might delete their email before it's processed.
    processed_count = len(global_email_queue)
    global_email_queue.clear()
    
    return processed_count
