#!/bin/bash
#SBATCH -J "fiveVac4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.fiveVac4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.fiveVac4

printf "\nJob finished!\n"
date
