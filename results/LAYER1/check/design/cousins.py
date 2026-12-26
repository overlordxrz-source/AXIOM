"""Criterion, fixed before counting (from the formulas in rules*.json plus the situations):
STRICT  same equation with one term added/dropped or a limiting/special case, or the same thing is filed under both laws
LOOSE   same family of model or same subject matter with another aim"""
import json,random,collections
P=json.load(open('/Users/overlord/Projects/AXIOM/results/LAYER1/plan.json')); X,C,LAW=P['situations'],P['cards'],[l[1:] for l in P['laws']]; ix={l:i for i,l in enumerate(LAW)}
STRICT={ # deciding law: {cousin law: reason}
'aligned_rods':{'threshold_share':'magnets in a field; coupling term added'},
'average_rate_stop':{'take_if_above_average':'same forager, same best overall rate as threshold','relative_growth_stop':'one harvest with interest instead of repeated harvests: limiting case'},
'chance_of_same':{'share_log_share':'same things (species diversity, inequality/concentration), other index of the same family','random_pairs':'sum p^2 is the share of like pairs'},
'channel_rate':{'equalised_response':'the same nerve cell of the fly eye, same argument (information)'},
'equalised_response':{'channel_rate':'the same nerve cell of the fly eye'},
'cutset_flow':{'ising_energy':'lowest state of E=-sum J s s - sum h s, all J>0: special case','threshold_share':'same magnet with random local fields'},
'fixed_ion_product':{'dissociation_square':'acid in water, mass action: x^2/(1-x)=K/c gives n p = K'},
'floating_balance':{'gas_buoyancy':'same balance, volume changes with depth','winkler_beam':'crust on a yielding base; stiffness 0 gives the floating balance'},
'ising_energy':{'cutset_flow':'special case','message_passing':'decoding parity checks and magnets: the same link','loops_in_chain':'DNA/helix melting; loop weight added','threshold_share':'every spin feels the average: limiting case','random_energies':'limit of random many-spin couplings'},
'laplace':{'conductivity_from_edge':'div(c grad u)=0, c constant','line_source_field':'field of a line source solves it','cable':'loss term added','advection_diffusion':'flow term added'},
'line_source_field':{'laplace':'special case'},
'log_ratio':{'saturation':'two-state case: odds = e^(a-b)','barrier_exponential':'ln k against energy/kT','reflected_walk':'air density with height = energy levels at a temperature','paired_power_law':'dy=k dx/x with dy/y instead'},
'loop_potential':{'resistor_network':'voltages in circuits are potentials; same things'},
'resistor_network':{'loop_potential':'same circuits, sum round a loop'},
'loops_in_chain':{'ising_energy':'DNA/helix melting is filed there, too'},
'message_passing':{'ising_energy':'decoding parity checks and random magnets are filed there, too'},
'random_energies':{'ising_energy':'random many-spin magnet, limit'},
'one_way_edge_modes':{'slab_guide':'waves trapped along the equator are filed there, too'},
'slab_guide':{'one_way_edge_modes':'waves along the equator are filed there, too'},
'paired_power_law':{'log_ratio':'dy=k dx/x with dy/y instead'},
'share_log_share':{'chance_of_same':'same things, other index of the same family'},
'shared_noise_average':{'shared_normal_limit':'one shared factor plus own noise: same model'},
'shortest_tour':{'unbroken_runs':'ordering DNA pieces/markers is filed there, too'},
'shrink_to_mean':{'selection_bias':'normal prior: the same formula'},
'slowest_stage':{'smallest_ratio':'rate = smallest of several','speed_up_limit':'sum of stage times'},
'smallest_ratio':{'slowest_stage':'rate = smallest of several','power_mean_output':'limit n -> -infinity'},
'threshold_loops':{'threshold_share':'sum of switches with own limits; coupling added; same magnets'},
'threshold_share':{'threshold_loops':'coupling dropped','ising_energy':'every spin feels the average: limiting case'},
'two_noisy_piles':{'noisy_comparison':'P(X>Y)=Phi(d)','probability_cost_rule':'the threshold rule itself; same physician'},
'two_stream':{'exponential':'no back-scatter: light passing through'},
'unseen_share':{'overlap_estimate':'same things: animals not caught, faults not found'}}
LOOSE={'aligned_rods':['ising_energy','log_ratio','persistent_walk'],'bistable_front':['advection_diffusion'],'bragg_spacing':['fourier_samples','aliasing'],'burn_exponential_source':['cable','reflected_walk','laplace'],'channel_rate':['rate_limited_information','share_log_share'],'complementarity':['resistor_network','loop_potential'],'covering_sets':['fewest_containers','one_limit_choice'],'crowded_viscosity':['sphere_mixture','stokes_elastic'],'dislocation':['stokes_elastic'],'encounter_rate':['exponential'],'equalised_response':['neighbour_subtraction'],'fed_back_total':['speed_up_limit','percolation'],'fewest_containers':['one_limit_choice'],'fourier_samples':['aliasing','bragg_spacing','uncertainty_width'],'ideal_pressure':['reflected_walk','fixed_ion_product'],'interface_energy':['line_nucleus','common_tangent'],'multiplied_shares':['two_noisy_piles','probability_cost_rule','shrink_to_mean'],'neighbour_exclusion':['ising_energy','saturation'],'neighbour_subtraction':['equalised_response'],'one_limit_choice':['fewest_containers','take_if_above_average'],'pendulum':['self_buckling','winkler_beam'],'percolation':['fed_back_total','gamma_mixed_counts'],'persistent_walk':['aligned_rods'],'pooled_check':['independent_product'],'pressure_speed_squared':['walking_limit','flow_choking'],'random_localisation':['exponential'],'residues_code':['aliasing'],'shortest_path':['shortest_tour'],'sideways_force':['one_way_edge_modes'],'small_body_escape':['barrier_exponential'],'spread_about_point':['share_variance_ratio','shared_noise_average','size_weighted_mean'],'stock_flow_time':['tracer_flow','retardation'],'stokes_elastic':['winkler_beam','laplace'],'transformer':['line_nucleus','resistor_network'],'uncertainty_width':['fourier_samples']}
S={ix[a]:{ix[b] for b in v} for a,v in STRICT.items()}; Lo={ix[a]:{ix[b] for b in v} for a,v in LOOSE.items()}
def sym(D):
    E=collections.defaultdict(set)
    for a,v in D.items():
        for b in v: E[a].add(b); E[b].add(a)
    return E
