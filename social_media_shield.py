import time
from typing import Dict, List, Tuple
from textblob import TextBlob
import re

class SocialMediaShield:
    """
    Module 1: Social Media Harassment Shield
    Detects abusive language, filters harmful messages, identifies coordinated bullying, 
    and provides mental health support suggestions.
    """
    def __init__(self):
        # In a production environment, you would use a robust LLM or Transformer model here.
        # e.g., from transformers import pipeline
        # self.toxicity_model = pipeline("text-classification", model="unitary/toxic-bert")
        
        # Fallback to keyword-based and sentiment-based detection for the prototype
        self.abusive_keywords = [
            "ugly", "stupid", "idiot", "die", "kill", "useless", "loser", 
            "hate", "scum", "trash", "bitch", "dumb", "pathetic"
        ]
        
        # To identify coordinated bullying (e.g. tracking repeated attacks from multiple users)
        self.user_message_history = []
        self.coordination_threshold = 3 # Alerts if 3 toxic messages arrive within a short time
        
        self.mental_health_resources = [
            "It seems you might be facing a tough time. Remember you aren't alone.",
            "If you need to talk, please consider reaching out to a Helpline (e.g. 988 in the US).",
            "Taking a break from social media might help protect your mental peace."
        ]

    def _analyze_toxicity(self, text: str) -> float:
        """
        Calculates a simple toxicity score based on negative sentiment and keywords.
        Returns a score between 0.0 (safe) and 1.0 (highly toxic).
        """
        text_lower = text.lower()
        keyword_count = sum(1 for word in self.abusive_keywords if re.search(r'\b' + word + r'\b', text_lower))
        
        # Use TextBlob for sentiment analysis (-1.0 to 1.0)
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        # If polarity is highly negative, it increases toxicity
        sentiment_score = 0.0
        if polarity < -0.2:
            sentiment_score = abs(polarity)
            
        # Combine keyword matched and sentiment
        toxicity = min(1.0, (keyword_count * 0.3) + (sentiment_score * 0.5))
        return toxicity

    def process_message(self, sender: str, text: str) -> Dict:
        """
        Analyzes an incoming message and returns the risk assessment and actions.
        """
        toxicity_score = self._analyze_toxicity(text)
        is_abusive = toxicity_score > 0.5
        
        result = {
            "sender": sender,
            "text": text,
            "toxicity_score": round(toxicity_score, 2),
            "is_abusive": is_abusive,
            "filtered": is_abusive,
            "coordination_alert": False,
            "support_suggestion": None
        }
        
        if is_abusive:
            # Add to history to track coordinated bullying
            self.user_message_history.append({
                "sender": sender,
                "timestamp": time.time(),
                "text": text
            })
            
            # Check for coordinated bullying
            # e.g., Filter attacks in the last 60 seconds
            recent_attacks = [m for m in self.user_message_history if time.time() - m["timestamp"] < 60]
            if len(recent_attacks) >= self.coordination_threshold:
                unique_attackers = set([m["sender"] for m in recent_attacks])
                if len(unique_attackers) > 1:
                    result["coordination_alert"] = True
            
            # Provide mental health support if the user is targeted
            import random
            result["support_suggestion"] = random.choice(self.mental_health_resources)
            
        return result

    def get_dashboard_stats(self) -> Dict:
        target_history = self.user_message_history
        return {
            "total_blocked": len(target_history),
            "recent_alerts": len([m for m in target_history if time.time() - m["timestamp"] < 3600])
        }
