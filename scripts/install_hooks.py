import shutil

shutil.copyfile("hooks/pre-commit", ".git/hooks/pre-commit")
print("pre-commit хук установлен")
