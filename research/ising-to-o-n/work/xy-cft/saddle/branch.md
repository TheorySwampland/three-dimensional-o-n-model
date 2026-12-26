# 分量各自秩一时的正源跨割补偿

**有限图定理，研究推导待复核。** 设有限零场自由铁磁 XY 图上 $z_i=e^{\mathrm i\theta_i}$，先验为独立 Haar 概率，边权为 $\exp(J_{ij}\operatorname{Re} z_i\bar z_j)$，$J_{ij}\ge0$。记 $Z_h=\sum h_i z_i$ 和 $G(h,k)=\mathbb E Z_h\bar Z_k$，均取实系数表。把顶点分成 $L,F,R$，其中 $L,R$ 间无正边。取非负源 $u,v$ 分别支于 $L,R$。

假定 $L$ 内每个承载 $u$ 的连通分量 $D$ 各有一对非负向量 $a,b$，使
$$
                    J_{is}=2a_i b_s\qquad(i\in D,\ s\in F).
$$
向量可随 $D$ 改变。允许任意多个分量共用同一批出口，割边总秩不受限，$R$ 的接法任意。各侧内部可以有回路，边强没有小量条件。

存在只依赖于 $u$ 及图的确定非负表 $p$ 支于 $F$，使
$$
      \boxed{\qquad G(p,g)\le G(u,g)\le 2G(p,g)
                         \quad (g\ge0,\ \operatorname{supp} g\subseteq F\cup R).\qquad}      \tag{1}
