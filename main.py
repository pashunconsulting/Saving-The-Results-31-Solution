input_file = open ('clean_data/results.txt')
lines = input_file.readlines ()
input_file.close ()

output_file = open ('raw_data/results.txt', 'w')
error_file = open ('raw_data/errors.txt', 'w')

for line in lines:
    try:
        parts = line.split (',')
        single_result = {
            'year': int (parts [0]),
            'discipline': parts [1].strip (),
            'country': parts [2].strip (),
            'medal_type': parts [3].strip (),
            'number_of_medals': int (parts [4])
        }
        output_file.write (line)
    except:
        error_file.write (line)

output_file.close ()
error_file.close ()
