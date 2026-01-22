import logging

# Configure logging
logging.basicConfig(
    filename="app.log",          
    filemode="a",                
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO           
)

# Example logs
logging.info("Application started")
logging.warning("This is a warning")
logging.error("An error occurred")
