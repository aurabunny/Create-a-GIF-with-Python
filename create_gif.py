import imageio.v3 as iio

filenames = ['team-pic1.png', 'team-pic2.png']  # List of image filenames
images = []

for filename in filenames:
    images.append(iio.imread(filename))  # Read each image and append to the list

iio.imwrite('team.gif', images, duration = 500, loop = 0)  # Create the GIF with a 500ms delay between frames repeat forever


filenames = ['auri-1.png', 'auri-2.png']  # List of image filenames
images = []

for filename in filenames:
    images.append(iio.imread(filename))  # Read each image and append to the list

iio.imwrite('auri.gif', images, duration = 500, loop = 0)  # Create the GIF with a 500ms delay between frames repeat forever