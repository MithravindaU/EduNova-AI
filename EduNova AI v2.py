{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyNyBTX+mtZokQ53IEfksjl9",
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
        "<a href=\"https://colab.research.google.com/github/MithravindaU/EduNova-AI/blob/main/EduNova%20AI%20v2.ipynb\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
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
        "outputId": "e99cfa67-6b38-41b9-bb8b-0e6eab89fff2"
      },
      "outputs": [],
      "source": [
        "!pip install streamlit"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import streamlit as st\n",
        "import random\n",
        "from difflib import get_close_matches"
      ],
      "metadata": {
        "id": "d4SU_eJDr9G7"
      },
      "execution_count": null,
      "outputs": []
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
        "outputId": "76bc5e15-d521-4d60-bdca-e572f154ea7a"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "st.set_page_config(\n",
        "    page_title=\"EduNova AI\",\n",
        "    page_icon=\"🤖\",\n",
        "    layout=\"centered\"\n",
        ")\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "wUz2znkbwPh8",
        "outputId": "edfd50a6-52c1-40e6-bb27-377b59d097da"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "if \"chat_history\" not in st.session_state:\n",
        "\n",
        "    st.session_state.chat_history = []\n",
        "if \"memory\" not in st.session_state:\n",
        "\n",
        "    st.session_state.memory = {}\n",
        "\n",
        "    if user_input:\n",
        "      st.session_state.chat_history.append((\"you\",user_input))\n",
        "      st.session_state.chat_history.append((\"Bot\", response))\n",
        "for sender, msg in st.session_state.chat_history:\n",
        "   st.write(f\"{sender}: {msg}\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "v4_HkXK-j7iL",
        "outputId": "0fbbdbda-5312-4ab1-999e-c5a7e9b0b91f"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "responses = {\n",
        "\n",
        "    \"greeting\": {\n",
        "        \"inputs\": [\"hi\", \"hello\", \"hey\", \"hii\",\n",
        "            \"helllo\"],\n",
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
        "            \"what is ml\",\n",
        "            \"what is machine learning\"\n",
        "        ],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"Machine Learning is AI that learns from data.\",\n",
        "            \"ML helps systems recognize patterns.\",\n",
        "            \"ML helps systems improve from experience instead of explicit programming 🤖\"\n",
        "        ]\n",
        "\n",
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
        "     \"ai fact\": {\n",
        "\n",
        "        \"inputs\": [\n",
        "            \"ai fact\",\n",
        "            \"tell me an ai fact\",\n",
        "            \"fact\"\n",
        "        ],\n",
        "\n",
        "        \"responses\": [\n",
        "            \"The term AI was officially coined in 1956 🧠\",\n",
        "\n",
        "            \"ChatGPT predicts text one token at a time ⚡\",\n",
        "\n",
        "            \"Neural networks were inspired by the human brain 🤯\"\n",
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
        "\n",
        "st.sidebar.title(\"About\")\n",
        "\n",
        "st.sidebar.write(\n",
        "    \"EduNova AI is a beginner-friendly student AI assistant chatbot 🤖\"\n",
        ")\n",
        "\n",
        "\n",
        "st.title(\"🤖 EduNova AI\")\n",
        "\n",
        "if st.button(\"Clear Chat\"):\n",
        "\n",
        "    st.session_state.chat_history = []\n",
        "\n",
        "user_input = st.text_input(\"Ask something:\")\n",
        "\n",
        "\n",
        "\n",
        "if user_input:\n",
        "\n",
        "    user_input = user_input.lower()\n",
        "\n",
        "    response = None\n",
        "\n",
        "\n",
        "    # MEMORY FEATURE\n",
        "\n",
        "    if \"my name is\" in user_input:\n",
        "\n",
        "        name = user_input.replace(\n",
        "            \"my name is\",\n",
        "            \"\"\n",
        "        ).strip()\n",
        "\n",
        "        st.session_state.memory[\"name\"] = name\n",
        "\n",
        "        response = f\"Nice to meet you, {name}! 🚀\"\n",
        "\n",
        "\n",
        "    elif \"what is my name\" in user_input:\n",
        "\n",
        "        if \"name\" in st.session_state.memory:\n",
        "\n",
        "            response = (\n",
        "                f\"Your name is \"\n",
        "                f\"{st.session_state.memory['name']} 👀\"\n",
        "            )\n",
        "\n",
        "        else:\n",
        "\n",
        "            response = (\n",
        "                \"I don't know your name yet 😭\"\n",
        "            )\n",
        "\n",
        "\n",
        "    # FUZZY MATCHING\n",
        "\n",
        "    else:\n",
        "\n",
        "        found = False\n",
        "\n",
        "        for category in responses:\n",
        "\n",
        "            matches = get_close_matches(\n",
        "\n",
        "                user_input,\n",
        "\n",
        "                responses[category][\"inputs\"],\n",
        "\n",
        "                n=1,\n",
        "\n",
        "                cutoff=0.6\n",
        "            )\n",
        "\n",
        "            if matches:\n",
        "\n",
        "                response = random.choice(\n",
        "                    responses[category][\"responses\"]\n",
        "                )\n",
        "\n",
        "                found = True\n",
        "\n",
        "                break\n",
        "\n",
        "\n",
        "\n",
        "\n",
        "        if not found:\n",
        "\n",
        "            unknown_responses = [\n",
        "\n",
        "                \"Interesting... I'm still learning that 🧠\",\n",
        "\n",
        "                \"I haven't studied that topic yet 👀\",\n",
        "\n",
        "                \"Teach me that sometime 😭\"\n",
        "            ]\n",
        "\n",
        "            response = random.choice(\n",
        "                unknown_responses\n",
        "            )\n",
        "\n",
        "    st.session_state.chat_history.append(\n",
        "        (\"You\", user_input)\n",
        "    )\n",
        "\n",
        "    st.session_state.chat_history.append(\n",
        "        (\"EduNova\", response)\n",
        "    )"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "collapsed": true,
        "id": "9amYpfBslbJ4",
        "outputId": "42c9257c-8551-4482-b818-2034ca4c75dc"
      },
      "execution_count": null,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "for sender, msg in st.session_state.chat_history:\n",
        "\n",
        "    if sender == \"You\":\n",
        "\n",
        "        st.markdown(\n",
        "            f\"🧑 **You:** {msg}\"\n",
        "        )\n",
        "\n",
        "    else:\n",
        "\n",
        "        with st.spinner(\"Thinking...\"):\n",
        "\n",
        "            st.markdown(\n",
        "                f\"🤖 **EduNova:** {msg}\"\n",
        "            )"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "FueVz4eHj7dQ",
        "outputId": "4c0a0712-6a67-47bb-cf39-f60626a32d25"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}