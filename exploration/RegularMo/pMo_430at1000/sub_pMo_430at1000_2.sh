#!/bin/bash
#SBATCH -J "pMo_430at1000_2"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.pMo_430at1000_2 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.pMo_430at1000_2

printf "\nJob finished!\n"
date
