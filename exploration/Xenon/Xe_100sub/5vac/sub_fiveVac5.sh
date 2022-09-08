#!/bin/bash
#SBATCH -J "fiveVac5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.fiveVac5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.fiveVac5

printf "\nJob finished!\n"
date
