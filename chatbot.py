# -*- coding: utf-8 -*-
# CUSTOMER SERVICE CHATBOT - INTERN PROJECT 2026
# Rule-based chatbot for basic queries

print("="*60)
print("🤖 CUSTOMER SERVICE CHATBOT")
print("="*60)

# -------------------- IMPORTS --------------------
import re
import random
import datetime
import json
from typing import List, Dict, Tuple

print("✅ Imports done!")

# ============================================================
# 📚 KNOWLEDGE BASE - Rules aur Responses
# ============================================================

class ChatbotKnowledge:
    """Chatbot ki knowledge base"""
    
    def __init__(self):
        # Basic greetings
        self.greetings = {
            'patterns': [
                r'hi|hello|hey|hola|namaste|good morning|good evening|gm|gd',
                r'howdy|sup|yo|wasup|what\'s up'
            ],
            'responses': [
                "Hello! 👋 How can I help you today?",
                "Hi there! 😊 What brings you here?",
                "Greetings! 🌟 How may I assist you?",
                "Hey! 🤗 Welcome to our customer service. How can I help?"
            ]
        }
        
        # Farewell
        self.farewell = {
            'patterns': [
                r'bye|goodbye|see you|talk to you later|cya|tata|exit|quit',
                r'thanks bye|thank you bye|good night'
            ],
            'responses': [
                "Goodbye! 👋 Have a great day!",
                "See you soon! 😊 Take care!",
                "Thanks for chatting! 🌟 Come back anytime!",
                "Bye! 🚀 Have a wonderful day ahead!"
            ]
        }
        
        # Order related queries
        self.order = {
            'patterns': [
                r'order status|where is my order|order tracking|track my order',
                r'my order|order id|delivery status|shipping status',
                r'when will i get|how long will it take|delivery time'
            ],
            'responses': [
                "📦 Let me check your order status. Can you please provide your Order ID?",
                "🔍 I'll help you track your order! Please share your Order ID or email.",
                "🚚 For order tracking, I need your Order ID. Can you share that with me?",
                "📋 I can help with that! Please give me your Order ID or registered email."
            ]
        }
        
        # Return/Refund queries
        self.return_policy = {
            'patterns': [
                r'return|refund|exchange|return policy|money back',
                r'want to return|want refund|not satisfied|damaged product',
                r'wrong item|defective|quality issue|return process'
            ],
            'responses': [
                "🔄 We have a 30-day return policy! You can return any item within 30 days of delivery.",
                "💰 For refunds, please initiate the return process from your account. Refund takes 5-7 business days.",
                "📦 To return a product: Go to Orders → Select Item → Request Return. It's that simple!",
                "🛍️ For exchanges, please raise a return request and place a new order. We'll refund the original."
            ]
        }
        
        # Product information
        self.product = {
            'patterns': [
                r'product|feature|specification|details|information about',
                r'tell me about|what is|dimensions|size|color|price',
                r'available|in stock|variants|model|version'
            ],
            'responses': [
                "📱 You can find all product details on our website. What specific product are you looking for?",
                "🔍 Please share the product name or code, and I'll get you all the details!",
                "📊 Our products come with detailed specifications. Visit our product page or tell me what you need.",
                "🏷️ For pricing and availability, please check our website. I can help if you tell me the product."
            ]
        }
        
        # Payment queries
        self.payment = {
            'patterns': [
                r'payment|pay|card|credit card|debit card|upi|gpay|phonepe',
                r'payment failed|transaction failed|money deducted|charged twice',
                r'billing|invoice|receipt|payment method|how to pay'
            ],
            'responses': [
                "💳 We accept all major credit/debit cards, UPI, and Net Banking.",
                "🔄 If your payment failed, please try again after 5 minutes. Check if money is deducted.",
                "📧 For billing issues, please share your Order ID and we'll email you the invoice.",
                "🔐 All payments are secure. For UPI, our ID is: support@company.com"
            ]
        }
        
        # Shipping info
        self.shipping = {
            'patterns': [
                r'shipping|delivery|courier|shipping cost|delivery charge',
                r'free shipping|shipping time|delivery time|shipping policy',
                r'how much for delivery|international shipping|overseas'
            ],
            'responses': [
                "🚚 We offer free shipping on orders above ₹999! Standard delivery takes 3-5 business days.",
                "📦 Express shipping available at ₹99 - delivers in 1-2 business days.",
                "🌍 International shipping available! Please check our shipping page for rates.",
                "📮 Orders are shipped within 24 hours. You'll get tracking details via email."
            ]
        }
        
        # Account queries
        self.account = {
            'patterns': [
                r'account|login|signup|register|password|forgot password',
                r'create account|new account|profile|change email|update phone',
                r'delete account|close account|deactivate|account settings'
            ],
            'responses': [
                "🔑 To create an account: Go to our website → Click Sign Up → Fill in your details.",
                "🔐 Forgot password? Click 'Forgot Password' on login page and follow the instructions.",
                "👤 You can update your profile from Account Settings > Edit Profile.",
                "📧 For account deletion, please contact our support team at support@company.com"
            ]
        }
        
        # Complaints
        self.complaint = {
            'patterns': [
                r'complain|complaint|issue|problem|not happy|bad experience',
                r'terrible|worst|pathetic|disappointed|frustrated|annoyed',
                r'feedback|suggestion|improvement|not working'
            ],
            'responses': [
                "😟 I'm really sorry to hear that! Let me help you resolve this quickly.",
                "📝 Please describe your issue in detail and I'll forward it to our team.",
                "🤝 We value your feedback! Please tell me what went wrong so we can fix it.",
                "⭐ Your satisfaction is our priority. Let me connect you with a senior representative."
            ]
        }
        
        # Hours of operation
        self.hours = {
            'patterns': [
                r'hours|timing|open|close|available time|business hours',
                r'when are you open|working hours|support hours|24/7',
                r'what time|office hours|customer service hours'
            ],
            'responses': [
                "🕐 Our customer service is available 24/7! You can reach us anytime.",
                "⏰ Support hours: Monday-Saturday, 9 AM to 9 PM IST.",
                "🌙 We're available 24x7 for chat support! Phone support: 9 AM - 9 PM.",
                "📞 Live agents available: 9 AM to 9 PM. Chatbot is always here for you!"
            ]
        }
        
        # Contact info
        self.contact = {
            'patterns': [
                r'contact|email|phone|call|reach|connect|talk to human',
                r'speak to agent|customer care|helpline|support number',
                r'how to contact|get in touch|reach out'
            ],
            'responses': [
                "📧 You can email us at: support@company.com",
                "📞 Call us at: +91-XXX-XXX-XXXX (Mon-Sat, 9 AM - 9 PM)",
                "💬 You're already chatting with us! 😊 I'm here to help.",
                "📱 WhatsApp us at: +91-XXXXX-XXXXX for quick support."
            ]
        }
    
    def get_all_patterns(self) -> Dict[str, List[str]]:
        """Saare patterns ka dictionary return karega"""
        return {
            'greetings': self.greetings['patterns'],
            'farewell': self.farewell['patterns'],
            'order': self.order['patterns'],
            'return_policy': self.return_policy['patterns'],
            'product': self.product['patterns'],
            'payment': self.payment['patterns'],
            'shipping': self.shipping['patterns'],
            'account': self.account['patterns'],
            'complaint': self.complaint['patterns'],
            'hours': self.hours['patterns'],
            'contact': self.contact['patterns']
        }
    
    def get_response(self, intent: str) -> str:
        """Intent ke hisaab se response return karega"""
        responses_map = {
            'greetings': self.greetings['responses'],
            'farewell': self.farewell['responses'],
            'order': self.order['responses'],
            'return_policy': self.return_policy['responses'],
            'product': self.product['responses'],
            'payment': self.payment['responses'],
            'shipping': self.shipping['responses'],
            'account': self.account['responses'],
            'complaint': self.complaint['responses'],
            'hours': self.hours['responses'],
            'contact': self.contact['responses']
        }
        
        if intent in responses_map:
            return random.choice(responses_map[intent])
        return self.fallback_response()
    
    def fallback_response(self) -> str:
        """Agar kuch samajh na aaye toh yeh bolega"""
        fallbacks = [
            "🤔 I'm not sure I understood. Could you please rephrase?",
            "😅 I didn't get that! Try asking about orders, returns, or products.",
            "❓ Hmm, I don't have an answer for that. Can you ask something else?",
            "🔄 I'm still learning! Please ask in a different way or contact our support."
        ]
        return random.choice(fallbacks)


