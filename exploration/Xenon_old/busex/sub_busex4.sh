#!/bin/bash
#SBATCH -J "busex4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.busex4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.busex4

printf "\nJob finished!\n"
date
