#!/bin/bash
#SBATCH -J "pMo_120at1000_4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.pMo_120at1000_4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.pMo_120at1000_4

printf "\nJob finished!\n"
date
