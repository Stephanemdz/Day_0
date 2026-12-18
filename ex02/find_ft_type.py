"""exo02"""

from typing import Any
def all_thing_is_obj(object: Any) -> int:
    if type(object)==str:
        print(f"{object} is in the kitcken : {type(object)}")
    elif type(object)==list:
        print(f"List : {type(object)}")
    elif type(object)==tuple:
        print(f"tuple : {type(object)}")
    elif type(object)==set:
        print(f"set : {type(object)}")
    elif type(object)==dict:
        print(f"dict : {type(object)}")
    elif type(object)==list:
        print(f"List : {type(object)}")
    else :
        print (f"type not found")
    return 42;

ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}
(all_thing_is_obj(ft_list))
all_thing_is_obj(ft_tuple)
all_thing_is_obj(ft_set)
all_thing_is_obj(ft_dict)
(all_thing_is_obj("Brian"))
(all_thing_is_obj("Toto"))
all_thing_is_obj(10)
