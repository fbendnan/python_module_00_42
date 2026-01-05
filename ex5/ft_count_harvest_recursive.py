# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: fbendnan <fbendnan@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/01/05 23:12:34 by fbendnan          #+#    #+#              #
#    Updated: 2026/01/05 23:12:35 by fbendnan         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))
    def rec(day):
        if day > n :
            return
        print("Day :", day)
        rec(day + 1)
    rec(1)

# ft_count_harvest_recursive()