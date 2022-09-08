#!/bin/bash
#SBATCH -J "oneVac5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.oneVac5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.oneVac5

printf "\nJob finished!\n"
date
