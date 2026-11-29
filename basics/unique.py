import numpy as np
survey_array = np.array(['bueno','bueno','bueno','malo','excelente'
                         ,'regular','regular','Muy malo'])
print(np.unique(survey_array))

unique_elements, count = np.unique(survey_array, return_counts=True)
print(f'{unique_elements} | {count}')

