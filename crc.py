def crc(ip, poly, mode):
    op = list(ip + '0' * (len(poly) - 1) if mode else ip)
    for i in range(len(op) - len(poly) + 1):
        if op[i] == '1':
            for j in range(len(poly)):
                op[i + j] = '0' if op[i + j] == poly[j] else '1'
    return ''.join(op)


poly = '10001000000100001'
ip = input('Enter the input message in binary: ')
op = crc(ip, poly, 1)
print('The transmitted message is:', ip + op[len(ip):])

recv = input('Enter the received message in binary: ')
if '1' not in crc(recv, poly, 0):
    print('No error in data')
else:
    print('Error in data transmission has occurred')
