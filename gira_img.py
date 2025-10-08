from PIL import Image
import os

# Diretório com as imagens
input_folder = "C:\\Users\\User\\Desktop\\frames - pote"  # Substitua pelo caminho da sua pasta
output_folder = "C:\\Users\\User\\Desktop\\img virada"     # Substitua pelo caminho da pasta de saída

# Cria a pasta de saída, se não existir
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Lista de extensões de imagem suportadas
image_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".gif")

# Percorre todas as imagens na pasta
for filename in os.listdir(input_folder):
    if filename.lower().endswith(image_extensions):
        # Abre a imagem
        image_path = os.path.join(input_folder, filename)
        image = Image.open(image_path)
        
        # Rotaciona a imagem em 90 graus
        rotated_image = image.rotate(270, expand=True)
        
        # Salva a imagem rotacionada na pasta de saída
        output_path = os.path.join(output_folder, f"rotated_{filename}")
        rotated_image.save(output_path)
        
        print(f"Imagem {filename} rotacionada e salva como rotated_{filename}")

print("Processamento concluído!")