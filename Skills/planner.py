# skills/planner.py
# Plan generation skill

class PlannerSkill:
    def make_plan(self, sender, message):
        """Create a step-by-step plan for handling WhatsApp message"""
        
        # Generate AI draft reply
        draft_reply = self._generate_draft(message)
        
        plan = f"""# Plan for message from {sender}

- Message: {message}
- Draft AI reply: "{draft_reply}"
- Step 1: Human approves draft reply
- Step 2: MCP server sends reply
- Step 3: Log the action
"""
        return plan
    
    def _generate_draft(self, message):
        """Generate a simple AI draft reply"""
        msg_lower = message.lower()
        
        if any(kw in msg_lower for kw in ["hello", "hi", "hey"]):
            return "Hello! Thank you for your message. How can I help you today?"
        elif any(kw in msg_lower for kw in ["price", "quote", "cost"]):
            return "Thank you for your inquiry! I'd be happy to provide a quote. Could you please share more details about your requirements?"
        elif any(kw in msg_lower for kw in ["thank", "thanks"]):
            return "You're welcome! Feel free to reach out if you need anything else."
        else:
            return "Thank you for your message. Our team will get back to you shortly."
