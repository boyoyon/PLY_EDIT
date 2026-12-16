import numpy as np
import sys

argv = sys.argv
argc = len(argv)

print('%s creates cap from ring0(.npy), and ring1(.npy)' % argv[0])
print('[usage] python %s <ring0(.npy)> <ring1(.npy)>' % argv[0])

if argc < 3:
    quit() 

N = 50

data0 = np.load(argv[1])
data0[:,2] *= -1

n = data0.shape[0]
data = np.empty((N+1, n, 3), np.float32)

data[0] = data0

data1 = np.load(argv[2])
data2 = np.empty(data1.shape, data1.dtype) 
data2[1:n] = data1[0:n-1]
data2[0] = data1[n-1]

data[N] = data2

p0 = data0[0]
p1 = data2[0]
R = np.linalg.norm(p0 - p1) / 2

for i in range(1, N+1):

    for j  in range(n):
        xc = (data0[j][0]  + data2[j][0]) / 2
        yc = (data0[j][1]  + data2[j][1]) / 2
        zc = (data0[j][2]  + data2[j][2]) / 2

        x = (data0[j][0] * (N-i) + data2[j][0] * i) / N
        y = (data0[j][1] * (N-i) + data2[j][1] * i) / N
        z = (data0[j][2] * (N-i) + data2[j][2] * i) / N
 
        h = np.sqrt(R**2 - ((xc-x)**2+(yc-y)**2+(zc-z)**2))

        data[i][j] = np.array((x-h*1.5, y, z))

np.save('cap.npy', data)
print('save cap.npy')

