def write_file(filename:str,content:str):
    with open(f'{filename}','w') as f:
        f.write(content)
    return f'{filename}.txt is successfully created'

