# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: fbendnan <fbendnan@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/01/05 23:12:22 by fbendnan          #+#    #+#              #
#    Updated: 2026/01/05 23:12:23 by fbendnan         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age():
    plant_age = int(input("Enter plant age in days: "))
    if plant_age > 60 :
        print("Plant is ready to harvest!")
    else :
        print("Plant needs more time to grow.")

# ft_plant_age()