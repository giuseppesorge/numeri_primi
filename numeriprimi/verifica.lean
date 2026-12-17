/- Ispezione del progetto: per ogni teorema, gli assiomi da cui dipende.
   Se compare `sorryAx`, il teorema poggia su una dimostrazione mancante;
   altrimenti è verificato al 100% dal kernel. -/
import Numeriprimi

open NumeriPrimi

#print axioms infiniti_primi
#print axioms bertrand
#print axioms dirichlet
#print axioms zeta_non_nulla_su_re_ge_uno
#print axioms striscia_critica
#print axioms ZeroNonBanale.zeta_one_sub_eq_zero
#print axioms ZeroNonBanale.one_sub
#print axioms rh_sse_nessuno_zero_a_destra
#print axioms zeta_meno_uno
#print axioms nessuno_zero_a_destra
#print axioms ipotesi_di_riemann_ridotta

-- Passo C: i primi negli interi di Gauss (Gaussiani.lean)
#print axioms cinque_si_spezza
#print axioms due_ramifica
#print axioms legge_di_decomposizione
#print axioms fattori_non_associati
#print axioms infiniti_primi_inerti
#print axioms infiniti_primi_che_si_spezzano
#print axioms nessun_atomo_assoluto
