#!/bin/bash
#SBATCH -J "xevac_120at1200_2"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xevac_120at1200_2 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xevac_120at1200_2

printf "\nJob finished!\n"
date
