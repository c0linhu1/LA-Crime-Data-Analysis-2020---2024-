"""
Colin Hui and Tanav Appapogu
DS2500
Due: April 15th, 2025

Final Project
"""

# importing matplotlib so I can plot
import matplotlib.pyplot as plt

import csv

# creating filename to refer to
FILENAME = "Crime_Data_from_2020_to_Present.csv"

# creating constant for the column index for the date the crime occured
DATE_OCC_IDX = 2

# creating constant for the column index for the date the crime was recorded
DATE_REP_IDX = 1

# creating constant for the column index for the type(part) of crime
PART_IDX = 7

# creating constant for the column index for the crime code of the crime
CRIME_CDE_IDX = 8

# define region boundaries as a constant (categorizing each region by
# using approximate latitude and longititude minimums and maximums)
REGION_BOUNDS = {
    'Central LA': {'lat_range': [34.025, 34.075], 'lon_range': [-118.293,
                                                                -118.243]},
    'West LA': {'lat_range': [34.030, 34.080], 'lon_min': [-118.493,
                                                           -118.420]},
    'East LA': {'lat_min': [34.020, 34.065], 'lon_min': [-118.202,
                                                         -118.150]},
    'South LA': {'lat_min': [33.900, 34.030], 'lon_min': [-118.320,
                                                          -118.260]},
    'San Fernando Valley': {'lat_min': [34.160, 34.340],
                            'lon_min': [-118.600, -118.400]},
    'San Gabriel Valley': {'lat_min': [34.045, 34.160],
                           'lon_min': [-118.100, -117.880]},
    'Beach Cities': {'lat_min': [33.900, 34.040],
                     'lon_min': [-118.510, -118.460]}
}


def read_data(filename):
    """
    Parameters:
    - 'filename': (string with the name of the file)
    Returns: a list of strings, coming from the relevant row in the file
    Does: opens and reads the csv file and stores
    data in 2d list
    """

    # create an empty list to store the dataset in
    data = []

    # open the file using 'filename' (parameter)
    with open(filename, 'r', encoding='utf-8', errors='replace') as infile:
        # initialize 'csvfile' (CSV reader object)
        csvfile = csv.reader(infile)

        # iterature through each row of the file
        for row in csvfile:
            # append each row of the file into an empty list
            data.append(row)

            # returning the finalized data in a 2d list
    return data


def read_data_col(lst, category_name):
    """
    Parameters:
    - 'lst': (2d list of strings)
    - 'category_name': (string)
    Returns: a list of strings
    Does: read the data from the file and it will create a list containing
    specific data according to the assigned category
    """

    # creating an empty list string)
    LST = []

    # intializing a variable to keep track of wanted column index
    col_idx = 0

    # looping through header row
    for category_idx in range(len(lst[0])):
        # if a category in the header row matches our wanted column name,
        # assign that category index to our 'col_idx' variable
        if lst[0][category_idx] == category_name:
            col_idx = category_idx

            # looping through the data list now and appending each value
    # that corresponds to our category_name (skipping the first header row)
    for i in range(1, len(lst)):
        LST.append(lst[i][col_idx])

    # returning finalized list of values corresponding to given category
    return LST


def convert_to_int(lst):
    """
    Parameters:
    - 'lst': (list of strings)
    Returns: list of ints
    Does: Converts list of strings to list of ints
    """
    # creating a list to convert a list of strings to a list of ints
    clean_lst = []

    # iterating through the list of strings, 'lst' (parameter)
    for item in lst:
        # for every non-empty string in 'lst', convert to int and append to
        # the new int list, 'clean_lst'
        if item != "":
            clean_lst.append(int(item))

    # returning the finalized 'clean_lst' which is now a list of ints
    return clean_lst


def convert_to_float(lst):
    """
    Parameters:
    - 'lst': (list of strings)
    Returns: list of floats
    Does: Converts list of strings to list of floats
    """
    # creating a list to convert a list of strings to a list of floats
    clean_lst = []

    # iterating through the list of strings, 'lst' (parameter)
    for item in lst:
        # for every non-empty and 0 value string in 'lst', convert to
        # float and append to the new float list, 'clean_lst'
        if item != "" and item != "0":
            clean_lst.append(float(item))

    # returning the finalized 'clean_lst' which is now a list of floats
    return clean_lst


