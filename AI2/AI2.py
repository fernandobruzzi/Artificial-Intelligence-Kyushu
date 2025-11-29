def opt_search(initial_node, final_node, ll):
    g_cost = [float('inf')]*len(ll)
    g_cost[initial_node]=0
    ol_list = [initial_node]
    cl_list= []
    pp_list = [-1]*len(ll)
    id = 0
    while len(ol_list)>0:
        s = ol_list.pop(id)
        if s == final_node:break
        for i in range(len(ll[s])):
            v, cost_v = ll[s][i][0],ll[s][i][1]
            if not(v in cl_list):
                ol_list.append(v)
                prev_cost = g_cost[v]
                g_cost[v] = min(prev_cost,g_cost[s]+cost_v)
                if prev_cost!=g_cost[v]: pp_list[v]=s
        cl_list.append(s)

        min_val = g_cost[id]
        for index in ol_list:
            if g_cost[index]<min_val: 
                min_val= g_cost[index]
                id = index
    if g_cost[final_node]<float('inf'): 
        print("There is an answer!")
        path = []
        i = final_node
        while i!= initial_node:
            path.insert(0,i+1)
            i = pp_list[i]
        path.insert(0,i+1)
        print(f"The path is {path}")
        print(f"The cost associated to this path is {g_cost[final_node]}")

    else: print("There is no answer!")
    return

    


initial_node = 0
final_node = 11
ll = [[(6,1.5),(7,3),(8,2.5),(9,2)],
      [(7,1.5),(8,1),(10,2)],
      [(11,2)],
      [(10,1),(11,2.5)],
      [(10,1.5),(11,3)],
      [(11,1.5)],
      [(0,1.5)],
      [(0,3),(1,1.5)],
      [(0,2.5),(1,1)],
      [(0,2)],
      [(1,2),(3,1),(4,1.5)],
      [(2,2),(3,2.5),(4,3),(5,1.5)]]

# g_cost =[float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf'),
#          float('inf')]

# optimal_search(0,11,ll,g_cost)

opt_search(initial_node,final_node,ll)
