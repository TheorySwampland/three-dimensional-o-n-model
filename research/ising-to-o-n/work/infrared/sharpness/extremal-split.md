# 标记高斯极小图的割与二阶变分

沿用[负极小点](../extremal-mark.md)。若有负例，以最少标记总数 $n$ 取全局极小值 $r<1$。在取到极小值的图上记 $R_v=|X_v|^2$、各点标记重数 $t_v$，精度 $D$ 的非对角元为 $-J_{uv}\le0$，探针为不同点 $i,j$。在以 $\prod R_v^{t_v}$ 重权的 $N$ 分量高斯律下，写
$$
 a=\mathbb E R_i,\quad b=\mathbb E R_j,\quad
 T=R_iR_j-rbR_i-raR_j+rab,\qquad
             L_{uv}=\mathbb E[T X_u\cdot X_v].
$$
这里 $N\ge2$。前述极小点的性质为 $\mathbb E T=0$，$L$ 逐项非负，且在对角和已有边上为零。

## 标记拆分给出的割界

固定点 $k$，写 $t=t_k,\ J_u=J_{ku}$。设
$$
 \Delta_k=(1-r)(b\mathbf1_{k=i}+a\mathbf1_{k=j}),\qquad
 W_k=\mathbb E(T/R_k)\quad(t>0)
