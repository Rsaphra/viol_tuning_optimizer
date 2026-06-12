# Lyra Viol Tuning Optimizer
This project was commissioned by David Saphra. The Viola Da Gamba can have multiple tunings. An issue for players is determining the ordering of those tunings if you are performing a concert in order to minimize to total amount of retuning one must do. That is what this program aims to solve.

The basic concept here is that you provide the program with a list of tunings saved in the standard format. An example of this format would be 'ffeff'. 

## A brief explanation of tuning notation

To translate the above example of 'ffeff': we would start on the *D* string, and each letter represents the interval to the next string. So since 'f' is the 5th letter of the alphabet (we start with a=0) it would be an interval of a perfect 4th. So the next string would be an *A* string. And then the next interval is another 'f' (perfect fourth) so the next string is *E*. 
So ultimately, 'ffeff' is actually a representation of the standard viol tuning *DAECGD*.

### Remaining to be done: 
- I still want to build some kind of UI for the kinds of people who would use this. 
- I also would like to change the "distance" criteria, perhaps weighting a string change more so that it would try to change fewer string when it biulds a map. 


### Next Steps:
An interesting place to go from here would be connecting to some kind of repository of music, whether that is a database or a website where pieces in different tunings are housed (as long as there is metadata for the tunings of the pieces) and then providing a user with links to music in similar tunings. This could help for easy discoverability without having to retune the instruments too much. 
