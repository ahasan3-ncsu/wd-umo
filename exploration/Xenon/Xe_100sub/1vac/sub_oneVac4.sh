#!/bin/bash
#SBATCH -J "oneVac4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.oneVac4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.oneVac4

printf "\nJob finished!\n"
date
