# Algorithms studies in class

# 1 深優先探索
# 初期状態をオープンリスト(OL)に入れる。
# クローズドリスト(CL)は空にする。
# 親ポインター(PP)のリストは空にする。
# while OLが空でない do:
# OLから先頭の要素 s を取り出す。
# s が目標状態ならば break。
# 状態 s から遷移できてOLにもCLにも入っていない状態を全て
# OLの先頭に追加し、PPを更新。
# s をCLに追加。
# end while 目標状態が見つかっていなければ、解なしと判定。
# 目標状態からPPを用いて初期状態まで辿って、解を得る。

def dfs(start_node, final_node, graph_ll):
    open_list = [start_node]
    closed_list = []
    parents_list = [-1]*len(graph_ll)

    while len(open_list)>0:
        s = open_list.pop(-1)
        if s == final_node : break
        for i in range(len(graph_ll[s])):
            neighbor_s = graph_ll[s][i]
            if (neighbor_s not in open_list) and (neighbor_s not in closed_list):
                open_list.append(neighbor_s)
                parents_list[neighbor_s] = s
        closed_list.append(s)

    if parents_list[final_node]==-1: ans="解なし"
    else: 
        path = []
        v = final_node
        while v!=start_node:
            path.insert(0,v)
            v = parents_list[v]
        path.insert(0,v)
        ans = f"解あり /n 経路: {path}"
    print(ans)
    return 


def bfs(start_node, final_node, graph_ll):
    open_list = [start_node]
    closed_list = []
    parents_list = [-1]*len(graph_ll)

    while len(open_list)>0:
        s = open_list.pop()
        if s == final_node : break
        for i in range(len(graph_ll[s])):
            neighbor_s = graph_ll[s][i]
            if (neighbor_s not in open_list) and (neighbor_s not in closed_list):
                open_list.append(neighbor_s)
                parents_list[neighbor_s] = s
        closed_list.append(s)

    if parents_list[final_node]==-1: ans="解なし"
    else: 
        path = []
        v = final_node
        while v!=start_node:
            path.insert(0,v)
            v = parents_list[v]
        path.insert(0,v)
        ans = f"解あり /n 経路: {path}"
    print(ans)
    return 

# 1 = 0, 2 = 1, 3 = 2, 6 = 3, 7=4, 11 =5, 12 =6, 15 = 7, 16 =8
    
example = [[1,5],
           [0,2,3],
           [1,4,6],
           [1],
           [2],
           [0,6,7],
           [2,5,8],
           [5],
           [6]]


dfs(0, 8, example)
bfs(0,8,example)