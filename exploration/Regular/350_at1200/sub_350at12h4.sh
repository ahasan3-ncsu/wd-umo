#!/bin/bash
#SBATCH -J "350at12h4"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH -x node0[14-58]

date
pwd
printf "\n[[ in.350at12h4 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.350at12h4

printf "\nJob finished!\n"
date
