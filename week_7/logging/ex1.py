# #q1

# import logging

# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s | %(levelname)s | %(message)s | %(name)s',filename='app.log', filemode='a')

# logger = logging.getLogger("payments")


# def process_payment(user_id, amount):
#     logger.info( "Starting payment for user %s",user_id)
#     if amount <= 0:
#         logger.error('Invalid amount')
#         return
#     if amount > 10000:
#         logger.warning('Large transaction')
#     logger.info("Payment of %s completed for user %s",amount,user_id)

# process_payment(1, 100)

# #q2

# import logging

# logger = logging.getLogger('payments')
# logger.setLevel(logging.DEBUG)
# formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(name)s')
# file_handler = logging.FileHandler('app.log', encoding='utf-8')
# file_handler.setFormatter(formatter)
# logger.addHandler(file_handler)

# logger.error("gg")

#q3
# import logging

# logger = logging.getLogger('file')
# formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
# file_handler = logging.FileHandler('app.log', encoding='utf-8')
# file_handler.setFormatter(formatter)
# logger.addHandler(file_handler)

# def read_config(filepath: str) -> str | None:
#     try:
#         with open(filepath, 'r', encoding='utf-8') as f:
#             data = f.read()
#             logger.info("added")
#             return data
#     except FileNotFoundError:
#         logger.exception("ex")
# read_config('config.py')


# #q4
# import logging
# import json
# from datetime import datetime

# logger = logging.getLogger("ex1.py")
# logger.setLevel(logging.Errore)
# formatter = logging.Formatter('%(asctime)s | %(message)s | %(levelname)s')
# handel_file = logging.FileHandler('app.py', encoding='utf-8')
# handel_file.setFormatter(formatter)
# logger.addHandler(handel_file)

# def write_structured_log(message, module, level, **extra):
#     return {
#         {"timestamp": f"{datetime.now()}", "level": level,
#     "module":module, "message": message, **extra}
#     }
# logger.error(write_structured_log("hi", 'ex1.py', 'Error', {1: 9, 6:4}))


# #q5

# import logging
# logging.basicConfig(level=logging.DEBUG)
# logger = logging.getLogger('ex1.py')
# def register_user(email, password, age):
#     logger.debug('register')
#     if age < 18:
#         logger.error('age under 18')
#         return
#     logger.info('ok email=%s', email)


# #q6

# import logging

# def get_logger(name: str) -> logging.Logger:
#     logger = logging.getLogger(name)
#     logger.setLevel(logging.INFO)
#     if logger.handlers:
#         return logger
#     file_handler = logging.FileHandler('app.log', encoding='utf-8')
#     stream_handler = logging.StreamHandler()
#     formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
#     file_handler.setFormatter(formatter)
#     stream_handler.setFormatter(formatter)
#     logger.addHandler(file_handler)
#     logger.addHandler(stream_handler)
#     return logger




