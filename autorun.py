import os

os.system("nohup mpirun -np 18 pw.x < scf.in > scf.out")
os.system("nohup mpirun -np 18 pw.x < nscf.in > nscf.out")
os.system("nohup mpirun -np 18 dos.x < dos.in > dos.out")
