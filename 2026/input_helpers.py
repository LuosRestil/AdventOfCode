import os

def readfile(filename):
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    text = infile.read()
    infile.close()
    return text

def readlines(filename):
    text = readfile(filename)
    return text.splitlines()