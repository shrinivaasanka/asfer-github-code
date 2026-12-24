# -----------------------------------------------------------------------------------------
# NEURONRAIN ASFER - Software for Mining Large Datasets
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
# -----------------------------------------------------------------------------------------
# K.Srinivasan
# NeuronRain Documentation and Licensing: http://neuronrain-documentation.readthedocs.io/en/latest/ and https://www.krishna-iresearch.org
# Personal website(research): https://acadpdrafts.readthedocs.io/en/latest/
# -----------------------------------------------------------------------------------------
import numpy as np

def axiom_of_choice_majority_voting(constituencies):
	chosen=[]
	print("set of constituencies:",constituencies)
	for constituency in constituencies:
		randindex=np.random.randint(0,len(constituency))		
		chosen.append(randindex)
	print("chosen indices in each constituency:",chosen)
	choicefunction=np.polyfit(range(len(chosen)),chosen,len(chosen)/2)
	print("choice function polynomial:",choicefunction)
	return (chosen,choicefunction)

if __name__=="__main__":
        chosenrepresentatives=axiom_of_choice_majority_voting([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17],[18,19,20,21,22],[23,24,25],[26,27,28],[29,30]])
