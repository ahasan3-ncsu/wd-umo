#!/bin/bash
#SBATCH -J "310Supp4"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -A beeler

date
pwd
printf "\n[[ in.310Supp4 ]]\n\n"

mpirun -np 64 /home/ahasan3/bin/lmp -i in.310Supp4

printf "\nJob finished!\n"
date
