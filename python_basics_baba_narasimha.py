{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMzXCFdN41xJQwdg64NJoSD",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/varma509/python-basics-assignment/blob/main/python_basics_baba_narasimha.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "W7KhUzVLZqFv"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "B7m6zDvMZjR8",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "846580e8-92ef-44a5-da89-cb7da8ad5f4e"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Varma 25 1.75 True\n",
            "Name: Varma | Age: 25 | Height: 1.75 | Student: True\n",
            "\n",
            "Arithmetic Results:\n",
            "Age in months: 300\n",
            "Age in days: 9125\n",
            "Remainder when age is divided by 7: 4\n",
            "Age squared: 625\n"
          ]
        }
      ],
      "source": [
        "# Task 1\n",
        "\n",
        "name = \"Varma\"     # string\n",
        "age = 25                # integer\n",
        "height = 1.75           # float (in meters)\n",
        "is_student = True       # boolean\n",
        "\n",
        "print(name, age, height, is_student)\n",
        "\n",
        "# Task 2:\n",
        "print(f\"Name: {name} | Age: {age} | Height: {height} | Student: {is_student}\")\n",
        "\n",
        "\n",
        "# Task 3:\n",
        "\n",
        "# Age calculations\n",
        "age_in_months = age * 12\n",
        "age_in_days = age * 365\n",
        "age_mod_7 = age % 7\n",
        "age_squared = age ** 2\n",
        "\n",
        "print(\"\\nArithmetic Results:\")\n",
        "print(\"Age in months:\", age_in_months)\n",
        "print(\"Age in days:\", age_in_days)\n",
        "print(\"Remainder when age is divided by 7:\", age_mod_7)\n",
        "print(\"Age squared:\", age_squared)"
      ]
    }
  ]
}