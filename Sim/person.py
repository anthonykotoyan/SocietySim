import random
import os
import util


class Person:
    NUM_INTERESTS = 5
    ALL_PEOPLE = []


    def __init__(self):
        self.name = util.name_generator(1,5)
        self.__initInterests()


        Person.ALL_PEOPLE.append(self)


    def __initConnections(self):
        self.connections = []

    def __initInterests(self):
        try:
            script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            interests_file = os.path.join(script_dir, 'interests_list.txt')

            with open(interests_file, 'r') as f:
                all_interests = [line.strip() for line in f.readlines()]
                self.interests = random.sample(all_interests, Person.NUM_INTERESTS)
        except FileNotFoundError:
            self.interests = []
