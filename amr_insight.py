import csv
import matplotlib.pyplot as plt #type: ignore


def load_data(filename):
    data = []

    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                data.append(row)

        return data

    except FileNotFoundError:
        print("Error: CSV file not found.")
        return []


def view_dataset(data):
    print("\n--- AMR Dataset ---")

    for row in data:
        print(
            row["patient_id"],
            row["age"],
            row["gender"],
            row["bacteria"],
            row["sample_type"],
            row["antibiotic"],
            row["result"],
            sep=" | "
        )


def count_values(data, column_name):
    counts = {}

    for row in data:
        value = row[column_name]

        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1

    return counts


def print_counts(title, counts):
    print("\n---", title, "---")

    for item, count in counts.items():
        print(item + ":", count)


def most_common_bacteria(data):
    bacteria_counts = count_values(data, "bacteria")

    most_common = ""
    highest_count = 0

    for bacteria, count in bacteria_counts.items():
        if count > highest_count:
            highest_count = count
            most_common = bacteria

    print("\n--- Most Common Bacteria ---")
    print("Most common bacteria:", most_common)
    print("Number of cases:", highest_count)

def most_resistant_bacteria(data):
    resistant_counts = {}

    for row in data:
        bacteria = row["bacteria"]
        result = row["result"]

        if result == "Resistant":
            if bacteria in resistant_counts:
                resistant_counts[bacteria] += 1
            else:
                resistant_counts[bacteria] = 1

    most_resistant = ""
    highest_resistant = 0

    for bacteria, count in resistant_counts.items():
        if count > highest_resistant:
            highest_resistant = count
            most_resistant = bacteria

    print("\n--- Most Resistant Bacteria ---")
    print("Most resistant bacteria:", most_resistant)
    print("Resistant cases:", highest_resistant)

    if highest_resistant >= 3:
        print("Interpretation: This organism may need close clinical monitoring.")
    else:
        print("Interpretation: Resistance is present but not highly dominant in this dataset.")

def resistance_percentage(data):
    total = len(data)
    resistant_count = 0

    for row in data:
        if row["result"] == "Resistant":
            resistant_count += 1

    percentage = (resistant_count / total) * 100

    print("\n--- Overall Resistance Percentage ---")
    print("Total records:", total)
    print("Resistant records:", resistant_count)
    print("Resistance percentage:", round(percentage, 2), "%")

    if percentage >= 60:
        print("Interpretation: High antibiotic resistance burden detected.")
    elif percentage >= 30:
        print("Interpretation: Moderate antibiotic resistance burden detected.")
    else:
        print("Interpretation: Low antibiotic resistance burden detected.")


def most_effective_antibiotic(data):
    sensitive_counts = {}

    for row in data:
        antibiotic = row["antibiotic"]
        result = row["result"]

        if result == "Sensitive":
            if antibiotic in sensitive_counts:
                sensitive_counts[antibiotic] += 1
            else:
                sensitive_counts[antibiotic] = 1

    best_antibiotic = ""
    highest_sensitive = 0

    for antibiotic, count in sensitive_counts.items():
        if count > highest_sensitive:
            highest_sensitive = count
            best_antibiotic = antibiotic

    print("\n--- Most Effective Antibiotic ---")
    print("Most effective antibiotic:", best_antibiotic)
    print("Sensitive cases:", highest_sensitive)


def sample_type_trend(data):
    sample_counts = count_values(data, "sample_type")
    print_counts("Sample Type Infection Trend", sample_counts)


def gender_trend(data):
    gender_counts = count_values(data, "gender")
    print_counts("Gender-wise Infection Trend", gender_counts)

