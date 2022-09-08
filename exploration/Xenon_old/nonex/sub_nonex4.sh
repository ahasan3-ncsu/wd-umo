#!/bin/bash
#SBATCH -J "nonex4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.nonex4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.nonex4

printf "\nJob finished!\n"
date
