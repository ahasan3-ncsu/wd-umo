#!/bin/bash
#SBATCH -J "190at1k2"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]

date
pwd
printf "\n[[ in.190at1k2 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.190at1k2

printf "\nJob finished!\n"
date