def save_report(data):
    total = len(data)
    resistant_count = 0

    for row in data:
        if row["result"] == "Resistant":
            resistant_count += 1

    resistance_rate = (resistant_count / total) * 100

    bacteria_counts = count_values(data, "bacteria")
    sample_counts = count_values(data, "sample_type")
    gender_counts = count_values(data, "gender")

    most_common = ""
    highest_count = 0

    for bacteria, count in bacteria_counts.items():
        if count > highest_count:
            highest_count = count
            most_common = bacteria

    resistant_bacteria_counts = {}

    for row in data:
        if row["result"] == "Resistant":
            bacteria = row["bacteria"]

            if bacteria in resistant_bacteria_counts:
                resistant_bacteria_counts[bacteria] += 1
            else:
                resistant_bacteria_counts[bacteria] = 1

    most_resistant = ""
    highest_resistant = 0

    for bacteria, count in resistant_bacteria_counts.items():
        if count > highest_resistant:
            highest_resistant = count
            most_resistant = bacteria

    with open("amr_final_report.txt", "w") as file:
        file.write("AMR INSIGHT - FINAL ANALYTICAL REPORT\n")
        file.write("====================================\n\n")

        file.write("Total clinical records: " + str(total) + "\n")
        file.write("Resistant records: " + str(resistant_count) + "\n")
        file.write("Overall resistance rate: " + str(round(resistance_rate, 2)) + "%\n\n")

        file.write("Most common bacteria: " + most_common + "\n")
        file.write("Number of cases: " + str(highest_count) + "\n\n")

        file.write("Most resistant bacteria: " + most_resistant + "\n")
        file.write("Resistant cases: " + str(highest_resistant) + "\n\n")

        file.write("Sample type trend:\n")
        for sample, count in sample_counts.items():
            file.write("- " + sample + ": " + str(count) + "\n")

        file.write("\nGender-wise infection trend:\n")
        for gender, count in gender_counts.items():
            file.write("- " + gender + ": " + str(count) + "\n")

        file.write("\nInterpretation:\n")
        file.write("This report analyzes antibiotic resistance patterns from clinical microbiology-style data.\n")
        file.write("It identifies common bacteria, resistance burden, resistant organisms, and infection trends.\n")

        if resistance_rate >= 60:
            file.write("The dataset shows a high antibiotic resistance burden.\n")
        elif resistance_rate >= 30:
            file.write("The dataset shows a moderate antibiotic resistance burden.\n")
        else:
            file.write("The dataset shows a low antibiotic resistance burden.\n")

    print("\nReport saved successfully as amr_final_report.txt")

def final_report(data):
    print("\n==============================")
    print(" FINAL AMR ANALYTICAL REPORT")
    print("==============================")

    most_common_bacteria(data)
    most_resistant_bacteria(data)
    resistance_percentage(data)
    most_effective_antibiotic(data)
    sample_type_trend(data)
    gender_trend(data)

    print("\nInterpretation:")
    print("This report shows antibiotic resistance patterns from clinical microbiology-style data.")
    print("It can help identify common bacteria, resistance burden, effective antibiotics, and infection trends.")

def show_charts(data):
    bacteria_counts = count_values(data, "bacteria")
    sample_counts = count_values(data, "sample_type")
    result_counts = count_values(data, "result")

    # Chart 1: Bacteria frequency
    plt.figure()
    plt.bar(bacteria_counts.keys(), bacteria_counts.values())
    plt.title("Bacteria Frequency")
    plt.xlabel("Bacteria")
    plt.ylabel("Number of Cases")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

    # Chart 2: Antibiotic result distribution
    plt.figure()
    plt.bar(result_counts.keys(), result_counts.values())
    plt.title("Antibiotic Sensitivity Result Distribution")
    plt.xlabel("Result")
    plt.ylabel("Number of Cases")
    plt.tight_layout()
    plt.show()

    # Chart 3: Sample type infection trend
    plt.figure()
    plt.bar(sample_counts.keys(), sample_counts.values())
    plt.title("Sample Type Infection Trend")
    plt.xlabel("Sample Type")
    plt.ylabel("Number of Cases")
    plt.tight_layout()
    plt.show()

def main():
    data = load_data("amr_data.csv")

    if not data:
        print("No data available.")
        return

    while True:
        print("\n==============================")
        print(" AMR Insight")
        print(" Antibiotic Resistance Analyzer")
        print("==============================")
        print("1. View dataset")
        print("2. Most common bacteria")
        print("3. Most resistant bacteria")
        print("4. Overall resistance percentage")
        print("5. Most effective antibiotic")
        print("6. Sample type trend")
        print("7. Gender-wise infection trend")
        print("8. Generate final report")
        print("9. Save final report as text file")
        print("10. Show analytical charts")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_dataset(data)

        elif choice == "2":
            most_common_bacteria(data)

        elif choice == "3":
            most_resistant_bacteria(data)

        elif choice == "4":
            resistance_percentage(data)

        elif choice == "5":
            most_effective_antibiotic(data)

        elif choice == "6":
            sample_type_trend(data)

        elif choice == "7":
            gender_trend(data)

        elif choice == "8":
            final_report(data)
        
        elif choice == "9":
            save_report(data)

        elif choice == "10":
         show_charts(data)
 
        elif choice == "11":
         print("Thank you for using AMR Insight.")
         break


main()