$$
并在 $t=0$ 约定 $W_k=0$。令 $\mathcal G_k$ 是邻居上的带权图，边权 $q_{uv}=J_u J_v L_{uv}$，只留严格正的边。由[精度梯度式 (2)](../extremal-mark.md#精度梯度与缺边)，其总权为
$$
                B_k=t(N+2t-2)W_k+(N+4t)\Delta_k>0.                   \tag{1}
$$
若 $t>0$，则 $W_k>0$。

**结论。** 对 $\mathcal G_k$ 的任意二分，跨割边的权重和为 $C$。对每个整数 $0\le s\le t$ 且 $s\equiv t\pmod 2$，有
$$
  \boxed{\quad 2C-B_k\le
       \big[(N-2)t+2s^2\big]W_k+(N-4s)\Delta_k .\quad}               \tag{2}
$$
特别地，若 $t\ge2$，或 $k$ 是探针且 $t\ge1$，则 $\mathcal G_k$ 不是二分图。这样的点在其邻居间的缺边上必须有奇圈。一般地，若 $\mathcal G_k$ 色数为 $m$，则 (2) 右侧至少为 $\epsilon_m B_k$，其中 $m$ 偶时 $\epsilon_m=1/(m-1)$，$m$ 奇时 $\epsilon_m=1/m$。因为将一个合法着色的全部颜色尽量平分为两组，均匀随机选取时每条边跨割的概率为 $(1+\epsilon_m)/2$。非二分性由 $m=2$ 的情形取 $s=t\bmod 2$ 得到。

**证明。** 将 $k$ 分成两个点，变量为 $X_k+Z,X_k-Z$。给每个邻居指定所属侧 $\eta_u=\pm1$，原来强度 $J_u$ 的边只接至该侧。先取 $Z$ 标准独立中心高斯乘 $\sqrt\varepsilon$。在联合密度中加入
$$
                 \exp(Z\cdot Y),\qquad  Y=\sum_u \eta_u J_u X_u .
$$
除标记与探针外，其余量均按原来的图。这个高斯操作给出合法的精度矩阵。确实，换成两个新变量后，原来接 $k$ 的作用准确变成侧边作用，两新点间的作用强度为 $(\varepsilon^{-1}-D_{kk})/4>0$，精度对小 $\varepsilon>0$ 正定，因积掉 $Z$ 后只增加 $\varepsilon|Y|^2/2$ 的作用。

在两侧各分配 $(t+s)/2,(t-s)/2$ 个标记。若 $k$ 为探针则将该探针放在第二侧。再作一张图，保持所有邻边不动，只把两侧的标记数与探针位置互换。两张图各有 $n$ 枚标记。两者在零处的比值均为 $r$，故右导数都非负。对未归一积分与探针插入的导数，正是用 $T$ 所示四项线性组合，再除以原配分及 $ab$。在 (2) 的推导中先只除以原配分。

设 $P(X)=|X|^{2t}$。分配后标记因子对 $Z$ 在零处的一阶梯度为 $2s X_k R_k^{t-1}$，第二张图反号。半个 Laplace 算子给
$$
       \big[(N-2)t+2s^2\big]R_k^{t-1}.
$$
这两项在 $t=0$ 时均取零。探针若在 $k=i$，则 $T$ 的变化为
$(R_j-r b)(-2X_k\cdot Z+|Z|^2)$，在第二张图中把线性项反号。故来自二阶探针项及它和标记一阶项的交量为 $(N-4s)\Delta_k$。$k=j$ 时交换两探针即可。与 $\exp(Z\cdot Y)$ 的一阶项相乘的交量在两张图平均后消失。剩下
$$
                   \tfrac12\mathbb E[T |Y|^2]=B_k-2C .
$$
这些计算等同于将 $Z$ 的方差从零向右求导，可先用高斯矩公式积掉 $Z$，余下是系数关于 $\varepsilon$ 解析的多项式乘 $\exp(\varepsilon|Y|^2/2)$，由原精度的正定性可逐项求导。两张图右导数的平均非负即得 (2)。

## Hessian

令 $H$ 是任意已有边 $X_u\cdot X_v$ 和对角 $R_u$ 的实线性组合。更一般地，可在 $L_{uv}=0$ 的缺边上取非负系数。则
$$
     \mathbb E[T H^2]\ge
             2r\operatorname{Cov}(R_i,H)\operatorname{Cov}(R_j,H).      \tag{3}
$$
事实上精度改变对应密度乘 $e^{zH}$，对小正 $z$ 合法，且 $\mathbb E[T H]=0$。将
$$
 \mathbb E[R_i R_j e^{zH}]\mathbb E[e^{zH}]
       -r\,\mathbb E[R_i e^{zH}]\mathbb E[R_j e^{zH}]
$$
在零处求二阶导数，得 (3)。只用已有边及对角时，可对 (3) 极化得到半正定矩阵。每个 $(DX)_u\cdot X_u$ 均为零方向，因为在精度矩阵上作单个顶点的正对角合同不改变比值，二阶切向修正仍只支于已有边及对角，故一阶导数贡献为零。

## 作用于一行高斯残差

设 $Y=\sum_{u\ne k}c_u X_u$，$c$ 支撑在 $k$ 的邻居上。若邻居 $u,v$ 之间缺边，要求 $J_uc_v+J_vc_u=0$，或允许当 $L_{uv}=0$ 时取非正值。则
$$
                        H=(DX)_k\cdot Y
$$
可用于 (3)。特别，若邻居间全部缺边组成的图为二分图，可取 $c_u=\pm J_u$，同一条缺边两端异号。

两个具体情形如下。

1. 若 $k$ 非探针且只有一枚标记，令
$$
    G_{uv}=\tfrac12 D_{kk} L_{uv}+
             \mathbb E[T X_u\cdot X_v/R_k],\qquad
    p_\ell(c)=\mathbb E[(R_\ell-\mathbb E R_\ell)X_k\cdot Y/R_k]
                           \quad(\ell=i,j),
$$
矩阵只取 $k$ 的邻居。则
$$
              GJ=0,\qquad c^{\mathsf T}Gc\ge 4r p_i(c)p_j(c) .        \tag{4}
$$
2. 若 $k=i$ 且没有标记，改用
$$
            G_{uv}=\tfrac12 D_{ii} L_{uv}
                      +\mathbb E[(R_j-r b)X_u\cdot X_v] .
$$
则
$$
                        GJ=0,\qquad c^{\mathsf T}Gc\ge0 .            \tag{5}
$$
例如在第二种情形，若 $i$ 只有两个邻居 $u,v$，则 $J_uJ_v L_{uv}=N(1-r)b$，而 (5) 迫使
$$
       \mathbb E[(R_j-r b)X_u\cdot X_v]
                     \le-\tfrac12 D_{ii} L_{uv}<0 .
$$
的确 $c_u=J_u,c_v=-J_v$ 时 $c^{\mathsf T}G c=-4J_uJ_v G_{uv}$。

验证这两式只需在未重权高斯中对 $X_k$ 分部积分。将其他点的标记积记为 $P_0$。前一种情形中 $T$ 不含 $X_k$，有
$$
 \begin{aligned}
 \mathbb E[T H^2]
   &=D_{kk}\mathbb E[T |Y|^2]+2\mathbb E[T |Y|^2/R_k],\\
 \operatorname{Cov}(R_\ell,H)&=2p_\ell(c) .
 \end{aligned}
$$
第一式来自在 $P_0 R_k T$ 上求两次 $Y\cdot\nabla_{X_k}$，第二式只求一次。后一种情形对 $P_0 T$ 求导，同样有
$$
    \mathbb E[T H^2]=D_{ii}\mathbb E[T |Y|^2]+
                           2\mathbb E[(R_j-rb)|Y|^2],
             \qquad \operatorname{Cov}(R_j,H)=0 .
$$
于是 (3) 给出相应二次型。为验证 $GJ=0$，对邻居 $u$ 以 $Y=X_u$ 作一次分部积分。由 $L_{ku}=0$，
$\mathbb E[T(DX)_k\cdot X_u]=-(LJ)_u$。它在第一种情形等于 $2\mathbb E[T X_k\cdot X_u/R_k]$，给定其余点后先消去 $R_k$ 标记，便可将分子中的 $X_k$ 换为 $\sum J_v X_v/D_{kk}$。后一种情形则等于 $2\mathbb E[(R_j-r b)X_i\cdot X_u]$，同样取条件高斯均值即可。

这些是负极小值的必要条件。仍容许邻居间有非二分的正缺边图，也没有从 (4) 排除单标记情形。
