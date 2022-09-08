#!/bin/bash
#SBATCH -J "xeint_120at1000_1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xeint_120at1000_1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xeint_120at1000_1

printf "\nJob finished!\n"
date
