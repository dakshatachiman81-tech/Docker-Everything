# Pull Base Image
FROM eclipse-temurin:17-jdk

# Set the working directory inside the container
WORKDIR /app

# Copy the Java source file into the container
COPY HelloDocker.java .

# Compile the Java source file
RUN javac HelloDocker.java

# Set the command to run the Java application
CMD ["java", "HelloDocker"]

