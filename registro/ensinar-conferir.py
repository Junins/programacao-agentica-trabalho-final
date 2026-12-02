"""Conferência das perguntas da skill `ensinar` (02/12/2026). Escrito pelo agente antes
de cada pergunta ser feita. Uso: python registro/ensinar-conferir.py 1|2|3|4|5"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "produto"))
import banco
import servico as s


def tenta(f, *args):
    try:
        return f(*args)
    except s.ErroRegra as erro:
        return f"RECUSADO: {erro}"


def novo(vagas=9):
    con = banco.conectar(":memory:")
    at = s.criar_atividade(con, "At1", "2027-05-10T09:00", "2027-05-10T10:00", vagas)
    return con, at


n = sys.argv[1]
if n == "1":  # nome com espaços sobrando
    con, at = novo()
    cod = s.inscrever(con, "  Ana   Maria  ", "ana@x.com", [at])
    print(repr(s.pessoa_por_codigo(con, cod)["nome"]))
elif n == "2":  # mesma atividade marcada duas vezes, 1 vaga
    con, at = novo(vagas=1)
    r = tenta(s.inscrever, con, "Beto", "beto@x.com", [at, at])
    print(r if str(r).startswith("RECUSADO") else "inscrito")
    print("inscrições de Beto:", con.execute("SELECT COUNT(*) FROM inscricao").fetchone()[0])
elif n == "3":  # vagas com número quebrado
    con = banco.conectar(":memory:")
    print(tenta(s.criar_atividade, con, "At1", "2027-05-10T09:00", "2027-05-10T10:00", "2.5"))
elif n == "4":  # atividade sem ninguém inscrito
    con, at = novo(vagas=3)
    print([(a["titulo"], a["livres"]) for a in s.listar_atividades(con)])
elif n == "5":  # e-mail sem ponto depois do @
    con, at = novo()
    print(tenta(s.inscrever, con, "Ana", "ana@ifsul", [at]))
