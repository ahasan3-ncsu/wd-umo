#!/bin/bash
#SBATCH -J "umo_120at1100_1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.umo_120at1100_1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.umo_120at1100_1

printf "\nJob finished!\n"
date
