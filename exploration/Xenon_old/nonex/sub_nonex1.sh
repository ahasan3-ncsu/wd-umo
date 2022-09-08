#!/bin/bash
#SBATCH -J "nonex1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.nonex1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.nonex1

printf "\nJob finished!\n"
date
