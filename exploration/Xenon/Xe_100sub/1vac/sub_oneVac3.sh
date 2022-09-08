#!/bin/bash
#SBATCH -J "oneVac3"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.oneVac3 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.oneVac3

printf "\nJob finished!\n"
date
