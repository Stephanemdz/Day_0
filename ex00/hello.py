ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}
#your code here

# 1
ft_list.append("World!")
# 2
p = "France!"
ft_tuple = ft_tuple[:1] + (p,) + ft_tuple[2:]
# 3
ft_set.remove("tutu!")
ft_set.add("Paris!")
# 4
ft_dict["Hello"] = "42Paris!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
