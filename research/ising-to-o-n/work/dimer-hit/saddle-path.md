# 大分量两键的相对误差与两条不交路径

## 结论

固定正整数 $n$ 和 $M<\infty$。在至多 $n$ 个顶点的有限图上取单位 $O(N)$ 自旋，零场，独立均匀球面先验，作用为
$$
                     N\sum_{a<b}J_{ab}\,s_a\cdot s_b ,
                      \qquad 0\le J_{ab}\le M .
$$
允许任意缺边，所有强度可以随 $N$ 变化。记 $C_{ab}=s_a\cdot s_b$，$g_{ab}=\langle C_{ab}\rangle$，$g=(g_{ab})$。记 $G$ 为[相关矩阵鞍点](cubic/saddle.md#约束鞍点)，即正定、对角全一，且 $G^{-1}$ 的非对角元是 $-J_{ab}$。令
$$
 V=G^{\circ 2},\qquad x_{ab}(i)=G_{ia}G_{ib},\qquad
 m_{ab}=V^{-1}x_{ab},\qquad
 L_{ab,cd}=G_{ac}G_{bd}+G_{ad}G_{bc}-2 x_{ab}^{\mathsf T}m_{cd}.
$$
$\circ 2$ 表示逐项平方。

路径一律简单，权重为沿途 $J$ 的乘积，空路权一。
记 $\mathcal D_{ab,cd}$ 为两条**顶点不交**路径的权重乘积之和，两条路径分别从 $a,b$ 到 $c,d$ 的某一排列。允许共端点的两个测量读数，这时交叠标签处只能用空路。以下总设 $a\ne b$、$c\ne d$。

**定理。** 存在只依赖 $n,M$ 的正常数 $c_*,C_*$ 和 $N_0$，使
$$
 \boxed{\begin{aligned}
       c_*\,\mathcal D_{ab,cd}\ \le\ L_{ab,cd}
                           &\ \le\ C_*\,\mathcal D_{ab,cd},\\
       |N\operatorname{Cov}(C_{ab},C_{cd})-L_{ab,cd}|
                           &\ \le\frac{C_*}{N} L_{ab,cd}
                                     \qquad(N\ge N_0).
 \end{aligned}}                                                       \tag{1}
$$
故在该范围内任意两键正关联。在 $\mathcal D=0$ 时严格等于零，$\mathcal D>0$ 时对充分大的 $N$ 严格为正。还可取到[增广逆矩阵条件](glue.md#等价的二点端部修正)，见末节。

[四端的交叉乘积误差](cubic/cross.md#结论)已有主项 $L$ 及误差 $O_n((G_{ac}G_{bd}+G_{ad}G_{bc})/N)$，允许任意大耦合。但交叉乘积可能完全由穿过同一个割点的路径贡献，远大于 $L$。这里通过一组矩阵的路径下界把误差压到主项的相对量级。本页的 $\mathcal D$ 只用简单路径，所得 $N_0$ 目前依赖缩放后的强度上界。共端点的情形已有[无强度上界的证明](cubic/uniform.md)。

## 两条不交路改走到同一点

先给出一个有向图的引理。考虑固定有限状态集上的一列非负次随机矩阵 $P$，另有吸收点 $+,-$ 及到它们的转移概率。含吸收转移的每行总和为一。正吸收只从 $c$ 发生，负吸收只从 $d$ 发生，$c\ne d$。设这些概率都有极限，且极限链从各点出发都几乎必然吸收。令
$$
      r_x=\Pr_x(\text{在 }+\text{ 吸收})-
                          \Pr_x(\text{在 }-\text{ 吸收}),\qquad
                        r_x^*=\lim r_x .
$$
极限存在，因为 $I-P$ 的逆连续。以下用 $P$ 的沿路乘积 $\pi(\gamma)$ 作有向路径权。

给两个起点 $a,b\notin\{c,d\}$，允许 $a=b$。给一条 $a$ 到 $c$ 的路径 $\gamma$ 和一条 $b$ 到 $d$ 的路径 $\eta$，要求顶点不交，若 $a=b$ 则只在共同起点相交。假定 $r_a^*=r_b^*=0$。则存在一点 $v$ 满足 $r_v^*\ne0$，以及从 $a,b$ 到 $v$ 的两条路径 $\gamma',\eta'$，它们只在 $v$ 和可能共有的起点相交，且沿此序列
$$
               \pi(\gamma')\,\pi(\eta')\gtrsim
                                           \pi(\gamma)\,\pi(\eta).    \tag{2}
$$
常数可依赖极限链。若 $a=b$，允许新路径是同一条一步边走两遍。

**证明。** 称 $r_x^*=0$ 的点为零点。用极限链的正概率转移，从 $a$ 走一条到吸收点的有限路径。在第一次离开零点集之前停下，记最后一点为 $y$。于是从 $y$ 有一条出边到严格正或负的点，吸收点也按正负计。由调和性，从 $y$ 至少有一个正出口和一个负出口。

从任一严格正的点，都有一条只走严格正点的路径抵达正吸收点，且每步有严格正的极限概率。否则从该点可达的严格正点集中，出界只会到非正值。因几乎必然吸收，从该集合退出必然发生，与调和性矛盾。对负值同理。

在刚才从 $a$ 到 $y$ 的零点路径上，取最后一处与 $\gamma\cup\eta$ 相交的顶点 $z$。若 $z$ 在 $\gamma$ 上，保留 $\gamma$ 到 $z$ 的前缀，接上零点路径从 $z$ 至 $y$ 的后段，再从 $y$ 经负出口走负点路径到 $d$。这里负出口不会直接吸收，否则 $y=d$，这会迫使 $z=d$，与 $d$ 不在 $\gamma$ 上矛盾。

在上述改走的路径上，过 $z$ 后首次接触 $\eta$ 的点 $v$ 必是严格负点。保留到该点的路径和 $\eta$ 到该点的前缀，去掉可能的回路。所得两条路径满足相交要求。新增若干步的概率均有正下界，删去任何段只会提高路径权，故得到 (2)。若 $z$ 在 $\eta$ 上，则从 $\eta$ 的前缀接零点路径，随后走正出口，直至首次接触 $\gamma$。这证明了引理。

## 逆矩阵中经过指定点的路径

以下所有无下标比较常数只依赖矩阵阶数上界 $n$ 和精度对角上界 $K$。在抽出的子列上论证时，允许常数依赖该子列，最后以反例列排除统一比较失败。任取正定相关矩阵 $G$，满足
$$
                 G^{-1}=\operatorname{diag}(D)-J,\qquad
                      J_{ij}\ge0,\quad J_{ii}=0,\quad D_i\le K .
$$
以上缩放耦合情形中 $D_i=1+\sum_jJ_{ij}G_{ij}\le1+(n-1)M$。总有 $1\le D_i\le K$，$J_{ij}\le K$，谱下界 $G\succeq I/(nK)$。这些条件在取主子矩阵时保持，因为精度作 Schur 补只会减小对角元并使边强增加。由[逐项平方](cubic/saddle.md#逐项平方保逆-m-矩阵)和[几何平均](cubic/cross.md#对角约束与几何平均)，
$$
             Z=V^{-1},\qquad Z_{ij}\le0\quad(i\ne j),\qquad
             m_{pq}=Zx_{pq}\ge0 .
$$

记 $w(\gamma)$ 为按 $J$ 的路径乘积。下面同时需要三个下界。

1. 对任意 $p,q$，
$$
                    G_{pq}\asymp \sum_{\gamma:p\to q}w(\gamma).
                                                                        \tag{3}
$$
2. 对 $i\ne j$，若有两条从 $i$ 到 $j$ 的内部顶点不交的简单路径 $\gamma,\eta$，允许两次都是直达边，则
$$
                       -Z_{ij}\gtrsim w(\gamma)w(\eta).                \tag{4}
$$
3. 若一条从 $p$ 到 $q$ 的简单路径 $\xi$ 经过 $i$，则
$$
                         m_{pq}(i)\gtrsim w(\xi).                     \tag{5}
$$
$p=q$ 时只考虑空路，$m_{pp}$ 恰为第 $p$ 个单位列。

式 (3) 来自逆阵的简单路径展开。具体地，将 $G^{-1}$ 记作 $Q$。在 $p$ 点作 Schur 补，$p\ne q$ 时有
$G_{pq}=G_{pp}\sum_{j\ne p}J_{pj}(Q_{-p}^{-1})_{jq}$，其中 $Q_{-p}$ 表示删除 $p$ 后的主子矩阵。反复使用，系数是各步接地后的对角元乘积。每个对角元介于 $1/K$ 和一之间，下界由正定 Schur 补，上界由条件协方差不增。还可得到
$G_{pq}\ge G_{pi}G_{iq}$，因为给定 $i$ 后的条件协方差逐项非负。

由阶数归纳证 (4)、(5)。一阶情形直接成立。先令 $I$ 为 $i$ 以外的位置，$G_*=G_{II}$，相应的 $m$ 记作 $m^*$。由 $G_{Ii}=G_* J_{Ii}/D_i$，对平方矩阵 $V$ 作分块求逆，有
$$
         -Z_{ij}
            =\frac{Z_{ii}}{D_i^2}
                \sum_{k,l\ne i} J_{ik}J_{il}\,m_{kl}^*(j).
$$
若 $\gamma,\eta$ 的第一步分别到 $k,l$，将两条余下路径在 $j$ 拼起来，就得到 $I$ 中从 $k$ 到 $l$ 经过 $j$ 的简单路径。两条都直达时是空路。由归纳假设、$Z_{ii}\ge1$ 及 $G_*$ 的精度边强不减，保留该项便得 (4)。

为证 (5)，只须看 $i,p,q$ 在同一正边分量内的情形，且 $p\ne q$。在该分量上设
$$
 A_x=\frac{G_{xp}}{G_{ip}},\quad B_x=\frac{G_{xq}}{G_{iq}},\quad
        w_x=A_x+B_x,\quad r_x=\frac{A_x-B_x}{w_x}.
$$
由 $ZV=I$，展开平方恰有
$$
 \frac{2m_{pq}(i)}{G_{ip}G_{iq}}
  =\frac{\mathbf1_{i=p}}{G_{ip}^2}
     +\frac{\mathbf1_{i=q}}{G_{iq}^2}
        +\sum_{x\ne i}(-Z_{ix})\,w_x^2 r_x^2 .                       \tag{6}
$$
故在 $i=p$ 或 $q$ 时由 (3) 已得所求。

现设 $i$ 不在两端。任取一列允许的矩阵，限制到有固定正权路径 $\xi$ 的子列。可以令支撑及所用的连通分量固定。定义一个在 $p,q$ 处有吸收的链，
$$
 P_{xy}=\frac{J_{xy}w_y}{D_x w_x},\quad
 P_{p+}=\frac1{D_p w_p G_{ip}},\qquad
 P_{q-}=\frac1{D_q w_q G_{iq}} .
$$
由 $Qw=\mathbf e_p/G_{ip}+\mathbf e_q/G_{iq}$，行和为一，且 $r$ 正是两种吸收的概率差。极限吸收性也自动成立。事实上未吸收的矩阵与 $\operatorname{diag}(D)^{-1/2}J\operatorname{diag}(D)^{-1/2}$ 相似，其谱半径由 $Q=G^{-1}\succeq I/n$ 和 $D_i\le K$ 控制在 $1-1/(nK)$ 以内。这里用了非负对称阵的谱半径等于最大特征值。抽子列使所有转移概率收敛，即满足 (2) 的假设。对任意简单有向路径 $\gamma$，
$$
            \pi(\gamma)
                  =w(\gamma)\frac{w_{\rm 终}}{w_{\rm 起}}
                                  \prod_{x\in\gamma,\ x\ne{\rm 终}}D_x^{-1}
                  \asymp w(\gamma)\frac{w_{\rm 终}}{w_{\rm 起}}.        \tag{7}
$$
这里 $w(\gamma)$ 用圆括号标明路径权，$w_x$ 是上述顶点值。

将 $\xi$ 从 $i$ 处分成到 $p,q$ 的两条路径，起点同为 $i$，且 $r_i=0$。按 (2) 得到两条只在两端相交的 $i$ 到 $v$ 路径 $\gamma',\eta'$，且 $r_v^*\ne0$。用 (4)、(6)、(7)，得到
$$
 \begin{aligned}
       m_{pq}(i)
        &\gtrsim G_{ip}G_{iq} w_v^2\,w(\gamma')w(\eta')\\
        &\gtrsim G_{ip}G_{iq} w_p w_q\,w(\xi)
         \ \ge\ w(\xi)
 \end{aligned}
$$
至正常数因子。最后用 $w_p\ge 1/G_{ip},\ w_q\ge 1/G_{iq}$。若统一下界失败，有一列该比值趋于零，和刚才的子列下界矛盾。归纳完成。

## 两条路径控制鞍点响应

先证 $L_{ab,cd}\gtrsim\mathcal D_{ab,cd}$。共端点情形就是[共根鞍点下界 (3)](cubic/saddle.md#消去不含路径的项)，因为剩下一条路径必须避开公共端点。现设四点不同，固定 $a\to c,\ b\to d$ 两条顶点不交的正权路径 $\gamma,\eta$。以下只须下界它们的一项，另一排列由交换标签得到，路径数有固定上界。

令 $P=G_{ac}G_{bd},\,Q'=G_{ad}G_{bc}$。由[交叉乘积公式 (2)](cubic/cross.md#结论)，有
$$
               L_{ab,cd}\ge(\sqrt P-\sqrt{Q'})^2 .
$$
又 $P\gtrsim w(\gamma)w(\eta)$，所以若所需下界失败，沿反例列必有 $Q'/P\to1$。因而只须考虑四点同分量的情形。按上一节取 $i=a,\ p=c,\ q=d$，此时
$$
                  r_a=0,\qquad r_b=\frac{Q'-P}{Q'+P}\longrightarrow0 .
$$
又有精确式
$$
         L_{ab,cd}=G_{ac}G_{ad}\sum_v m_{ab}(v)w_v^2 r_v^2,           \tag{8}
$$
因为展开右边后，对两项平方用 $V m_{ab}=x_{ab}$ 即得 (8)。

再按 (2) 取交点 $v$，$r_v^*\ne0$。此时新路径恰好拼成一条由 $a$ 至 $b$ 经过 $v$ 的简单路。代入 (5)、(7)、(8)，得到
$$
 \begin{aligned}
        L_{ab,cd}&\gtrsim G_{ac}G_{ad}\,w_v^2 w(\gamma')w(\eta')\\
                 &\gtrsim G_{ac}G_{ad}\,w_c w_d\, w(\gamma) w(\eta)
                  \ \gtrsim\ w(\gamma) w(\eta),
 \end{aligned}
$$
排除反例。这里两次使用 (2) 的作用不同。第一次由一条经过指定点的路径找一个含该点的圈，以使用平方矩阵的逆。第二次由两条不交的路径找一条经过指定点的路径，以使用平方矩阵的几何平均。

## 按支撑控制误差

下面只用[有界缩放耦合上的鞍点展开](cubic/saddle.md#一致余项)。在整个 $[0,M]^{\binom n2}$ 上，
$$
                 N\operatorname{Cov}(C_{ab},C_{cd})-L_{ab,cd}
                                    = O_{C^k(n,M)}(1/N)              \tag{9}
$$
对每个固定 $k$ 成立。确实，按鞍点展开对 $N^{-1}\log Z$ 取两次源导数，主项为受限逆 Hessian，其对应矩阵元是[对角约束公式](cubic/cross.md#对角约束与几何平均)中的 $L$。主项自身也有同样范围的一致 $C^k$ 界。

若支撑内没有上述两条不交路径，两个读数的协方差为零。对四个不同标签，可在源汇各增一点接到两组端点，按点容量一的最大流最小割定理，删去至多一个原顶点就能把两组端点分开。若有这样的一个点，给定其自旋后两侧条件独立，而且各侧点积的条件分布与该点方向无关。若本来就分开，直接独立。共端点情形只须删去共同点作同一论证。这里分开允许某组的一个标签恰为被删的点。故 (9) 中的两项在这样的支撑上分别为零，主项用固定耦合的大 $N$ 极限。

对 (9) 的左边及主项各自使用有限维微积分恒等式
$$
       F(J)=\sum_{S\subseteq \binom{[n]}2}
             \int_{[0,J]_S}\partial_S F(x_S,0)\,dx_S ,
                \qquad \partial_S=\prod_{e\in S}\partial_{J_e}.
                                                                         \tag{10}
$$
每个非零项的支撑 $S$ 均含两条所需路径。故其积分盒体积至多为相应路径乘积乘 $\max(1,M)^{\binom n2}$。求和给 $L_{ab,cd}\lesssim\mathcal D_{ab,cd}$ 和误差 $O_{n,M}(\mathcal D_{ab,cd}/N)$。结合 (8) 后所证下界得到 (1)。

## 增广矩阵也有相对控制

写 $U_{pq}$ 为由第 $p,q$ 个单位列组成的矩阵，$J$ 在矩阵位置按对角零对称化。用缩放后的耦合求导，令
$$
 \begin{aligned}
 Y^{pq}&=\partial_{J_{pq}}(g^{-1}+J),\\
 B^{pq}&=Y^{pq}
    -\frac{g_{pq}(N+1)}{N^2-g_{pq}^2}
             U_{pq}\begin{pmatrix}N&-g_{pq}\\-g_{pq}&N\end{pmatrix}
                           U_{pq}^{\mathsf T},\\
 R_i&=2m_{pq}(i)-G_{pq}(\mathbf1_{i=p}+\mathbf1_{i=q}),\qquad
 H_i=\sum_{\xi:p\to i\to q}w(\xi).
 \end{aligned}
$$
$H_i$ 的求和只过简单路径。$Y^{pq},B^{pq}$ 正是[未增广](direct.md)和[增广](glue.md)的矩阵，因为这里实际耦合为 $NJ$。有
$$
  R_i\asymp H_i,\qquad
     -\frac{C_{n,M}}{N}\operatorname{diag}(R)
          \preceq B^{pq}-\operatorname{diag}(R)
          \preceq \frac{C_{n,M}}{N}\operatorname{diag}(R).          \tag{11}
$$
于是任意两键的[根号锐下界及上界](direct.md#结论)也适用。

先证 $R_i\gtrsim H_i$。非端点由 (5) 即得。在 $p$ 处，(6) 给出
$$
       R_p=\frac1{G_{pq}}\sum_{j\ne p}(-Z_{pj})
                                (G_{jq}-G_{jp}G_{pq})^2
$$
于 $p,q$ 连通时成立。选权最大的简单 $p$ 到 $q$ 路，首步到 $j$。按 (4)，$-Z_{pj}\gtrsim J_{pj}^2$。括号是接地 $p$ 后的协方差，按 (3) 的路径展开至少为余下路径权的正常数倍。因此 $R_p\gtrsim G_{pq}\asymp H_p$。$q$ 同理。不连通时这些量都为零。

由一致鞍点展开，$g=G+O_{C^k}(1/N)$，取逆也成立。对 $G^{-1}+J=\operatorname{diag}(D)$ 微分，并从 $G$ 的对角恒等于一得到
$$
                   V\,\partial_{J_{pq}}D=2 x_{pq}.
$$
故 $B^{pq}-\operatorname{diag}(R)=O_{C^k}(1/N)$。在一张给定支撑图上，若不存在通过 $i$ 的简单 $p$ 到 $q$ 路，则 $Y^{pq}$ 的第 $i$ 行列为零，见[割点的精确消去](direct.md#割点的精确消去)。这里也可直接在 $pq$ 处新增测量边，沿割点将 $g^{-1}+J$ 分解到不同块，只有含新增边的块的导数可能非零。若两端原来不连通，新增桥边在零强度时的导数为零，由单边均值关于 $NJ_{pq}$ 在零处的导数为 $1/N$ 即得。增广修正仅见端点，断开时也为零。所以 $B^{pq}$ 以及由极限得到的对角主项都有相同的支撑限制。

将 (10) 用在每个矩阵元。主项满足 $R_i\lesssim H_i$，误差的 $ij$ 元至多为 $C_{n,M}\min(H_i,H_j)/N$。在任意实列上用 $\min(H_i,H_j)\le\sqrt{H_iH_j}$ 及 Cauchy，得到 (11)。因此取到足够大的分量数后，增广矩阵的核恰好为仅支撑在全部简单 $p$ 到 $q$ 路以外的列。

式 (1)、(11) 中的统一性都允许实际耦合趋向零，且不对各条边的相对大小作限制。证明用到了 $\operatorname{diag}(G^{-1})$ 的统一上界。若去掉 $M$ 的限制，极限吸收链可能不再几乎必然吸收，(7) 也会失去对原路径权的一致比较。
