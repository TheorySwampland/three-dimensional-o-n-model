# 冻结符号配分比对每一点分别凹

研究推导，待复核。[平方场引理](ray.md)另给出**任意位置**的响应曲率，包含不接触两枚测试标签的位置。图有限，设
$$
     A_J(q)=\log\mathbb E_{\sigma}
       \exp\left(\sum_{ij}J_{ij}\sqrt{q_i q_j}\,\sigma_i\sigma_j\right),
       \qquad K_{xy}^J=\partial_{J_{xy}} A_J,\qquad
         C_{xy,uv}^J=\partial_{J_{uv}}K_{xy}^J .
$$
先验为独立公平符号，$J\ge0$，$q_i\ge0$。把 $\partial_{q_i}$ 记为 $\partial_i$。公式在某些 $q_i=0$ 时均取连续值。

## 一处平方长度

对 $0\le J\le J'$，下列每个 $F$ 分别关于每个 $q_i$ 都是 Bernstein 函数，
$$
      A_J,\qquad K_{xy}^J\quad(x\ne y),\qquad
                                A_{J'}-A_J .                         \tag{1}
$$
特别可令 $J'$ 只增加一个新点的全部边，取其平方长度为一，就得到加任意非负同向场后的**冻结对数增压**。这里分别指固定其余所有位置，$\partial_i F$ 关于 $q_i$ 完全单调。对 $i\ne j$ 还有
$$
        \partial_i\partial_j A_J\ge0
         \quad\text{且分别关于 }q_i,q_j\text{ 完全单调}.             \tag{2}
$$
未断言不同位置的混合高阶导数交错。

确实按 $J$ 及 $q$ 求导得
$$
 \begin{aligned}
       2\partial_i A_J&=\sum_a J_{ia} K^J_{ia}/q_i,\\
       2\partial_i K^J_{xy}
          &=\mathbf1_{\{i\in\{x,y\}\}} K^J_{xy}/q_i
                            +\sum_a J_{ia} C^J_{ia,xy}/q_i,\\
       4\partial_i\partial_j A_J
          &=\left[J_{ij}K^J_{ij}+
                \sum_{a,b}J_{ia}J_{jb} C^J_{ia,jb}\right]/(q_i q_j).
 \end{aligned}                                                       \tag{3}
$$
每一行都可用[端点式 (4)](ray.md#应用于端点平方)，并沿 $J\to J'$ 积分。(1) 的各个读数非负可直接由符号展开看出。

## 下降的强度

取 $q_i\in[0,1]$，规定 $\sum_a J'_{ia}\le D$，对 $A_J,K^J$ 可取 $J'=J$。令 $W=\partial_i F$ 或 $W=\partial_i\partial_j A_J$，则
$$
    0\le-\partial_i W\le 2D^2 W,\qquad
     e^{-2D^2} W(q_i=0)\le W(q)\le W(q_i=0).                        \tag{4}
$$
这是逐份平方表的界。在非负常量 $q_i$ 上改变其它位置时不能套用第二式。对 (1) 的每个 $F$ 还得到
$$
 q_i\partial_i F(q)\ \le\ F(q)-F(q_i=0)
                         \ \le\ e^{2D^2}q_i\partial_i F(q).
$$

若 $J$ 在 $i$ 的每条正星边至少为 $a>0$，且 $r_i=\min_{l:J_{il}>0} q_l$，空集时记零，则对 $A_J,K^J_{xy}$ 的 $W$ 及 (2) 的 $W$ 有
$$
                   -\partial_i W\ge c_{a,D}\,r_i W.                 \tag{5}
$$
若 $i$ 是 $x,y$ 中的一点也无须要求 $xy$ 为正边。事实上，(3) 中的 $C_{ia,xy}$ 当 $x=i$ 时按 [平方场引理](ray.md#应用于端点平方)用的是 $B_{ay}$，下界含 $J_{ia}^2 q_a+J_{iy}^2q_y$，只要 $J_{ia}>0$ 就足够。$A_{J'}-A_J$ 也有 (5)，若正星边集合不变直接积分，若从零增加某条星边则见下一段。

令 $I$ 是 $J'$ 在 $i$ 的正星边终点集，并假设在该星上 $J'_{il}\ge a$。把 $r_i$ 改用 $I$。在直线 $J_t=J+t(J'-J)$ 上，只看 $1/2\le t\le1$ 即可使正星边至少 $a/2$。为免引入其它点的边强总和，改用两段插值，先在 $i$ 的星上把强度由 $J$ 变到 $J'$，再改其它边。第一段的各个 $\partial_i K_{il}^{J_t}$ 在 $t\ge1/2$ 至少保留低半段任一取值的 $e^{-2D}$ 倍。事实上 $e^{2A_J} \partial_i K_{xy}^J$ 关于 $J$ 及所有 $q$ 有非负幂级数，且此处 $A_J$ 变动至多 $D$。幂级数可用 (3) 看出，$e^{A_J}K$ 由符号直接展开，$e^{2A_J} C$ 由[两份符号的同号区和异号区](pair.md#压低两个端点)保留未归一权展开。各点偶度且含 $i$ 的项约去 $q_i$ 后仍是非负幂。这样第一段至少有固定比例的费用享有 (5)，第二段全部享有，故仍有 (5)。

## 真实取样时去掉最小值

取任意有限 $O(N)$ 球面铁磁图的平方表 $q_l=X_l^2$，允许真实图与测量的符号图边强不同。假设 $I$ 的大小有界，其各点在两张图上的总入射强度都有界，在符号插值时使用较大一张图。真实图可加任意方向的有界单点场。对 $I$ 内有固定值一的鬼点无须取样。对任意有界非负权 $L$，若固定 $I$ 外的平方后 $L$ 对 $I$ 中每个平方不减，则 (5) 还给出
$$
 \boxed{\qquad
   \mathbb E\!\left[L(-\partial_i W)\mid q_{I^c}\right]
                \ge c\,\mathbb E[LW\mid q_{I^c}] .
       \qquad}                                                       \tag{6}
$$
常数只依赖 $N,a,D$ 及上述局部界，假设 $I$ 非空。对 (1) 的前两项和 (2) 用 $J'=J$，第三项用 $J'$ 的星。

确实 (3) 及上一段的非负幂级数同样给出，当 $I$ 上的各个平方只增大时，$W$ 至少保留固定比例。在 $J_t$ 上逐份使用这一点即可处理增压。真实条件律由有限能量与 $I$ 上各自独立的 $\mathrm{Beta}(1/2,(N-1)/2)$ 先验一致可比。把每份先验限制在 $[1/2,1]$ 再归一后可逐点单调耦合，因此 $LW$ 的积分至少有固定比例落在 $r_i\ge1/2$。结合 (5) 即得 (6)。

这里没有对真实环境的热漂移定号。即便平方表上的对数增压逐点凹，真实场改变记录时乘入的是其指数，且记录的条件律本身依赖其余各点。对照[实场密度比](../doubling/likelihood.md#全表的系数)，(4)–(6) 控制对数的梯度与下降速度。