# ============================================================
# 🧠 CHATBOT ENGINE
# ============================================================

class CustomerServiceBot:
    """Main Chatbot class"""
    
    def __init__(self):
        self.knowledge = ChatbotKnowledge()
        self.patterns = self.knowledge.get_all_patterns()
        self.user_name = None
        self.context = []
        self.session_start = datetime.datetime.now()
        
        print("✅ Chatbot initialized!")
        
    def preprocess_text(self, text: str) -> str:
        """Text ko clean karega"""
        text = text.lower().strip()
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text)
        return text
    
    def detect_intent(self, text: str) -> str:
        """User ke text se intent detect karega"""
        text = self.preprocess_text(text)
        
        for intent, patterns in self.patterns.items():
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    return intent
        
        return 'unknown'
    
    def get_response(self, text: str) -> str:
        """User input ke hisaab se response generate karega"""
        
        # Text preprocess
        cleaned_text = self.preprocess_text(text)
        
        # Store context
        self.context.append(('user', cleaned_text))
        
        # Detect intent
        intent = self.detect_intent(cleaned_text)
        
        # Special case - name capture
        if 'name is' in cleaned_text or 'my name' in cleaned_text:
            name_match = re.search(r'(?:my name is|name is|i am|call me) (\w+)', cleaned_text, re.IGNORECASE)
            if name_match:
                self.user_name = name_match.group(1)
                response = f"Nice to meet you, {self.user_name}! 😊 How can I help you today?"
                self.context.append(('bot', response))
                return response
        
        # Get response based on intent
        if intent == 'unknown':
            response = self.knowledge.fallback_response()
        else:
            response = self.knowledge.get_response(intent)
        
        # Personalize if name is known
        if self.user_name and 'name' not in response.lower():
            if random.random() < 0.3:  # 30% chance
                response = f"{self.user_name}, " + response.lower()
        
        # Store context
        self.context.append(('bot', response))
        
        return response
    
    def get_greeting(self) -> str:
        """Initial greeting"""
        greetings = [
            "👋 Hello! I'm your Customer Service Assistant.",
            "🤖 Hi there! I'm here to help you 24/7.",
            "🌟 Welcome! How can I assist you today?",
            "😊 Hey! Ask me anything about orders, returns, products, and more!"
        ]
        greeting = random.choice(greetings)
        greeting += "\n\n💡 Try asking:\n- 'Order status'\n- 'Return policy'\n- 'Product information'\n- 'Payment help'\n- 'Contact support'"
        return greeting
    
    def show_help(self) -> str:
        """Help menu"""
        help_text = """
📋 **I CAN HELP YOU WITH:**

🛍️ **Orders** - Track, status, delivery
🔄 **Returns** - Policy, refund, exchange
📱 **Products** - Details, specs, price
💳 **Payment** - Methods, issues, billing
🚚 **Shipping** - Cost, time, tracking
👤 **Account** - Login, password, profile
📞 **Contact** - Email, phone, support
⭐ **Complaints** - Issues, feedback

Just type your question! 🚀
"""
        return help_text
    
    def get_session_info(self) -> str:
        """Session details"""
        duration = datetime.datetime.now() - self.session_start
        minutes = int(duration.total_seconds() / 60)
        return f"⏱️ Session: {minutes} minutes | 💬 {len(self.context)//2} exchanges"


