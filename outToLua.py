import sys
from os import makedirs, path
from subprocess import check_output

def decrypt(f):
    file = open(f, 'rb')
    binary_data = file.read()
    file.close()
    out = bytearray()

    v11 = 0

    for readCount in range(0, len(binary_data)):
        if readCount <= 1:
            out.append(binary_data[readCount])
        elif readCount % 3 == 0:
            out.append(binary_data[readCount] ^ ((readCount + (v11 & 1) + (v11 >> 28)) & 0xFF))
        elif readCount % 3 == 1:
            out.append(binary_data[readCount] ^ ((((v11 >> 16) & 0xFF) - readCount) & 0xFF))
        elif readCount % 3 == 2:
            out.append(binary_data[readCount] ^ ((readCount | (v11 >> 21)) & 0xFF))
        v11 = (0x20210507 + v11) & 0xFFFFFFFFFFFFFFFF
        
    file = open(f.replace('.out', '.out.dec'), 'wb')
    file.write(out)
    file.close()

def decompile(f):
    out = check_output(['java', '-jar', 'unluac.jar', f])

    file = open(f.replace('.out.dec', '.out.lua'), 'wb')
    file.write(out)
    file.close()

decrypt(sys.argv[1])
decompile(sys.argv[1].replace('.out', '.out.dec'))
