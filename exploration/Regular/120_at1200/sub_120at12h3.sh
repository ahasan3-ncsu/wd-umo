#!/bin/bash
#SBATCH -J "120at12h3"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]

date
pwd
printf "\n[[ in.120at12h3 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.120at12h3

printf "\nJob finished!\n"
date
