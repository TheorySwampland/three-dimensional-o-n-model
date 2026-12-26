# 全正条件号的稀疏磁化检验

**研究推导，待复核。** 三维最近邻，固定有限 $N\ge2$，$\beta>0$，$m_*(\beta)=0$。沿用[实场增压界](blanket.md)的 $\pi,\alpha$。取一根固定轴 $X$，写 $r_i=|X_i|$。在 $Q_{2l}$ 中保持真实振幅的内边 Ising 耦合 $\beta r_i r_j$，将所有外邻的 $X$ 号取正，振幅提升为一，记所得中心区域各点的号均值为 $m_i^+(r)$。

## 参考律上的指数矩

对任意 $0\le t_i\le1$，有
$$
 \boxed{\quad
    \log\pi\exp\left(\sum_{i\in Q_l}t_i r_i m_i^+(r)\right)
       \le C l^{2-\alpha}+C\sum_{i\in Q_l}t_i^{1+\alpha}.
      \quad}                                                        \tag{1}
$$
考察的全正号只用于检验。$\pi$ 在这里可先由零场大偶周期逼近，最后只传一个固定有限盒内的连续函数。

### 按同一份振幅表比较

在 $Q_{2l}$ 的自由号图上另加场 $h r_j$，其中 $h=1/l$，以 $u_i$ 为这一图的 $r_i\sigma_i$ 均值。则对每份表，
$$
                         r_i m_i^+\le C_\beta u_i
                                          \qquad(i\in Q_l).         \tag{2}
$$
确实令 $d_j$ 为点 $j$ 所接外邻数乘 $\beta$。先在全正外号图也加上 $h r_j$，此时场为 $(h+d_j)r_j$。用 $u_i^+$ 记所得加权均值，有 $r_i m_i^+\le u_i^+$，由 Ising 单调性。

对振幅 $r_j$ 的标记路，用[首步公式 (3)](solid.md#标记路在每一步的终止)在 $N=1$，此时 $I_j U=r_j\int_0^{r_j} U(r^{j\to t})\,dt$。以 $K^+,K$ 表示两枚**带振幅**的腿互连的标记核，分别在有无 $d$ 的两图上计算。则
$$
                  u_i^+=\sum_j(h+d_j)K^+_{ij},
                     \qquad u_i=h\sum_j K_{ij}.
$$
对 $i\in Q_l$，以 $d$ 停止的项至少走了 $l$ 步才会遇到。所引首步论证在除以配分后保留初始 $u_i^+$，所以
$$
        \sum_j d_j K^+_{ij}\le
           \left(\frac{6\beta}{6\beta+h}\right)^l u_i^+
                     \le \theta_\beta u_i^+,\qquad\theta_\beta<1 .
$$
余下各项有 $K^+_{ij}\le K_{ij}$。事实上每一份游走积分都只将振幅从 $r$ 降到 $r'\le r$。在被积的配分比 $Z(r')/Z(r)$ 上，对任一处的非负场系数求对数导数，等于 $r'_k\sigma_k$ 在较小表下的均值减去 $r_k\sigma_k$ 在原表下的均值，非正性由 Griffiths 得到。场系数指乘振幅之前的数。积分增添 $d$ 即得逐路比较，证明 (2)。因所付尾项是初始磁化的固定比例，此处用 $1/l$ 的场就够。

### 回到普通周期图

给定所有振幅后，零场周期图的 $X$ 号是零场铁磁 Ising。在它上面加 $hX(Q_{2l})$，依 Griffiths 其加权均值至少为 $u_i$。先由 (2) 和 Jensen，再去掉正场配分比的分母，得到
$$
  \exp\left(\sum_{Q_l} t_i r_i m_i^+\right)
     \le\mathbb E_0\left[
        \exp\left(h X(Q_{2l})+ C_\beta\sum_{Q_l}t_i X_i\right)
                                      \,\middle|\, (r_j)_j\right].
$$
这里 $X(U)=\sum_{j\in U} X_j$，分母至少为一由反号对称性得到。取平均，按[逐点不等场的棋盘比较](../anisotropy/range.md#增压与一个行列式)再传极限，不超过一的场用实场增压假设，较大的场用自旋有界，得到 (1)。

## 任意外界的平均及其尾

设 $\eta$ 是 $Q_{2l}$ 上任一零场 Gibbs 核或其混合，$d=D(\eta\Vert\pi_{Q_{2l}})$，$p=1+1/\alpha$。则
$$
        \boxed{\quad
            \sum_{i\in Q_l}\big[\eta m_i^+(r)\big]^p
                          \le C(l^{2-\alpha}+d).
          \quad}                                                    \tag{3}
$$
先以熵变分用 (1)。记 $a_i=\eta(r_i m_i^+)$，取 $t_i=c_0 a_i^{1/\alpha}$，$c_0$ 固定充分小，将 $\sum t_i^{1+\alpha}$ 项吸收到左边，即得 $a_i$ 的同一界。给定其余振幅后 $m_i^+$ 随 $r_i$ 递增，而 $r_i$ 的条件均值有固定正下界，因单点 Gibbs 核相对于球面先验有统一正下界。用一维正关联去掉振幅，得 (3)。

令 $F$ 为[最大对数密度比](blanket.md#结论)。若 $\eta$ 来自 $Q_{4l}$ 或更大普通零场区域内，则 $d\le F(2l)$。对任一 $D\subset Q_l$，$n=|D|\ge1$，得
$$
   \frac1n\sum_{i\in D}\eta m_i^+
          \le C \left(\frac{l^{2-\alpha}+F(2l)}{n}\right)^{1/p}.
                                                                    \tag{4}
$$
与[按小窗输运的长臂估计](../sampling/cluster.md#接回实际开边图)一样，右边也控制从这些点接到 $Q_{2l}$ 外的真实 $X$ 单臂平均。外自旋及其符号均可任意，开闭使用真实规则。若 $\eta$ 是全格 Gibbs 态，同样可读入无穷开簇。这里每一批点使用同一根轴。

对 $W_D=\sum_{i\in D} r_i m_i^+$，(1) 还给出
$$
           \Pr_\eta(W_D\ge vn)
                \le \exp[F(2l)+C l^{2-\alpha}-c v^p n]
                      \qquad(0<v\le1),
$$
在上述 $Q_{4l}$ 假设下，直接以 $t_i=c_0 v^{1/\alpha}\mathbf1_D(i)$ 应用 Markov。这里的随机量是条件磁化之和，未换成同一次实际开闭中的长臂点数。
