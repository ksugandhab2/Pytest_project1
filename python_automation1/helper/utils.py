from enum import Enum

# optional dependency: allure. Provide a harmless fallback when not installed
try:
    import allure
except Exception:
    class _DummyAttachmentType:
        TEXT = None
        PNG = None

    class _DummyAllure:
        attachment_type = _DummyAttachmentType()

        @staticmethod
        def attach(*args, **kwargs):
            return None

    allure = _DummyAllure()

class LogLevel(Enum):
   INFO = "info"
   DEBUG = "debug"
   WARNING = "warning"
   ERROR = "error"
   CRITICAL = "critical"
def log_message(logger, message: str, level: LogLevel, attach_to_allure: bool = True):
    if level == LogLevel.INFO:
        logger.info(message)

    elif level == LogLevel.DEBUG:
        logger.debug(message)

    elif level == LogLevel.WARNING:
        logger.warning(message)

    elif level == LogLevel.ERROR:
        logger.error(message)

    elif level == LogLevel.CRITICAL:
        logger.critical(message)

    if attach_to_allure:
        allure.attach(
            message,
            name=f"log({level.value.upper()})",
            attachment_type=allure.attachment_type.TEXT
        )

def take_screenshot(page,name:str="screenshot"):
       try:
           screenshot_data = page.page.screenshot(type="png")
           allure.attach(
               screenshot_data,
               name=name,
               attachment_type=allure.attachment_type.PNG
           )
           return screenshot_data
       
       except Exception:
           return None