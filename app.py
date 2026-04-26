{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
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
      "cell_type": "code",
      "execution_count": None,
      "metadata": {
        "id": "jMhqRlYZz1dI"
      },
      "outputs": [],
      "source": [
        "from flask import Flask, request, jsonify\n",
        "import pickle\n",
        "import numpy as np\n",
        "\n",
        "app = Flask(__name__)\n",
        "\n",
        "with open('model_gb.pkl', 'rb') as file:\n",
        "    model = pickle.load(file)\n",
        "\n",
        "@app.route('/')\n",
        "def home():\n",
        "    return \"ML Model API is running successfully!\"\n",
        "\n",
        "@app.route('/predict', methods=['POST'])\n",
        "def predict():\n",
        "    try:\n",
        "\n",
        "        data = request.get_json()\n",
        "\n",
        "        features = np.array(data['features']).reshape(1, -1)\n",
        "\n",
        "        prediction = model.predict(features)\n",
        "\n",
        "        result = prediction[0]\n",
        "\n",
        "        return jsonify({\n",
        "            'prediction': str(result)\n",
        "        })\n",
        "\n",
        "    except Exception as e:\n",
        "        return jsonify({\n",
        "            'error': str(e)\n",
        "        })\n",
        "\n",
        "if __name__ == '__main__':\n",
        "    app.run(debug=True)"
      ]
    }
  ]
}