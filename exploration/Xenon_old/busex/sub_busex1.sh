#!/bin/bash
#SBATCH -J "busex1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.busex1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.busex1

printf "\nJob finished!\n"
date
