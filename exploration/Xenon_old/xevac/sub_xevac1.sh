#!/bin/bash
#SBATCH -J "xevac1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xevac1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xevac1

printf "\nJob finished!\n"
date
