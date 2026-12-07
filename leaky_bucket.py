# Congestion control using the Leaky Bucket algorithm
capacity = int(input('Enter bucket capacity: '))
rate = int(input('Enter output rate: '))
if capacity <= 0 or rate <= 0:
    raise SystemExit('Capacity and output rate must be positive.')
packets = list(map(int, input('Enter packet sizes separated by spaces: ').split()))
if any(p < 0 for p in packets):
    raise SystemExit('Packet sizes must be non-negative.')

bucket = 0
print('\nTime\tIncoming\tDropped\tSent\tRemaining')
for time, packet in enumerate(packets, 1):
    dropped = 0
    if bucket + packet <= capacity:
        bucket += packet
    else:
        dropped = packet
    sent = min(bucket, rate)
    bucket -= sent
    print(f'{time}\t{packet}\t\t{dropped}\t{sent}\t{bucket}')

# Transmit the remaining data at the same output rate.
time = len(packets)
while bucket > 0:
    time += 1
    sent = min(bucket, rate)
    bucket -= sent
    print(f'{time}\t0\t\t0\t{sent}\t{bucket}')
