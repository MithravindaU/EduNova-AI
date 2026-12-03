{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyPzf2/y4QRAq+ybiA4qQhMR",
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
        "<a href=\"https://colab.research.google.com/github/MithravindaU/EduNova-AI/blob/main/chatbot.ipynb\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "collapsed": true,
        "id": "ymLas6xveEOY",
        "outputId": "f68a3a3e-69d4-4c23-eac4-1f4df6c839e8"
      },
      "outputs": [],
      "source": [
        "!pip install streamlit"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "%%writefile app.py"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "wZBx08y0fNpT",
        "outputId": "2bd835d3-98ad-490d-c34f-8eef6f336a33"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "import streamlit as st\n",
        "import random\n",
        "\n",
        "responses = {\n",
        "\n",
        "    \"greeting\": {\n",
        "        \"inputs\": [\"hi\", \"hello\", \"hey\"],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"Hello 👋\",\n",
        "            \"Hey there!\",\n",
        "            \"Hi student 🚀\"\n",
        "        ]\n",
        "    },\n",
        "\n",
        "    \"ml\": {\n",
        "        \"inputs\": [\n",
        "            \"ml\",\n",
        "            \"machine learning\",\n",
        "            \"what is ml\"\n",
        "        ],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"Machine Learning is AI that learns from data.\",\n",
        "            \"ML helps systems recognize patterns.\"\n",
        "        ]\n",
        "    },\n",
        "\n",
        "    \"robotics\": {\n",
        "        \"inputs\": [\n",
        "            \"robotics\",\n",
        "            \"robot\",\n",
        "            \"what is robotics\"\n",
        "        ],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"Robotics combines AI with machines.\",\n",
        "            \"Robots use sensors and intelligent control.\"\n",
        "        ]\n",
        "    },\n",
        "\n",
        "    \"bye\": {\n",
        "        \"inputs\": [\"bye\", \"goodbye\"],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"Goodbye 👋\",\n",
        "            \"See you later!\"\n",
        "        ]\n",
        "    }\n",
        "}\n",
        "\n",
        "st.title(\"🤖 EduNova AI\")\n",
        "\n",
        "user_input = st.text_input(\"Ask something:\")\n",
        "\n",
        "if user_input:\n",
        "\n",
        "    user_input = user_input.lower()\n",
        "\n",
        "    found = False\n",
        "\n",
        "    for category in responses:\n",
        "\n",
        "        if user_input in responses[category][\"inputs\"]:\n",
        "\n",
        "            st.success(\n",
        "                random.choice(\n",
        "                    responses[category][\"responses\"]\n",
        "                )\n",
        "            )\n",
        "\n",
        "            found = True\n",
        "\n",
        "            break\n",
        "\n",
        "    if not found:\n",
        "\n",
        "        st.error(\n",
        "            \"Sorry, I don't understand yet.\"\n",
        "        )"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "collapsed": true,
        "id": "9amYpfBslbJ4",
        "outputId": "1e06392e-f390-4229-f505-1efa73480dc5"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "if \"memory\" not in st.session_state:\n",
        "\n",
        "    st.session_state.memory = {}"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "YYe1prROmsAV",
        "outputId": "8ab9998b-bf42-42e2-e346-5331814bf016"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "user_input = st.text_input(\"Ask something:\")\n",
        "\n",
        "if user_input:\n",
        "\n",
        "    user_input = user_input.lower()\n",
        "\n",
        "    if \"my name is\" in user_input:\n",
        "\n",
        "        name = user_input.replace(\"my name is\", \"\").strip()\n",
        "\n",
        "        st.session_state.memory[\"name\"] = name\n",
        "\n",
        "        st.success(f\"Nice to meet you, {name}!\")\n",
        "\n",
        "    elif \"what is my name\" in user_input:\n",
        "\n",
        "        if \"name\" in st.session_state.memory:\n",
        "\n",
        "            st.success(\n",
        "                f\"Your name is {st.session_state.memory['name']}\"\n",
        "            )\n",
        "\n",
        "        else:\n",
        "\n",
        "            st.error(\"I don't know your name yet.\")\n",
        "\n",
        "    else:\n",
        "\n",
        "        st.write(\"Interesting 👀\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "tHxhnE7vmxmM",
        "outputId": "d19981b4-b9fa-4f98-ee5d-12c702e53720"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}