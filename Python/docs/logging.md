Do you manually decide the level? YES! YOU decide what's warning vs error vs critical.
    basicConfig(level=logging.DEBUG, filename="" , mode="w")

    logging.debug("Debug info")     # 🐛 Detailed info for debugging
    logging.info("Info message")    # ℹ️ Normal operation messages
    logging.warning("Warning")      # ⚠️ Something unexpected
    logging.error("Error occurred") # ❌ Something failed
    logging.critical("Critical!")   # 🚨 Very serious error


                    Should I log this?
                           |
                    What's the situation?
                           |
        ┌─────────────────┼─────────────────┐
        │                 │                 │
    "Just info"    "Something weird"   "Something broke"
        │                 │                 │
    logging.info()   logging.warning()  logging.error()
                             │                 │
                             │           "Can system continue?"
                             │                 │
                             │           ┌─────┴─────┐
                             │           │           │
                             │        Yes (ERROR)  No (CRITICAL)
                             │           │           │
                             │     logging.error()   logging.critical()
                             │
                     "Need technical details?"
                             │
                     ┌───────┴───────┐
                     │               │
                    Yes (DEBUG)     No (WARNING)
                     │               │
               logging.debug()  logging.warning()

Ask these questions:

DEBUG: "Would this help a developer debug?"

✅ Variable values, SQL queries, detailed flow

❌ In production code

INFO: "Is this normal operation worth monitoring?"

✅ User registered, payment processed, email sent

❌ Technical implementation details

WARNING: "Is this unusual but expected/handled?"

✅ Slow query, retry attempt, failed login

❌ Actual system errors

ERROR: "Did something fail that shouldn't have?"

✅ Database error, API failure, file not found

❌ User error (handled by validation)

CRITICAL: "Is the system/about to go down?"

✅ Database down, disk full, security breach

❌ Regular application errors

Django Easy AUdit 
    The django-easy-audit package focuses on audit logging (tracking user actions, CRUD operations, logins, and URL requests) rather than general application error logging. For dedicated error logging in Django, the built-in Python logging module or third-party packages are typically used. 

    Key Features:
    Automatic Logging: Tracks Create, Read, Update, and Delete (CRUD) events, authentication events (login/logout), and all requested URLs.
    No Code Injection: Uses Django signals and middleware, so you don't need to change model definitions or inject code into views.
    Admin Integration: Logs are viewable within the Django admin interface.
    Customization: Offers settings to include/exclude specific models or URLs from logging and a pluggable backend for different logging output.

1. Do Smart Developers Write Logging in Each Function?
YES! Professional developers DO write logging in almost every function. Senior Develper write code for production whereas Junior write for a Development. In production, you can only use LOG method. 

2. Does Django Easy Audit Use Python Logging?
NO! Django Easy Audit and similar packages do NOT use Python's logging module. They use database tables to store audit trails.
# Add logging WHEN:
# 1. Function starts/ends
# 2. Important business decisions
# 3. External calls (DB, API, File I/O)
# 4. Error conditions
# 5. Performance-critical sections

A. No, DEBUG logging level has nothing to do with VS Code's debug mode or running in debugger. They're completely separate concepts.

    The Confusion Clarified:
    1. Python Logging DEBUG Level:
    What it is: A verbosity setting in Python's logging module

    Controls: Which log messages get recorded

    Levels: DEBUG < INFO < WARNING < ERROR < CRITICAL



Professional Codebase: 

# ❌ AMATEUR CODE (what you see in many offices)
def process_order(order_data):
    # Just business logic, no logging
    total = sum(item['price'] for item in order_data['items'])
    if total > 1000:
        apply_discount(total)
    save_to_database(order_data)
    # If something breaks: "It worked on my machine!" 🤷

# ✅ PROFESSIONAL CODE (what you SHOULD write)
import logging
logger = logging.getLogger(__name__)

def process_order(order_data):
    """Process customer order with proper logging"""
    # 1. Log function entry with context
    logger.info(f"Processing order for user {order_data.get('user_id')}")
    logger.debug(f"Order data: {order_data}")
    
    try:
        # 2. Log business logic
        total = sum(item['price'] for item in order_data['items'])
        logger.info(f"Order total: ${total}")
        
        if total > 1000:
            logger.info(f"Applying discount to large order (${total})")
            total = apply_discount(total)
            logger.info(f"New total after discount: ${total}")
        
        # 3. Log database operations
        logger.debug("Saving order to database...")
        order_id = save_to_database(order_data)
        logger.info(f"Order #{order_id} saved successfully")
        
        return {"status": "success", "order_id": order_id}
        
    except DatabaseError as e:
        # 4. Log errors with context
        logger.error(f"Database error processing order: {e}", exc_info=True)
        return {"status": "error", "message": "Database error"}
        
    except Exception as e:
        # 5. Log unexpected errors
        logger.exception(f"Unexpected error processing order: {e}")
        return {"status": "error", "message": "System error"}
