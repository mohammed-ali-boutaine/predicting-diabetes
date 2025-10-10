import matplotlib.pyplot as plt
import seaborn as sns

def display_distribution(dataframe) :
    """
    Display histograms with KDE for all columns in the dataframe.
    Arranges plots in a grid with 3 plots per row.
    """
    columns = list(dataframe.columns)
    n_cols = 3
    n_rows = (len(columns) + n_cols - 1) // n_cols  
    plt.figure(figsize=(5 * n_cols, 5 * n_rows))

    for i, col in enumerate(columns, 1):
        plt.subplot(n_rows, n_cols, i)
        sns.histplot(dataframe[col], bins=30, kde=True, color="skyblue")
        plt.title(f"{col}")
        plt.xlabel("")
        plt.ylabel("")

    plt.tight_layout()
    plt.show()


def display_outliers(dataframe):
    """
    Display boxplots for all columns in the dataframe to identify outliers.
    Arranges plots in a grid with 3 plots per row.
    """
    columns = list(dataframe.columns)
    n_cols = 3
    n_rows = (len(columns) + n_cols - 1) // n_cols

    plt.figure(figsize=(5 * n_cols, 5 * n_rows))

    for i, col in enumerate(columns, 1):
        plt.subplot(n_rows, n_cols, i)
        sns.boxplot(y=dataframe[col])
        plt.title(f"{col}")

    plt.tight_layout()
    plt.show()


def display_correlation(df):
    """
    Display a heatmap of the correlation matrix for the dataframe.
    """
    plt.figure(figsize=(10, 8))
    corr = df.corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", square=True, cbar_kws={"shrink": .8})
    plt.title("Correlation Matrix")
    plt.show()