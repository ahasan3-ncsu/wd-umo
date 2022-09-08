#!/bin/bash
#SBATCH -J "430at6h5"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]

date
pwd
printf "\n[[ in.430at6h5 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.430at6h5

printf "\nJob finished!\n"
date
