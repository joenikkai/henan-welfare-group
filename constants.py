import uuid

'''
uuid
'''
NAMESPACE = uuid.UUID("818600c4-00cb-11f2-bcb9-ec8eb5a445a9")

'''
filepaths
'''

ARREARS_CSV_FILE_PATH = './csv/Arrears 2025 2026.csv'   
JANUARY_TRANSACTIONS_CSV_FILE_PATH = './csv/January Transactions.csv'   
FEBRUARY_TRANSACTIONS_CSV_FILE_PATH = './csv/February Transactions.csv'  
MARCH_TRANSACTIONS_CSV_FILE_PATH = './csv/March Transactions.csv' 
APRIL_TRANSACTIONS_CSV_FILE_PATH = './csv/April Transactions.csv'  
MAY_TRANSACTIONS_CSV_FILE_PATH = './csv/May Transactions.csv'   
JUNE_TRANSACTIONS_CSV_FILE_PATH = './csv/June Transactions.csv'  
JULY_TRANSACTIONS_CSV_FILE_PATH = './csv/July Transactions.csv'      
AUGUST_TRANSACTIONS_CSV_FILE_PATH = './csv/August Transactions.csv' 
SEPTEMBER_TRANSACTIONS_CSV_FILE_PATH = './csv/September Transactions.csv'
OCTOBER_TRANSACTIONS_CSV_FILE_PATH = './csv/October Transactions.csv'
NOVEMBER_TRANSACTIONS_CSV_FILE_PATH = './csv/November Transactions.csv'
MEMBERS_ATTENDANCE_CSV_FILE_PATH = './csv/Members Attendance.csv' 
MEMBERS_CSV_FILE_PATH = './csv/Members.csv'

'''
scale
'''
CURRENCY_SCALE:int = 10_000


''' 
DATE
'''
JANUARY_DATE = "2026-1-4"
FEBRUARY_DATE = "2026-2-1"
MARCH_DATE = "2026-3-1"
APRIL_DATE = "2026-4-5"
MAY_DATE = "2026-5-3"
JUNE_DATE = "2026-6-7"
JULY_DATE = "2026-7-5"
AUGUST_DATE = "2026-8-2"
SEPTEMBER_DATE = "2026-9-6"
OCTOBER_DATE = "2026-10-4"
NOVEMBER_DATE = "2026-11-1"


'''
aplly uuid
'''
def normalize(n:str):
    return (' '.join(str(n).strip().lower().split())).title()

def make_uuid(n:str):
    return str(uuid.uuid5(NAMESPACE,normalize(n)))