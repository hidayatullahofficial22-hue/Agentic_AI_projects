from tools.calculator import calculator
from tools.web_search import web_search
from tools.write_file import write_file

TOOLS = {
    'calculator':calculator,
    'web_search':web_search,
    'write_file':write_file
}

def dispatch(name:str,args:dict):
    if name not in TOOLS:
        return f'Error! {name} not in tools'
    try:
        return TOOLS[name](**args)
    except Exception as e:
        return f'Error! calling {name}:{str(e)}'
    

