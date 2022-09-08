#!/bin/bash
#SBATCH -J "busex3"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.busex3 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.busex3

printf "\nJob finished!\n"
date