def no_repetition(lst):
    """
    Parameters:
    - 'lst': (list of ints)
    Returns: list of ints
    Does: Creates a list of crime codes where there are no
    repeating crime codes
    """
    # create a list where there will be no repetitions of codes
    no_rep = []

    # iterate through each element in the list s
    for crime in lst:
        # reset 'same' for each new 'crime'
        same = False

        # check if 'crime' is already in 'no_rep'
        for i in no_rep:
            if crime == i:
                # mark as duplicate and stop checking further
                same = True
                break

        # only add 'crime' to 'no_rep' if it's not already there
        if same == False:
            no_rep.append(crime)

    # returning the finalized 'no_rep' which is now a list with no
    # crime code repetitions
    return no_rep


def count_crimes(total_list, no_repetition_list):
    """
    Parameters:
    - 'total_list': (list of ints)
    - 'no_repetition_list': (list on ints)
    Returns: list of ints
    Does: Creates a list that counts each crime code and puts its count in a
    list
    """
    # creating a list to count each repetition in the 'total_list'
    count_list = []

    # iterating through the 'no_repitition_list'
    for crime in no_repetition_list:
        # creating count variabe to count the number of repititions
        # occur through each iteration - resets back to 0 after looping
        # through 'total_list'
        count = 0
        # iterating through 'total_list'
        for i in total_list:
            # if there is a repitition, increment 'count' by 1
            if crime == i:
                count += 1
        # once the count variable is finalized, append 'count' to the
        # 'count_list'
        count_list.append(count)

    # returning the finalized 'count_list' which is a list that counts
    # the number of time each crime occurs
    return count_list


def location_scatterplot(lon, lat):
    """
    Parameters:
    - 'lon': (list of floats)
    - 'lat': (list of floats)
    Returns: nothing
    Does: Creates a scatterplot based off the given lists (lon, lat)
    """

    # creating scatter plot of longitude and latitude (making
    # transparency (alpha) and marker size (s) small in order to make
    # points easier to see in a vast data set
    plt.scatter(lon, lat, color="blue", marker=".", alpha=0.1, s=1)

    # creating matching x and y labels
    plt.xlabel("Longitude Coordinates")
    plt.ylabel("Latitude Coordinates")

    # creating appropriate title for scatterplot
    plt.title("Coordinates of Reported Crimes in Los Angeles (2020 - 2024)")

    # creating a grid for the scatterplot
    plt.grid(True)

    # showing the scatterplot
    plt.show()


def crime_types_dict(data, date_idx):
    """
    Parameters:
    - 'data': (list of strings)
    - 'date_idx': (the index of the column we want to refer to (int))
    Returns: a dictionary with keys (strings) and values (ints)
    Does: assigns each Part 1 and Part 2 Crimes to the year those crimes
    were committed
    """

    # initializing the dictionary for each year with empty lists
    dct = {
        "2020": [], "2021": [], "2022": [], "2023": [], "2024": []
    }

    # loop through the data rows (skipping the header)
    for row in data[1:]:
        # check if the date column contains the year,
        # then append the part index value (part 1/2)
        date = row[date_idx]
        if "2020" in date:
            dct["2020"].append(row[PART_IDX])
        elif "2021" in date:
            dct["2021"].append(row[PART_IDX])
        elif "2022" in date:
            dct["2022"].append(row[PART_IDX])
        elif "2023" in date:
            dct["2023"].append(row[PART_IDX])
        elif "2024" in date:
            dct["2024"].append(row[PART_IDX])

    # looping through the dictionary and replacing the lists for each key
    # with a new list of the counts of part 1 and part 2 crimes
    for key, value_lst in dct.items():
        # creating temporary part variables to count how many of each
        # type of crime occured each year
        part1 = 0
        part2 = 0

        # looping through the list of part 1 and part 2 crimes for each key
        for value in value_lst:
            # counting the part1 and part 2 crimes for each year
            if value == '1':
                part1 += 1
            else:
                part2 += 1
        # replacing the list for each key (year) with a count list
        # [Part 1 count, Part 2 count]
        dct[key] = [part1, part2]

    # returning finished dictionary describing the number of part 1 and
    # part 2 crimes that occured for each recorded year
    return dct


