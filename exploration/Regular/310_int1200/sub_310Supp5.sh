#!/bin/bash
#SBATCH -J "310Supp5"
#SBATCH -N 1
#SBATCH -n 64
#PBS -p gradq

date
pwd
printf "\n[[ in.310Supp5 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.310Supp5

printf "\nJob finished!\n"
date
