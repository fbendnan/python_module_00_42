# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: fbendnan <fbendnan@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/01/05 23:12:26 by fbendnan          #+#    #+#              #
#    Updated: 2026/01/05 23:12:27 by fbendnan         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    d = int(input("Days since last watering: "))
    if d > 2 :
        print("Water the plants!")
    else :
        print("Plants are fine")

# ft_water_reminder()