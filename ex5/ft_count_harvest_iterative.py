# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: fbendnan <fbendnan@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/01/05 23:12:29 by fbendnan          #+#    #+#              #
#    Updated: 2026/01/05 23:12:30 by fbendnan         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    n = int(input("Days until harvest: "))
    i = 0
    while i < n:
        print("Day", i + 1)
        i += 1
    print("Harvest time!")

# ft_count_harvest_iterative()