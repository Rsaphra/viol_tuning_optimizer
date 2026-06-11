
from itertools import permutations

class ViolTuning:
    def __init__(self, tuning:str):
        ##this interval map essentially converts the character representation from the tuning to the total number
        ## of half steps that are contained (i.e. 'e' means it is a minor third, AKA 4 half steps)
        self.interval_map = {'a':0,
                           'b':1,
                           'c':2,
                           'd':3,
                            'e':4,
                           'f':5,
                           'g':6,
                            'h':7,
                           'i':8}
        ## The tuning passed in will be the 5 letter indication of the interval between each string
        ## where leftmost is top and rightmost is bottom, in order
        self.tuning = tuning
        self.no_of_strings = len(tuning) + 1
        ## relationship distances here is a dictionary where the keys inside are going to be another tuning
        ## and the value is going to be the total distance (i.e. amount of retuning that must be done to match)
        self.relationship_distances = {}
        ## The string_pitches attribute is a way of storing the absolute pitches as integers for comparison
        self.string_pitches = self.create_string_pitches()

    def set_relationship_distance(self, other_tuning, distance_val:int):
        """
        This method is so that we can assign the key-values in the relationship distances attribute by just calling
        it on the object. This is a scope thing since when we determine_difference, we want to be able to
        set all the newly known relationship for both objects

        Parameters:
        -----------
        other_tuning:ViolTuning
            Another instance of the ViolTuning object that will be the key value for the dict
        distance_val:int
            the distance (total number of half step changes) that occur when switching tunings
        """
        self.relationship_distances[other_tuning] = distance_val

    def create_string_pitches(self):
        """
            This method is intended to convert the tuning (eg. ffefh) into a 6 value list
            where each element of the list is an integer representing the pitch of that string
            This is necessary when we want to be able to compare the tunings and find the "distances" between
        """
        curr_pitch = 0 ## we initialize the current pitch as 0, and then add to and assign it for each string
        string_pitches = [0]
        for i in range(self.no_of_strings-1): ## it'll be # of strings minus 1 since we already know the first string is 0
            interval_gap = self.interval_map[self.tuning[i]]
            string_pitches.append(curr_pitch+interval_gap)
            curr_pitch += interval_gap
        print(string_pitches)
        return string_pitches

    def determine_difference(self, other_tuning):
        """
        This method will determine the distance between this tuning and the other tuning passed in.
        The "distance" will be an integer representing the total amount of half-steps that must be retuned.
        Ultimately, that will be stored as a key-value pair in the relationship_distances attribute of the
        current object

        Paramters:
        ----------
        other_tuning: ViolTuning
            This will be another instance of the ViolTuning object. It will be the compared one
        """
        ## so we don't duplicate work, if it's already there, just go ahead and cancel it
        if other_tuning.tuning in self.relationship_distances.keys():
            print(f'Tuning {other_tuning.tuning} is already stored in the relationship dictionary')
            return None
        ## if the tuning passed in is the same as this objects, then we just skip it instead of creating a 0
        if other_tuning.tuning == self.tuning:
            print(f'Tuning {self.tuning} is the same.')
        ## quick check to make sure that the tunings actually have the same number of strings
        if self.no_of_strings != other_tuning.no_of_strings:
            print('Different number of strings found. Tuning comparison impossible')
            return None

        these_pitches = self.string_pitches
        other_pitches = other_tuning.string_pitches
        total_distance = 0 ## distance here refers to the number of half step differences amongst all strings
        for i in range(6):
            string_1, string_2 = these_pitches[i], other_pitches[i]
            distance = abs(string_1 - string_2)
            total_distance += distance
        print(total_distance)
        ## now we actually want to assign the difference to BOTH objects, since the distance is the same either way
        ## NOTE: we the keys in the relationship distance dict are going to be the object itself
        self.set_relationship_distance(other_tuning, total_distance)
        other_tuning.set_relationship_distance(self, total_distance)

        
