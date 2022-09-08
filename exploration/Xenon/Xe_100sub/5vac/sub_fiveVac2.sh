#!/bin/bash
#SBATCH -J "fiveVac2"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.fiveVac2 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.fiveVac2

printf "\nJob finished!\n"
date
