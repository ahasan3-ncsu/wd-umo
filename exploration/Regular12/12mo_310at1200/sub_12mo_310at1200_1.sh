#!/bin/bash
#SBATCH -J "12mo_310at1200_1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.12mo_310at1200_1 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.12mo_310at1200_1

printf "\nJob finished!\n"
date
