# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: fbendnan <fbendnan@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/01/05 23:12:18 by fbendnan          #+#    #+#              #
#    Updated: 2026/01/05 23:12:19 by fbendnan         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_harvest_total():
    d1 = input("Day 1 harvest: ")
    d2 = input("Day 2 harvest: ")
    d3 = input("Day 3 harvest: ")
    t = int(d1) + int(d2) + int(d3)
    print("Total harvest: ", t)

# ft_harvest_total()