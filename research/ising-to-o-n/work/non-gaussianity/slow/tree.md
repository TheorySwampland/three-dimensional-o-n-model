# 树上由普通窗的一访得到对所有弱端的一访

**研究推导，待复核。** 取[一访映射](circuit.md)的有限零场 XY 图，顶点的正平方半径可不等。以下证明在树上无需普通二点平方迹的假设。还给出在任意图上可保留的一份共同到点恒等式。

## 常数级结论

取非零非负速率 $v$，记 $S=\{v>0\}$，$K_{ij}=\langle z_i^2\bar z_j^2\rangle$，$G_{ij}=\langle z_i\bar z_j\rangle$。用[同圈时间](normal.md)的 $D=\tfrac12\sum v_i v_j K_{ij}$ 及 $R=2\sum v_i v_j v_k L_{ijk}$。$L_{ijk}$ 指三条指定普通桥 $i\to j,j\to k,k\to i$ 的共同质量。设 $\lambda$ 是 $T_v$ 的正本征值，
$$
              T_{v,i}(p)=v_i\,\frac{B_i(p,p)}{G(i,p)},\qquad
              B_i(p,q)=\tfrac12\langle z_i^2\bar z_p\bar z_q\rangle ,
                        \quad i\in S .
$$
若图是连通树，令 $H_{ij}=\sqrt{v_i K_{ij} v_j}$，根号逐项取，则
$$
  \boxed{\qquad
       \lambda\ge\tfrac18\rho(H),\qquad
       R=\tfrac13\operatorname{Tr}H^3,\qquad
       \lambda\ge\frac{3 R}{16D}.
       \qquad}                                                      \tag{1}
$$
$\rho$ 是谱半径。特别地，若某个非负窗 $f$ 有 $G(f,f)=1,\ \sum v_i B_i(f,f)\ge b>0$，且 $D\le C$，则有非零非负窗 $p$ 支在 $S$ 上，**同时**对任意非负窗 $w$，
$$
                     \sum_i v_i B_i(p,w)\ \ge\ c(b,C) G(p,w).
                                                                    \tag{2}
$$