def crime_type_barplot(dct, date_idx):
    """
    Parameters:
    - 'dct': dictionary where keys are years (strings) and values are lists
           containing counts [Part 1 count, Part 2 count]
    Returns: nothing
    Does: creates a bar plot with two bars (Part 1 and Part 2 crimes) for
    each year, showing all the years on one graph for comparison.
    """
    # extracting the years and crime counts from the dictionary
    years = list(dct.keys())
    # looping through each element in the lists of each year for the
    # part 1 and part 2 counts
    part1_counts = [dct[year][0] for year in years]
    part2_counts = [dct[year][1] for year in years]

    # setting up bar plot parameters
    bar_width = 0.35
    # creating the x-axis positions for the years
    num_years = len(years)
    x_positions = range(num_years)

    # creating the plot
    # 'fig' represents the Figure object which acts as container which
    # contains everything related to visualization
    # 'ax' represents the Axes object - this is where the barplots are drawn
    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot Part 1 crimes
    ax.bar(
        # x-coordinates for part 1 crime bar
        [x - bar_width / 2 for x in x_positions],
        # the list of heights (crimes) for part 1 crimes
        part1_counts,
        # each subplot width
        bar_width,
        # creating an appropriate label for the part 1 subplots
        label="Part 1 Crimes",
        # creating a color for part 1 crimes
        color='blue'
    )

    # Plot Part 2 crimes
    ax.bar(
        # x-coordinates for part 2 crime bar
        [x + bar_width / 2 for x in x_positions],
        # the list of heights (crimes) for part 1 crimes
        part2_counts,
        # each subplot width
        bar_width,
        # creating an appropriate label for the part 2 subplots
        label="Part 2 Crimes",
        # creating a color for part 2 crimes
        color='orange'
    )

    # adding appropriate labels, title, and legend
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Crimes")

    # creating a different title based off of category (column index)
    if date_idx == DATE_REP_IDX:
        ax.set_title("Crime Counts Reported by Year and Type")
    elif date_idx == DATE_OCC_IDX:
        ax.set_title("Crime Counts Occured by Year and Type")
    else:
        ax.set_title("Crime Counts by Year and Type")

    # setting the x-axis labels in between the two subplots
    ax.set_xticks(x_positions)
    ax.set_xticklabels(years)

    # creating a legend to display the labels
    ax.legend()

    # Display the plot
    plt.show()


def frequent_crime_code_dict(codes, code_count, data):
    """
    Parameters:
    - 'code': (list of ints)
    - 'code_count': (list of ints)
    Returns: a dictionary with keys (ints) and values (dictionary)
    The dictionaries in the values would have keys (ints) and values (ints)
    Does: creates a dictionary with the keys as the 5 crime codes with the
    greatest frequencies, the values being dictionaries. For these
    dictionaries the keys will be each year from 2020-2024 and the values
    will be the frequency of each crime code for each year
    """
    # initializing an empty dictionary to store the final results into
    crime_code_dct = {}

    # creating a dictionary for yearly frequencys of the selected codes
    years_dict = {
        "2020": 0, "2021": 0, "2022": 0, "2023": 0, "2024": 0
    }

    # idntifying the top 5 most frequent codes
    for i in range(5):
        # finding the index of the current most frequent crime code
        max_idx = code_count.index(max(code_count))

        # assigning a copy of 'years_dict' to the values of the keys of
        # the empty dictionary (the top 5 most frequent crime codes)
        # making a copy because dictiionaries are mutable objects
        crime_code_dct[codes[max_idx]] = years_dict.copy()

        # setting frequency of chosen code to -1 so it wont be chosen again
        code_count[max_idx] = -1

    # populating the yearly frequencies for each of the top 5 crime codes
    # iterating through dataset (skipping 1st row (categories))
    for row in data[1:]:
        # iterating through the top crime codes in 'crime_code_dct'
        for key, value in crime_code_dct.items():
            # iterating through each year in the nested dictionary
            for value_key in value:
                # checking to see if the year exists in the current row's date
                if value_key in row[DATE_OCC_IDX]:
                    # checking to see if the crime code in the dictionary
                    # and the crime code in the current row matches
                    if key == int(row[CRIME_CDE_IDX]):
                        # incrementing the count by 1 for the respective year
                        value[value_key] += 1

    # returning the finalized dictionary
    return crime_code_dct


