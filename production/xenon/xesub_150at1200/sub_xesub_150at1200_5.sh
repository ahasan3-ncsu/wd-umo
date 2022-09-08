#!/bin/bash
#SBATCH -J "xesub_150at1200_5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.xesub_150at1200_5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.xesub_150at1200_5

printf "\nJob finished!\n"
date
