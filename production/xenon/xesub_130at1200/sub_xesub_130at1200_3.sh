#!/bin/bash
#SBATCH -J "xesub_130at1200_3"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xesub_130at1200_3 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xesub_130at1200_3

printf "\nJob finished!\n"
date
