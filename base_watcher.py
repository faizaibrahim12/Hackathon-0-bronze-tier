from pathlib import Path
import time
import schedule

class BaseWatcher:
    """Base class for all communication watchers (Gmail, LinkedIn, WhatsApp)"""
    
    def __init__(self, vault_path, check_interval=300):
        """
        Args:
            vault_path: Root path of the AI_Employee_Vault
            check_interval: Seconds between checks (default 5 min)
        """
        self.vault_path = Path(vault_path)
        self.check_interval = check_interval
        self.processed = set()
        
        # Folder paths
        self.inbox = self.vault_path / 'Inbox'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.rejected = self.vault_path / 'Rejected'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.logs = self.vault_path / 'Logs'
        self.plans = self.vault_path / 'Plans'
        self.done = self.vault_path / 'Done'
        
        # Ensure folders exist
        for folder in [self.inbox, self.pending_approval, self.approved, 
                       self.rejected, self.needs_action, self.logs, 
                       self.plans, self.done]:
            folder.mkdir(parents=True, exist_ok=True)
    
    def check_for_updates(self):
        """Override this method in child classes"""
        raise NotImplementedError("Subclasses must implement check_for_updates()")
    
    def create_action_file(self, item):
        """Override this method in child classes"""
        raise NotImplementedError("Subclasses must implement create_action_file()")
    
    def log_activity(self, message, level="INFO"):
        """Log activity to Logs folder"""
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        log_file = self.logs / f"watcher_{time.strftime('%Y-%m-%d')}.log"
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
        print(log_entry.strip())
    
    def categorize_message(self, item):
        """
        Categorize message as Important, Action Required, or Informational
        Override in child classes for custom logic
        """
        text = item.get('text', '').lower()
        
        # Keywords for categorization
        urgent_keywords = ['urgent', 'asap', 'deadline', 'emergency', 'important']
        action_keywords = ['reply', 'respond', 'action', 'review', 'approve', 'task']
        
        if any(kw in text for kw in urgent_keywords):
            return 'Important'
        elif any(kw in text for kw in action_keywords):
            return 'Action Required'
        else:
            return 'Informational'
    
    def run(self):
        """Main loop for continuous monitoring"""
        self.log_activity(f"Starting {self.__class__.__name__}")
        
        while True:
            try:
                updates = self.check_for_updates()
                
                for item in updates:
                    category = self.categorize_message(item)
                    self.log_activity(f"New {category} item detected")
                    
                    if category == 'Action Required':
                        self.create_action_file(item)
                    elif category == 'Important':
                        # Move to pending approval for review
                        self.log_activity("Important item flagged for review")
                    
                time.sleep(self.check_interval)
                
            except KeyboardInterrupt:
                self.log_activity("Watcher stopped by user")
                break
            except Exception as e:
                self.log_activity(f"Error: {str(e)}", level="ERROR")
                time.sleep(self.check_interval)
