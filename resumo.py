# git add . "e o nome da pasta" para adicionar novo arquivo
# git commit -m " nome da pasta" para incluir na githoube
# git push -u origin main "atualizar" 
# git pull origin main ( vai puxar todas as alterações feita no git)

#x=0
#while x < 10: (while - enquanto el for menor que 10 vai imprimir até o 9)
#    print(x)
     #x=x+1   

'''
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git int 
git: 'int' is not a git command. See 'git --help'.

The most similar command is
        init
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> config -- globla user.name"rgmarcaccini" 
config : O termo 'config' não é reconhecido como nome de cmdlet, função, arquivo de script ou programa operável. Verifique a grafia do nome ou, se um caminho tiver sido incluído, veja se o caminho está correto e tente 
novamente.
No linha:1 caractere:1
+ config -- globla user.name"rgmarcaccini"
+ ~~~~~~
    + CategoryInfo          : ObjectNotFound: (config:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException

PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config -- globla user.name"rgmarcaccini" 
fatal: not in a git directory
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> config -- globla user.email "rgmarcaccini@gmail.com"        
config : O termo 'config' não é reconhecido como nome de cmdlet, função, arquivo de script ou programa operável. Verifique a grafia do nome ou, se um caminho tiver sido incluído, veja se o caminho está correto e tente 
novamente.
No linha:1 caractere:1
+ config -- globla user.email "rgmarcaccini@gmail.com"
+ ~~~~~~
    + CategoryInfo          : ObjectNotFound: (config:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException

PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config -- globla user.email "rgmarcaccini@gmail.com"
fatal: not in a git directory
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git branch -m main
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git pull origen main
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1>  git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config -- global user.email "rgmarcaccini@gmail.com" 
fatal: not in a git directory
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config --global user.email "rgmarcaccini@gmail.com" 
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> ls
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> cd analise2026.git
cd : Não é possível localizar o caminho 'C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1\analise2026.git' porque ele não existe.
No linha:1 caractere:1
+ cd analise2026.git
+ ~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\TEMP.S...analise2026.git:String) [Set-Location], ItemNotFoundException
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.SetLocationCommand

PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> cd analise2026    
cd : Não é possível localizar o caminho 'C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1\analise2026' porque ele não existe.
No linha:1 caractere:1
+ cd analise2026
+ ~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\TEMP.S...uc1\analise2026:String) [Set-Location], ItemNotFoundException
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.SetLocationCommand

PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
fatal: not a git repository (or any of the parent directories): .git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config -- global user.email "rgmarcaccini@gmail.com"
error: key does not contain a section: global
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config --global user.email "rgmarcaccini@gmail.com" 
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git config --global user.name"rgmarcaccini"             
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git remote add origin https://github.com/rgmarcaccini/analise2026.git
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git pull origen main
fatal: 'origen' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git pull origen main
fatal: 'origen' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> git pull origin  main
remote: Enumerating objects: 64, done.
remote: Counting objects: 100% (64/64), done.
remote: Compressing objects: 100% (55/55), done.
remote: Total 64 (delta 18), reused 51 (delta 7), pack-reused 0 (from 0)
Unpacking objects: 100% (64/64), 7.97 KiB | 17.00 KiB/s, done.
From https://github.com/rgmarcaccini/analise2026
 * branch            main       -> FETCH_HEAD
 * [new branch]      main       -> origin/main
PS C:\Users\TEMP.SENACRJEDU\Documents\Visual Studio 2017\uc1> 
'''