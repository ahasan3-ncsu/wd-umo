#!/bin/bash
#SBATCH -J "430Norm1"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]
#SBATCH -A beeler

date
pwd
printf "\n[[ in.430Norm1 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.430Norm1

printf "\nJob finished!\n"
date
