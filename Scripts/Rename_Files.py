import os
import sys

def rename(type_path, group, type):

    # Iterate through each file in the types's directory
    for file in os.listdir(type_path):
        # Create the group, type prefix
        prefix = '_'.join((group, type))

        # Remove .tif from the file name
        numbers = file[:-4]

        # Standardize numbering separation to '_'
        numbers = numbers.replace('-','_')

        # Create a list containing [item_number, sketch_number]
        numbers_list = numbers.split('_')
        numbers_list = numbers_list[-(len(numbers_list)-(len(numbers_list)-2)):]

        # Cast the number '10' to '0'
        numbers_list[0] = numbers_list[0].replace("10", "0")
        numbers_list[1] = numbers_list[1].replace("10", "0")

        # Create the item number, sketch number suffix 
        suffix = '_'.join(numbers_list)

        # Join prefix and suffix
        new_name = '_'.join((prefix, suffix))

        # Re-add .tif to the file name
        new_name = new_name + ".tif"

        # Replace old file name with new, standardized name
        os.replace(os.path.join(type_path, file), os.path.join(type_path, new_name))


if __name__ == '__main__':
    # Path to directory to contain renamed images
    reorganized_directory = sys.argv[1]

    # Create a list containing [groupPath, group] entries
    groupPath_group_pairs = [[os.path.join(reorganized_directory, group), group] for group in os.listdir(reorganized_directory) if os.path.isdir(os.path.join(reorganized_directory, group))]

    # Create a list containing [typePath, group, type] entries
    typePath_group_type_pairs = []
    for groupPath_group_pair in groupPath_group_pairs:
        for type in os.listdir(groupPath_group_pair[0]):
            typePath_group_type_pairs.append([os.path.join(groupPath_group_pair[0], type), groupPath_group_pair[1], type])

    # Call rename for each [typePath, group, type] entry in typePath_group_type_pairs
    for typePath_group_type_pair in typePath_group_type_pairs:
        rename(typePath_group_type_pair[0], typePath_group_type_pair[1], typePath_group_type_pair[2])