$$
特别是 $w=2p$ 满足 [Ising I 的正二次响应](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Harnack/Point.lean#L15)
$$
          2G(u,v)\le 2G(w,u+v)-G(w,w).                               \tag{2}
$$
这是因为 $G(p,p)\le G(p,u)$ 且 $G(u,v)\le2G(p,v)$。若任一源还在 $F$ 上有非负额外部分，给 $w$ 加上两份额外源的和即可。事实上 (2) 等价于 $G(u+v-w,u+v-w)\le G(u,u)+G(v,v)$，加回额外源后左边不变，右边不减。

与[单个秩一割的整体删除](../../large-charge/obstacleloss.md)和[一对共同出口](../../large-charge/schurpositive.md)相比，这里只要求跨割项，利用了对所有外端同时成立的两侧估计，无须把不同分量的预测误差当作正交。下面先处理外侧矩。

## 去掉一枚径向因子

在任意一张自由零场图上取 $V=Z_b$，$b\ge0$ 非零，$x=|V|^2$，$Y=\operatorname{Re}(V\bar Z_g)$，$g\ge0$。本节期望记为 $E$。设
$$
        m_n=E x^n,\quad B_n=E[Yx^n],\quad
        r_n=m_{n+1}/m_n,\quad d_n=\frac{B_n}{(n+1)m_n}.
$$
有 $r_n$ 不减，$r_n/(n+1)$ 不增，$d_n\ge0$ 且不增。第一条由 Cauchy，后两条可一起从[秩一割的二元铅笔](../../large-charge/obstacleloss.md#条件均值随半径的变化)得到。具体地
$$
  E e^{tV+\bar V+s Z_g}
$$
可由 $\det(I+tP+sQ)$ 在复紧集上连同导数一致逼近，$P,Q$ 实半正定，常数项已归一。令 $P$ 的本征值为 $\lambda_j$，记 $e_n$ 为其初等对称函数，$e_n^{(j)}$ 为去掉第 $j$ 枚后的同一读数。在该基中，逼近式的 $s^0t^n,s^1t^n$ 系数依次为
$$
         e_n,\qquad \sum_j Q_{jj} e_n^{(j)} .
$$
由总荷平衡，其极限分别为 $m_n/(n!)^2$ 和 $B_n/(n!(n+1)!)$。Newton 不等式使 $(n+1)e_{n+1}/e_n$ 不增，并由 $e_n=e_n^{(j)}+\lambda_j e_{n-1}^{(j)}$ 使 $e_n^{(j)}/e_n$ 不增。对每对固定相邻下标取极限即得断言。

若 $C(x)=\prod_j(1+\lambda'_j x)$，$\lambda'_j\ge0$，则
$$
       E[YC(x)x]\le 2\,\frac{E[x C(x)]}{E C(x)}\,E[YC(x)].          \tag{3}
$$
这里 $Y$ 可以逐样本为负。写 $C(x)=\sum_n c_n x^n$，$W_n=c_n m_n$。因
$$
      W_{n+1}/W_n=\big((n+1)c_{n+1}/c_n\big)\,r_n/(n+1)
$$
不增，$W$ 对数凹。以 $\mathbb E_W$ 记归一后期望。左端至多是 $\sum_n W_n (n+2)r_n d_n$，右端是 $2\mathbb E_W r_n\sum_n W_n(n+1)d_n$。把 $d_n$ 写成前缀指示的非负组合。每个前缀上的 $r_n$ 均值不超过全段均值，故只需对任一截短后的 $W$ 证明
$$
        \mathbb E_W[(n+2)r_n]\le2\mathbb E_W[n+1]\,\mathbb E_W r_n .
$$
由 $r_n/(n+1)$ 不增，按 $r_n$ 重称时 $n$ 的均值至多为按 $n+1$ 重称时的均值，后者至多为 $2\mathbb E_W n$。最后一条等价于 $\mathbb E_W[n(n-1)]\le 2(\mathbb E_W n)^2$。用尾概率 $S_i=\Pr_W(n\ge i)$，对数凹给 $S_{i+j}\le S_i S_j$，因为条件在 $n\ge i$ 后，$n-i$ 的质量相对原质量之比不增。对 $i,j\ge1$ 求和即得。这证明 (3)。

若 $A(x)=(1+\lambda x)C(x)$，$\lambda\ge0$，则 $E[xC]/EC\le E[xA]/EA=:T_A$，用 $C$ 重称下 $x$ 的方差即可。因此 (3) 给出
$$
   E[YC]\ge \frac{E[YA]}{1+2\lambda T_A},\qquad
   E[YxC]\le \frac{2T_A E[YA]}{1+2\lambda T_A}.                      \tag{4}
$$
两式均无须除以带 $Y$ 的期望。

## 同一张表同时控制全部外端

固定 $D$，令 $U=Z_a,\ W=Z_{u|_D}$。$E_D$ 为 $D$ 内的自由期望，$E$ 取余图的自由期望，保留其它分量的全部耦合。两张图之间的因子只有 $\exp(U\bar V+\bar U V)$。置
$$
  A(x)=E_D e^{xU+\bar U},\qquad
  B(x)=E_D[W e^{xU+\bar U}],\qquad
  T=\mathbb E|V|^2,\qquad c=B(2T)/A(2T).
$$
$V=Z_b$ 只用到 $F$。若分量与外侧不相接，直接置 $p_D=0$，否则取 $p_D=c b$。由旋转对称性，两图接合后
$$
 \begin{aligned}
  T&=E[xA(x)]/E[A(x)],\\
  G(b,g)&=E[YA(x)]/E[A(x)],\\
  G(u|_D,g)&=E[YB(x)]/E[A(x)],\\
  \mathbb E[x\operatorname{Re}(W\bar Z_g)]&=E[YxB(x)]/E[A(x)]
 \end{aligned}                                                       \tag{5}
$$
对任意支在分量外的 $g\ge0$ 成立。确实，给定外侧时，积分 $D$ 得 $A(x)$，再插入 $W$ 得 $V B(x)$。

再用本页前述铅笔于 $U,W$，给出共同的逼近
$$
        A_m(x)=\prod_j(1+\lambda_j x),\qquad
        B_m(x)=\sum_j q_j\,\frac{A_m(x)}{1+\lambda_j x},\qquad
                         q_j,\lambda_j\ge0 .
$$
每项代入 (4)，再按 $q_j$ 求和。注意两式所用的 $T_{A_m}$ 相同。由 $x$ 有界且 $T_{A_m}\to T$，传到极限得 $c\ge0$ 且
$$
       E[YB]\ge c\,E[YA],\qquad E[YxB]\le 2Tc\,E[YA].                \tag{6}
$$
最后只在完整原图上用一次 Ginibre，
$$
       \mathbb E[x\operatorname{Re}(W\bar Z_g)]
                \ge T\,G(u|_D,g).
$$
两个被积量都是角差余弦的非负组合。因 $T>0$，(5)–(6) 给出 $G(p_D,g)\le G(u|_D,g)\le2G(p_D,g)$。对各个 $D$ 直接相加，便得 (1)。

例如 $L$ 无内边时，$L$ 到 $F$ 可取任意矩阵，不要求谱半径小。一个完整实心区域通常只有一个有源分量，且该分量接入 $F$ 的秩很大。本页尚未处理这一情形，也没有用 (2) 推出任意实表的删点比较。
