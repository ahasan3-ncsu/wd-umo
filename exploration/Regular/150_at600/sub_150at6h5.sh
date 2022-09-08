#!/bin/bash
#SBATCH -J "150at6h5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.150at6h5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.150at6h5

printf "\nJob finished!\n"
date
