#!/bin/bash
#SBATCH -J "7mo_310at1000_5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.7mo_310at1000_5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.7mo_310at1000_5

printf "\nJob finished!\n"
date
