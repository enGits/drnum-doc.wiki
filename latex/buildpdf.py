import subprocess
import os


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
            tex_file = os.path.join(path, 'latex', fn.replace('.md', '.tex'))
            tex_code = subprocess.check_output(['pandoc', '-t', 'latex', md_file])
            tex_code = '\\section{' + fn.replace('.md', '') + '}\n\n' + tex_code
            with open(tex_file, 'w') as f:
                f.write(tex_code)
            files.append(fn.replace('.md', ''))
    return files


def assembleDocument(files):
    with open('_header.tex', 'r') as f:
        buffer = ''.join(f.readlines())
    files_buffer = ''
    for file_name in files:
        files_buffer += '\\input{' + file_name + '}\n'
    buffer = buffer.replace('%%%% MAIN %%%%', files_buffer)
    with open('_main.tex', 'w') as f:
        f.write(buffer)


files = convertFiles()
assembleDocument(files)

subprocess.check_call(['./build.sh'])
subprocess.check_call(['./clean.sh'])
