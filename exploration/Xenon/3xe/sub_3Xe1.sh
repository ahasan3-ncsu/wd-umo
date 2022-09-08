#!/bin/bash
#SBATCH -J "3Xe1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.3Xe1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.3Xe1

printf "\nJob finished!\n"
date
