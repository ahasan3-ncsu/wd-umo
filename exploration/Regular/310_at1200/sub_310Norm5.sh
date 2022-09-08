#!/bin/bash
#SBATCH -J "310Norm5"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH --exclude node0[14-58]

date
pwd
printf "\n[[ in.310Norm5 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.310Norm5

printf "\nJob finished!\n"
date
