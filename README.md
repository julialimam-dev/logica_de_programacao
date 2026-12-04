# logica_de_programacao
conteudo do curso logica da programção do IJCPM


# comandos iniciais do git


## clonar
git clone 

<!-- para colar o caminho do repositorio utilize[SHIFT]+[INSERT]-->

## primeira conexão do usuario do respositorio
git config --global user.email "julialimay19@gmail.com"
git config --global user.email "julialimam-dev"

<!-- E importante estar conectado no github para o sistema permitir atualização. -->

## ROTINA PARA ATUALIZAR O REPOSITORIO
git add .
git commit -m "aula2"
git push

## ROTINA PARA ATUALIZAR LOCAL (DOWNLOAD)
git pull origin main

O main e a branch principal do repositorio

## USO DE BRANCH
git branch
<!-- listar as branch (ramos da arvore principal) -->

git switch -c aula3
<!-- criar um nova branch -->

git switch aula3
<!-- para mudar de branch -->

git push -u origin aula3
<!-- sempre na primeira vez, depois só use o git push -->