# ============================================================
# 🎮 CHATBOT INTERFACE
# ============================================================

def run_chatbot():
    """Main chatbot loop"""
    
    bot = CustomerServiceBot()
    
    print("\n" + "="*60)
    print("🤖 WELCOME TO CUSTOMER SERVICE CHATBOT")
    print("="*60)
    print("\n💡 Type 'help' for menu | 'exit' to quit\n")
    
    # Initial greeting
    print(f"{bot.get_greeting()}\n")
    
    while True:
        try:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            # Check for exit
            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print(f"\n🤖 Bot: {bot.get_response('bye')}")
                print(f"\n{bot.get_session_info()}")
                print("\n👋 Thanks for chatting! Have a great day!")
                break
            
            # Check for help
            if user_input.lower() in ['help', 'menu', '?']:
                print(f"\n🤖 Bot: {bot.show_help()}")
                continue
            
            # Get response
            response = bot.get_response(user_input)
            print(f"\n🤖 Bot: {response}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for chatting!")
            break
        except Exception as e:
            print(f"\n⚠️ Error: {e}")
            print("Please try again.")


# ============================================================
# 🧪 TESTING
# ============================================================

def test_chatbot():
    """Chatbot ko test karne ke liye sample queries"""
    
    print("\n" + "="*60)
    print("🧪 TESTING CHATBOT")
    print("="*60)
    
    bot = CustomerServiceBot()
    
    test_queries = [
        "hi",
        "what is your name?",
        "my name is Aditya",
        "where is my order?",
        "how can I return a product?",
        "tell me about payment methods",
        "what's your shipping policy?",
        "I forgot my password",
        "I want to complain",
        "what are your working hours?",
        "how can I contact support?",
        "bye"
    ]
    
    print("\n🔍 Running test queries...\n")
    
    for query in test_queries:
        print(f"👤 You: {query}")
        response = bot.get_response(query)
        print(f"🤖 Bot: {response}\n")
        print("-"*50)


# ============================================================
# 🚀 RUN
# ============================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🤖 CUSTOMER SERVICE CHATBOT")
    print("="*60)
    
    print("\nChoose option:")
    print("1. Run Chatbot (Interactive)")
    print("2. Run Test (Sample queries)")
    print("3. Exit")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice == '1':
        run_chatbot()
    elif choice == '2':
        test_chatbot()
    else:
        print("👋 Goodbye!")