确实[普通窗强制圈的三次时间](normal.md#结论)使 $R$ 有固定正下界。对 $T_v$ 的正本征窗用[切平面 (1)–(2)](circuit.md#非线性映射)，得 (2)，常数取本征值下界的一半。各点半径 $r_i$ 可吸收入边强，把 $v_i$ 换为 $r_i^2v_i$、端窗乘 $r_i$，$T_v$ 由此作正对角相似变换。以下设半径为一。

## 任意图上三条弧都过同一点

固定一点 $o$。设 $L_{ijk}(o)$ 是 $L_{ijk}$ 中三段格点路径都经过 $o$ 的部分，起点及终点也算。任意有限 XY 图上有
$$
      \boxed{\quad
       6 L_{ijk}(o)=\langle z_i^2 z_j^2 z_k^2\bar z_o^6\rangle .
            \quad}                                                  \tag{3}
$$
为证，按每条边的总重数展开，每个副本有编号并赋两个方向之一，各带 $J_e/2$，共除以该边重数的阶乘。逐点角积分只要求荷平衡。每点有一样多的正负槽，任取两边的均匀匹配。此即[普通桥](../traceaxis/active.md#普通链的绝对时间)的无时间展开。具体地，若有 $d$ 对槽，每种匹配有权 $1/d!$；指定开放链在此用 $b$ 对，余下的 $d-b$ 对求和给 $(d-b)!/d!$，正是把 $b$ 份停留在单位单纯形积分，另带余下的半径平方的 $d-b$ 次方。沿指定链的边编号选择也抵消相应的阶乘。

在 $i,j,k$ 各放一正一负共六个有编号的标签，重合时亦如此。暂不在 $o$ 匹配。所求事件要求这六枚标签全部通到 $o$，原就在 $o$ 的标签用零长度段。若有任一对先在外面相接，就不可能满足事件。六枚都到达时，$o$ 处还有任意多个从 $o$ 回到 $o$ 的段，独立均匀匹配给三个正端到三个负端的每种排列同样概率。确实置换三个入槽就给不同排列间的双射。因此指定三段接法恰付 $1/6$。

将每个负标签到 $o$ 之间的全段反向，改这三个标签为正，并在 $o$ 放六个额外负标签。$o$ 以外的各点配对数不变，配对权不变。$o$ 处在两边都只取角积分，不付匹配代价。反向后在 $o$ 以外不可能有两枚原标签相互连接，因它们都是正标签。故按编号再反向同三条段即为逆操作。这就得到 (3)。

若图为树，取三条简单路共同的分支点 $o$。允许其中两个标签点相同，此时取该点。三条实际路必经 $o$。树上根角均匀，各边角差独立，所以
$$
       6 L_{ijk}= K_{io} K_{jo} K_{ko}
                         =\sqrt{K_{ij}K_{jk}K_{ki}} .
$$
按三个速率求和即得 (1) 中的迹公式。

## 导数在两个方向的比较

仍在树上。取从点 $x$ 开始的根向，对边 $e$ 写 $g_e$、$k_e$ 为端点间一、二次角相关，置
$$
               r_e=k_e/g_e^2\in(0,1],\qquad
                   R_{xy}=\prod_{e\in[x,y]}r_e .
$$

$k_e\le g_e^2$ 例如见[一维矩 (4)](../arrival/sphere.md#一维矩)。若 $e$ 的近根端为 $u$，置 $d_e=R_{xu}(1-r_e)$。给非零非负测试 $p$，写
$$
   P_x=G(x,p),\qquad
   \beta_{x,e}=\frac1{P_x}\sum_{j:\,e\in[x,j]}G_{xj}p_j .
$$
由独立角差，$2B_x(i,j)/(G_{xi}G_{xj})$ 恰为两条简单路 $[x,i],[x,j]$ 共同部分上的 $r$ 乘积。按该共同部分将一减此乘积望远镜展开，得
$$
          2B_x(p,p)=P_x^2-\sum_e d_e(\beta_{x,e}P_x)^2 .
$$
令 $A_{xy}=\partial_{p_y}(B_x(p,p)/P_x)$。对上式求导得
$$
        \frac{2 A_{xy}}{G_{xy}}=
             R_{xy}+\sum_{e\in[x,y]}d_e(1-\beta_{x,e})^2
                        +\sum_{e\notin[x,y]}d_e\beta_{x,e}^2 .       \tag{4}
$$

对路 $[x,y]$ 上的同一边，两种方向有 $\beta_{x,e}+\beta_{y,e}\le1$。事实上，以 $G_{xj}p_j$ 作权改成 $G_{yj}p_j$ 时，在 $y$ 侧的倍率不小于在 $x$ 侧的倍率。把 $j$ 投到这条路上的分支位置 $u$ 后，倍率就是 $G_{yu}/G_{xu}$，沿路从 $x$ 到 $y$ 每步乘 $g_e^{-2}$。故 $y$ 侧的归一权只增。

沿 $[x,y]$ 的 $\beta_{x,e}$ 不增，故有分点 $u$ 使 $[u,y]$ 上 $\beta_{x,e}\le1/2$，$[x,u]$ 上 $\beta_{y,e}\le1/2$。在两方向的 (4) 分别保留相应的那一段，得
$$
       A_{xy}\ge G_{xy} R_{xu}/8,\qquad
       A_{yx}\ge G_{xy} R_{uy}/8,\qquad
            \sqrt{A_{xy} A_{yx}}\ge\sqrt{K_{xy}}/8 .
$$
该式对 $x=y$ 也成立。取 $p$ 为本征窗，令 $D_{ij}'=v_i A_{ij} p_j/p_i$，限于 $S$。由齐次性每行和为 $\lambda$。对任意非负实向量 $h$，
$$
   \tfrac18 h^{\mathsf T} H h
      \le \sum_{ij}\sqrt{D_{ij}' D_{ji}'}h_i h_j
      \le \sum_{ij}D_{ij}'h_i^2=\lambda\sum_i h_i^2 .
$$
$H$ 非负对称，故 $\lambda\ge\rho(H)/8$。再用
$\operatorname{Tr}H^3\le\rho(H)\operatorname{Tr}H^2=2D\rho(H)$ 即证 (1)。

(3) 能保留在一般图上，但三条实际路不必有指定的公共点。两个方向的 (4) 使用了树的唯一简单路。这里尚未将 (2) 推到一般图。
