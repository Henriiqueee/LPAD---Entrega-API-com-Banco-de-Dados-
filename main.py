
from flask import Flask, Response, request
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask('vet')

# Configuração do SQLAlchemy
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40134@127.0.0.1/db_clinicaVET'

mybd = SQLAlchemy(app)


# Modelo da tabela clientes
class Cliente(mybd.Model):
    __tablename__ = 'tb_clientes'
    id_cliente = mybd.Column(mybd.Integer, primary_key=True)
    nome = mybd.Column(mybd.String(255))
    endereco = mybd.Column(mybd.String(255))
    telefone = mybd.Column(mybd.String(255))

    def to_json(self):
        return {
            "id_cliente": self.id_cliente,
            "nome": self.nome,
            "endereco": self.endereco,
            "telefone": self.telefone,
        }

class Pet(mybd.Model):
    __tablename__ = 'tb_pets'
    id_pet = mybd.Column(mybd.Integer, primary_key=True)
    nome = mybd.Column(mybd.String(255))
    tipo = mybd.Column(mybd.String(255))
    raca = mybd.Column(mybd.String(255))
    data_nascimento = mybd.column(mybd.String(255))
    id_cliente = mybd.Column(mybd.Integer, mybd.ForeignKey('tb_clientes.id_cliente'), nullable=False)
    idade = mybd.Column(mybd.Integer)

    def to_json(self):
        return {
            "id_pet": self.id_pet,
            "nome": self.nome,
            "tipo": self.tipo,
            "raca": self.raca,
            "data_nascimento": str(self.data_nascimento),
            "id_cliente": self.id_cliente,
            "idade": self.idade
        }


# -------------------------
# GET - Lista todos
@app.route('/clientes', methods=['GET'])
def seleciona_clientes():
    clientes = Cliente.query.all()
    clientes_json = [c.to_json() for c in clientes]
    return gera_resposta(200, clientes_json, "Lista de Clientes")


# GET - Busca por ID
@app.route('/clientes/<id_cliente>', methods=['GET'])
def seleciona_cliente_id(id_cliente):
    cliente = Cliente.query.filter_by(id_cliente=id_cliente).first()
    if not cliente:
        return gera_resposta(404, {}, "Cliente não encontrado!")
    return gera_resposta(200, cliente.to_json(), "Cliente encontrado!")


# POST - Cria cliente
@app.route('/clientes', methods=['POST'])
def criar_cliente():
    requisicao = request.get_json()
    try:
        cliente = Cliente(
            id_cliente=requisicao['id_cliente'],
            nome=requisicao['nome'],
            endereco=requisicao['endereco'],
            telefone=requisicao['telefone']
        )
        mybd.session.add(cliente)
        mybd.session.commit()
        return gera_resposta(201, cliente.to_json(), "Cliente criado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao cadastrar cliente!")


# DELETE - Remove cliente
@app.route('/clientes/<id_cliente>', methods=['DELETE'])
def deleta_cliente(id_cliente):
    cliente = Cliente.query.filter_by(id_cliente=id_cliente).first()
    if not cliente:
        return gera_resposta(404, {}, "Cliente não encontrado!")
    try:
        mybd.session.delete(cliente)
        mybd.session.commit()
        return gera_resposta(200, cliente.to_json(), "Cliente deletado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao deletar cliente!")


# PUT - Atualiza cliente
@app.route('/clientes/<id_cliente>', methods=['PUT'])
def atualiza_cliente(id_cliente):
    cliente = Cliente.query.filter_by(id_cliente=id_cliente).first()
    if not cliente:
        return gera_resposta(404, {}, "Cliente não encontrado!")

    requisicao = request.get_json()
    try:
        if 'nome' in requisicao:
            cliente.nome = requisicao['nome']
        if 'endereco' in requisicao:
            cliente.endereco = requisicao['endereco']
        if 'telefone' in requisicao:
            cliente.telefone = requisicao['telefone']

        mybd.session.commit()
        return gera_resposta(200, cliente.to_json(), "Cliente atualizado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao atualizar cliente!")

#-------------------
# GET - Lista todos
@app.route('/pets', methods=['GET'])
def seleciona_pets():
    pets = Pet.query.all()
    pets_json = [p.to_json() for p in pets]
    return gera_resposta(200, pets_json, "Lista de pets")

# GET PET - Busca por ID
@app.route('/pets/<id_pet>', methods=['GET'])
def seleciona_pet_id(id_pet):
    pet = Pet.query.filter_by(id_pet=id_pet).first()
    if not pet:
        return gera_resposta(404, {}, "Pet não encontrado!")
    return gera_resposta(200, pet.to_json(), "Pet encontrado!")


# POST - Cria pet
@app.route('/pets', methods=['POST'])
def criar_pet():
    requisicao = request.get_json()
    try:
        pet = Pet(
            id_pet=requisicao['id_pet'],
            nome=requisicao['nome'],
            tipo=requisicao['tipo'],
            raca=requisicao['raca'],
            data_nascimento=requisicao['data_nascimento'],
            id_cliente=requisicao['id_cliente'],
            idade=requisicao['idade']
        )
        mybd.session.add(pet)
        mybd.session.commit()
        return gera_resposta(201, pet.to_json(), "Pet criado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao cadastrar pet!")

# DELETE - PET

@app.route('/pets/<id_pet>', methods=['DELETE'])
def deleta_pet(id_pet):
    pet = Pet.query.filter_by(id_pet=id_pet).first()
    if not pet:
        return gera_resposta(404, {}, "Pet não encontrado!")
    try:
        mybd.session.delete(pet)
        mybd.session.commit()
        return gera_resposta(200, cliente.to_json(), "Pet deletado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao deletar pet!")

# PUT - Atualiza pet
@app.route('/pets/<id_pet>', methods=['PUT'])
def atualiza_pet(id_pet):
    pet = Pet.query.filter_by(id_pet=id_pet).first()
    if not pet:
        return gera_resposta(404, {}, "Pet não encontrado!")

    requisicao = request.get_json()
    try:
        if 'nome' in requisicao:
            pet.nome = requisicao['nome']
        if 'tipo' in requisicao:
            pet.tipo = requisicao['tipo']
        if 'raca' in requisicao:
            pet.raca = requisicao['raca']
        if 'data_nascimento' in requisicao:
            pet.data_nascimento = requisicao['data_nascimento']
        if 'id_cliente' in requisicao:
            pet.id_cliente = requisicao['id_cliente']
        if 'idade' in requisicao:
            pet.idade = requisicao['idade']

        mybd.session.commit()
        return gera_resposta(200, pet.to_json(), "Pet atualizado com sucesso!")
    except Exception as e:
        print("Erro:", e)
        return gera_resposta(400, {}, "Erro ao atualizar pet!")


# Função de resposta padrão
def gera_resposta(status, conteudo, mensagem=False):
    body = {"conteudo": conteudo}
    if mensagem:
        body["mensagem"] = mensagem
    return Response(json.dumps(body), status=status, mimetype="application/json")

if __name__ == '__main__':
    app.run(port=5000, host='localhost', debug=True)