def crime_code_line_graph(freq_crime_dict):
    """
    Parameters:
    - 'freq_crime_dict': dictionary where keys are crime codes (ints) and
    values are dictionaries containing yearly counts of those codes.
    Returns: nothing
    Does: creates a labeled line graph of the yearly (2020 - 2024) crime
    counts of the 5 most frequent crime codes
    """
    # extract the years (x-axis) from the first item's values using the
    # list, keys, and values functions
    years = list(list(freq_crime_dict.values())[0].keys())

    # creating a new figure for the graph
    plt.figure(figsize=(10, 6))

    # Plot each crime code as a separate line
    # looping through keys and values of 'freq_crime_dict'
    for crime_code, yearly_data in freq_crime_dict.items():
        # extracting yearly counts for the crime code
        counts = [yearly_data[year] for year in years]

        # plotting the line for the current crime code with years on the
        # x axis and the crime counts on the y-axis
        # using an f string to access and print 'crime_code' value
        # each iteration
        plt.plot(years, counts, marker='o', label=f"Crime Code {crime_code}")

    # adding appropriate labels, title, and legend
    plt.xlabel("Year")
    plt.ylabel("Crime Count")
    plt.title("Crime Count Trends for Top 5 Crime Codes (2020-2024)")
    plt.legend(title="Crime Codes")

    # creating a grid for better readability
    plt.grid(True)

    # displaying the graph
    plt.show()


def main():
    # creating a 2d list of the data in the csv file
    data = read_data(FILENAME)

    # creating a list of all the latitudes where the crimes were recorded
    latitude_list_str = read_data_col(data, "LAT")
    latitude_list_float = convert_to_float(latitude_list_str)

    # creating a list of all the longitudes where the crimes were recorded
    longitude_list_str = read_data_col(data, "LON")
    longitude_list_float = convert_to_float(longitude_list_str)

    # creating a scatterplot based off of the longitudes and latitudes
    # of all the crimes that were recorded in the dataset
    location_scatterplot(longitude_list_float, latitude_list_float)

    # creating a dictionary of the the count of each crime type and when
    # each crime was reported based on year
    crime_reported_dct = crime_types_dict(data, DATE_REP_IDX)
    crime_type_barplot(crime_reported_dct, DATE_REP_IDX)

    # creating a dictionary of the the count of each crime type and when
    # each crime occured based on year
    crime_occured_dct = crime_types_dict(data, DATE_OCC_IDX)
    crime_type_barplot(crime_occured_dct, DATE_OCC_IDX)

    # creating a list of strings -> ints of all the corresponding crime
    # codes to all the crimes recorded in the csv file
    crime_code_list_str = read_data_col(data, "Crm Cd")
    crime_code_list_int = convert_to_int(crime_code_list_str)

    # creating a list where the crime codes dont repeat - a list of all
    # unique crime codes
    no_repetition_crime_list = no_repetition(crime_code_list_int)

    # counting how many times each crime occured based on crime code
    crime_count_list = count_crimes(crime_code_list_int,
                                    no_repetition_crime_list)

    # creating a dictionary to represent the count of the top 5 most
    # frequent crime codes every year
    yearly_crime_count_dct = frequent_crime_code_dict(no_repetition_crime_list,
                                                      crime_count_list, data)
    # creating a line graph for the yearly crime counts of the 5 most
    # frequent crime codes
    crime_code_line_graph(yearly_crime_count_dct)


main()