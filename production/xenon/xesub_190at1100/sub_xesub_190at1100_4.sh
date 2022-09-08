#!/bin/bash
#SBATCH -J "xesub_190at1100_4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xesub_190at1100_4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xesub_190at1100_4

printf "\nJob finished!\n"
date
