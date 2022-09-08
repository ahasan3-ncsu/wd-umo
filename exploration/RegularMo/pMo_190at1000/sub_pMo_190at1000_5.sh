#!/bin/bash
#SBATCH -J "pMo_190at1000_5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.pMo_190at1000_5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.pMo_190at1000_5

printf "\nJob finished!\n"
date
