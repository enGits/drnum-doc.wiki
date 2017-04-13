import subprocess
import os


def levelString(level):
    return '<!--H{:d}-->'.format(level)


def getLevel(md_code):
    for i in range(1, 5):
        if md_code.find(levelString(i)) >= 0:
            return i
    return 0


def secName(file_name):
    sec_name = file_name.replace('.md', '')
    if sec_name == 'Home':
        sec_name = 'Summary'
    return sec_name


def convertFiles():
    path = os.path.dirname(os.path.realpath(__file__))
    items = path.split('/')[:-1]
    path = '/'
    for item in items:
        path = os.path.join(path, item)
    fns = os.listdir(path)
    files = []
    for fn in fns:
        if (not fn.startswith('_') and fn.endswith('.md')):
            md_file = os.path.join(path, fn)
            tex_file = os.path.join(path, 'latex', '_' + fn.replace('.md', '.tex'))
            md_code = open(md_file, 'r').read()
            tex_code = subprocess.check_output(['pandoc', '-t', 'latex', md_file])
            level = getLevel(md_code)
            sec_txt = None
            if   level == 1:
                sec_txt = 'section'
            elif level == 2:
                sec_txt = 'subsection'
            elif level == 3:
                sec_txt = 'subsubsection'
            elif level == 4:
                sec_txt = 'paragraph'
            if sec_txt is not None:
                tex_code = '\\' + sec_txt + '{' + secName(fn) + '}\n\n' + tex_code
            with open(tex_file, 'w') as f:
                f.write(tex_code)
            files.append(fn.replace('.md', ''))
    return files


def assembleDocument(files):
    buffer = open('header.tex', 'r').read()
    files_buffer = ''
    for file_name in files:
        files_buffer += '\\input{_' + file_name + '}\n'
    buffer = buffer.replace('%%%% MAIN %%%%', files_buffer)
    with open('_main.tex', 'w') as f:
        f.write(buffer)


files = convertFiles()
assembleDocument(files)

subprocess.check_call(['./build.sh'])
subprocess.check_call(['./clean.sh'])
