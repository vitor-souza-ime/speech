# TTS - Text-to-Speech para Robô NAO

Este repositório demonstra como implementar **síntese de voz** (*Text-to-Speech - TTS*) no robô humanoide **NAO**, utilizando a biblioteca **NAOqi** em Python.  
O script conecta-se ao robô via **TCP/IP** e envia um comando para ele falar uma frase.

## 📋 Pré-requisitos

- Python 2.7 ou Python 3.x (dependendo da versão da NAOqi usada)
- Biblioteca [NAOqi Python SDK](http://doc.aldebaran.com/2-1/dev/python/install_guide.html)
- Um robô **NAO** ou o simulador compatível
- IP e porta de conexão do NAO (porta padrão: `9559`)

## 📂 Estrutura do Projeto

```

tts/
├── main.py       # Script principal para executar TTS
└── README.md     # Documentação do projeto

````

## 🚀 Como usar

1. **Clone este repositório**
   ```bash
   git clone https://github.com/vitor-souza-ime/tts.git
   cd tts
````

2. **Instale a biblioteca NAOqi**

   * Siga as instruções oficiais: [NAOqi Python SDK](http://doc.aldebaran.com/2-1/dev/python/install_guide.html)

3. **Edite o IP e a porta do NAO**

   * Abra o arquivo `main.py` e altere:

     ```python
     nao_ip = "10.0.1.101"  # IP do seu robô NAO
     nao_port = 9559        # Porta padrão
     ```

4. **Execute o script**

   ```bash
   python main.py
   ```

O robô deve falar:

```
Hello, how are you?
```

## 🛠 Código-fonte

```python
from naoqi import ALProxy

def say_hello(nao_ip, nao_port):
    tts = ALProxy("ALTextToSpeech", nao_ip, nao_port)
    tts.say("Hello, how are you?")

nao_ip = "10.0.1.101"  # Substitua pelo IP do seu NAO
nao_port = 9559        # Porta padrão do NAO

say_hello(nao_ip, nao_port)
```

## 📄 Licença

Este projeto é distribuído sob a licença MIT. Consulte o arquivo LICENSE para mais detalhes.

