# 给定共面端角时的磁化长度与轴投影扭转

固定有限铁磁球面图，$2\le N\le4$。允许任意非负共面场腿 $A_{is}$，它们在同一点可以有不同方向。取所用平面为 $P$，令 $z_i=X_i+\mathrm iY_i$。令端角为 $\theta_s$，场作用为
$$
                        \sum_{i,s} A_{is}\Re(z_i e^{-\mathrm i\theta_s}).
$$
下标 $\theta$ 表示该模型，$0$ 表示所有端角对齐。以下结论也适用于更高分量，只要在 $P^\perp$ 的方向图上，全部半径缩放下的实际边点积两两正关联。

## 任意角度的磁化

对任意非负整数 $a_i,b_i$，
$$
           \left|\left\langle\prod_i z_i^{a_i}\bar z_i^{b_i}
                         \right\rangle_\theta\right|
                 \le\left\langle\prod_i z_i^{a_i}\bar z_i^{b_i}
                         \right\rangle_0 .                           \tag{1}
$$
特别地，$\big|\langle\sigma_i\rangle_\theta\big|
\le\big|\langle\sigma_i\rangle_0\big|$，因为平面外的均值为零。

先证明圆周版本。令 $Z(A)$ 为圆周图上各边扭转为 $A$ 的配分，将场腿也视为接到同一固定角零点的边。按[和差角式 (6)](angle-four.md#圆周上的两副本)，$Z(A)/Z(0)$ 关于任一条边的强度不增。更一般地，若在扭转图中加入作用 $t\cos(k\cdot\phi+\gamma)$，在未扭转图中对应加入 $t\cos(k\cdot\phi)$，则在 $t=0$ 的相同比值导数非正。这里 $\phi$ 为各点角，$k$ 为任意整数列。确实，和差角变换中两个插入的差为
$-2\sin(k\cdot u+\gamma/2)\sin(k\cdot v+\gamma/2)$，其余各边的展开使积分为负的平方和。取使复角矩实部最大的 $\gamma$，即可得归一化角矩的绝对值比较。

其余维数，固定每点的 $r_i=|z_i|$。条件平面角为圆周模型，以上比较在每个 $r$ 下成立。对齐的条件角矩乘上 $\prod r_i^{a_i+b_i}$ 后是各 $r_i$ 的非负递增函数，由圆周 Ginibre 得到。端角改变后的长度边缘相对对齐时的边缘，密度比正比于条件圆周配分比。该比由和差角式对每个 $r_i$ 不增。对齐的长度律满足[两块格条件](angle-four.md#球面图的正混合)，故 FKG 得 (1)。证明还允许原图边在 $P$ 平面有任意实扭转而保持 $P^\perp$ 不动，右端仍用全部对齐且无扭转的模型。

## 独立增场腿

取 $\theta_s=t v_s$，相应角刚度用[任意场腿式 (4)](stiffness.md#三种检验)。在点 $i$ 增加一条强度 $b$、方向角 $tw$ 的场腿，$w$ 可以任意。则
$$
                             \partial_b D_A(v,w)\ge0 .              \tag{2}
$$
事实上，对端角配分比作 $b$ 的对数配分导数差，所得为
$\langle\Re(z_i e^{-\mathrm i tw})\rangle_\theta-
\langle X_i\rangle_0$，由 (1) 非正。取 $t$ 的二次项即得 (2)。

特别是[端角刚度判据的式 (7)](stiffness.md#一种矩阵写法)在所讨论的维数和假设下无条件成立。它是 (2) 在 $b=0$ 处对 $w$ 取最小值的结果。对内边 $e$ 仅在 $P$ 平面中另加耦合 $t\Re(z_i\bar z_j)$ 时，(1) 同样给出相应的对齐刚度关于 $t$ 不减。此处假设 $P^\perp$ 的强度不变。因此还没有由 (1) 得到[各向同性的内边导数](stiffness.md#三种检验)，后者还包括其它坐标的贡献。
