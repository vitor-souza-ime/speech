from naoqi import ALProxy

def say_hello(nao_ip, nao_port):
    tts = ALProxy("ALTextToSpeech", nao_ip, nao_port)
    
    tts.say("Hello, how are you?")

nao_ip = "10.0.1.101"  # Substitua pelo IP do seu NAO
nao_port = 9559        # Porta padrão do NAO

say_hello(nao_ip, nao_port)
