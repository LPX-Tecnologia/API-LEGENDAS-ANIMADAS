from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_FILE = 'legendas.json'

def carregar():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return []

def salvar(dados):
    with open(DB_FILE, 'w') as f:
        json.dump(dados, f)

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "api": "Clipador - Legendas Animadas",
        "versao": "1.0.0",
        "estilos": ["neon", "typewriter", "bounce", "fade", "highlight", "karaoke", "glitch"]
    })

@app.route('/api/legendas', methods=['GET'])
def listar():
    return jsonify(carregar())

@app.route('/api/legendas', methods=['POST'])
def criar():
    data = request.json
    legendas = carregar()
    
    legenda = {
        "id": len(legendas) + 1,
        "videoId": data.get('videoId'),
        "texto": data.get('texto'),
        "estilo": data.get('estilo', 'typewriter'),
        "cor": data.get('cor', '#FFFFFF'),
        "tamanho": data.get('tamanho', 48),
        "posicao": data.get('posicao', 'centro'),
        "tempoInicio": data.get('tempoInicio', 0),
        "tempoFim": data.get('tempoFim', 5),
        "criado_em": str(datetime.now())
    }
    legendas.append(legenda)
    salvar(legendas)
    return jsonify(legenda), 201

@app.route('/api/legendas/estilos', methods=['GET'])
def listar_estilos():
    estilos = {
        "typewriter": "Digitação letra por letra",
        "neon": "Efeito neon brilhante",
        "bounce": "Letras pulando",
        "fade": "Aparecendo suavemente",
        "highlight": "Marca texto amarelo",
        "karaoke": "Preenchimento gradual",
        "glitch": "Efeito glitch/tecnológico"
    }
    return jsonify(estilos)

@app.route('/api/legendas/<int:id>', methods=['GET'])
def buscar(id):
    legendas = carregar()
    for l in legendas:
        if l['id'] == id:
            return jsonify(l)
    return jsonify({"erro": "Legenda não encontrada"}), 404

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5005))
    app.run(host='0.0.0.0', port=port)