SS=sym(S); ALL=sym(S); [ALL[a].update(v) for a,v in sym(Lo).items()]
def families(E,n):
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,v in E.items():
        for b in v: p[f(a)]=f(b)
    return [f(i) for i in range(n)]
if __name__=='__main__':
    dec=[c for c in C if c['decides']]; n=len(LAW)
    print('deciding links',len(dec),'| with a strict cousin law anywhere',sum(bool(SS[c['law']]) for c in dec),'| strict or loose',sum(bool(ALL[c['law']]) for c in dec),'| none at all',[LAW[c['law']] for c in dec if not ALL[c['law']]])
    def split(laws,k,r): o=list(laws); r.shuffle(o); return [set(o[i::k]) for i in range(k)]
    for nm,E in(('strict',SS),('strict or loose',ALL)):
        per=[]; full=collections.Counter()
        for sp in range(4):
            F=split(range(n),5,random.Random(1000*sp+7)); k=0
            for T in F:
                for c in dec:
                    if c['law'] in T and E[c['law']]-T: k+=1; full[c['card']]+=1
            per.append(k)
        print(nm,'cousin left in training, links per division',per,'| in at least one division',len(full),'| in all four',sum(v==4 for v in full.values()))
        fam=families(E,n); s=collections.Counter(fam); print('   families held together: largest',[ (v,[LAW[i] for i in range(n) if fam[i]==f][:40]) for f,v in s.most_common(3)])
    sz=collections.Counter(x['law'] for x in X); drop=[]
    for sp in range(4):
        for T in split(range(n),5,random.Random(1000*sp+7)):
            t={c['law'] for c in C if c['law'] in T}; D=set().union(*[SS[l] for l in t])-T; D2=set().union(*[ALL[l] for l in t])-T; drop.append((len(D),sum(sz[l] for l in D),len(D2),sum(sz[l] for l in D2)))
    print('dropping the cousins of the tested laws from training costs per fold: strict laws %.1f situations %.0f | strict+loose laws %.1f situations %.0f (of about 110 laws, 630 situations)'%tuple(sum(z)/len(drop) for z in zip(*drop)))
