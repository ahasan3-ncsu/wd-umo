#!/bin/bash
#SBATCH -J "150at12h1"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]

date
pwd
printf "\n[[ in.150at12h1 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.150at12h1

printf "\nJob finished!\n"
date
