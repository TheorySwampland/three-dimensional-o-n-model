# 小算子范数割的实际触及与线性预测

**研究推导，待复核。** 任意有限零场铁磁 XY 图，分成 $D,S$，跨边强度写作 $2B_{is}$，$i\in D,s\in S$。记两侧各自的自由复二点为 $A,C$，全图二点为 $G$，$M_S$ 是[实际避开](hard.md)的普通桥核，保留全图真空。对任意 $w\ge0$ 支于 $D$，记
$$
 \begin{gathered}
  W=\sum_{i\in D}w_i z_i,\qquad X_s=\sum_{i\in D} B_{is}z_i,\qquad
  p=B^{\mathsf T}A w,\qquad d=p^{\mathsf T} C p,\\
  L_{st}=p_s p_t-\tfrac12\langle W^2\bar X_s\bar X_t\rangle_D,\qquad
              T=\sum_{s,t} C_{st}L_{st},\qquad
              \rho=\|A^{1/2} B C^{1/2}\|_{\rm op}.
 \end{gathered}
$$
这里 $p$ 总在 $S$ 上读。由四点配对 $0\le L_{st}\le p_s p_t$，因而 $0\le T\le d$。当 $\rho<1$ 时有
$$
 \boxed{\quad
  M_S(w,w)-G(w-p,w-p)
      \ge T-\left(\frac{2\rho^2}{1-\rho^2}
                            +\frac{2\rho^2}{(1-\rho^2)^2}\right)d .
       \quad}                                                      \tag{1}
$$
特别地，若 $w$ 支撑点数至多 $k$，则
$$
  \boxed{\begin{gathered}
     \rho^2\le \frac1{16k}
     \quad\Longrightarrow\quad
     G(w-p,w-p)+\frac{d}{8k}\le M_S(w,w)\le A(w,w).
  \end{gathered}}                                                   \tag{2}
$$
这涵盖任意两点和、单点以及任意相对权重，割的秩及体积不受限。与[任意秩的弱割](../../embedding/association/port-center.md)相比，这里用跨矩阵的算子范数，比较右端保留实际避开。对任意大源表，(1) 中仍有 $T/d$ 的条件。

## 首次与末次跨割

无须小量条件，对于任意 $w\ge0$ 先有
$$
   \boxed{\qquad
      G(w,w)-M_S(w,w)
           \le \sum_{s,t}G_{st}(p_s p_t-L_{st})
           \le G(p,p)-T .
            \qquad}                                                 \tag{3}
$$
证明在全图[实际时间普通桥](../../non-gaussianity/interior/damping.md)中要求碰到 $S$。取第一次从 $D$ 到 $S$ 的边 $is$，以及最后一次从 $S$ 回 $D$ 的边 $tj$。从两端起各读到相应的 $D$ 中端点，计入该处最后一枚时间，割边步权分别为 $B_{is},B_{jt}$，不计 $s,t$ 的时间。中段是 $s\to t$ 的普通桥，可在全图自由走，包括 $s=t$ 的零步情形。反过来，任意两条这样的 $D$ 内步列与中段都唯一拼回，末段需倒读。两次跨割可用同一条边，不另付重数因子。

以 $q$ 表两端段后的剩余平方半径，$q|_S=\mathbf1$。积分中段得到
$$
                        \frac{Z_{\rm full}(q)}{Z_{\rm full}(\mathbf1)}
                                         G^q(s,t)
                 \le \frac{Z_D(q)}{Z_D(\mathbf1)}\,G_{st}.
$$
$G^q$ 只减弱内部端点半径。二点直接用 Ginibre，配分比用[首达割面](../../large-charge/firstsurface.md#证明与精确余项)的同一逐边插值。确实，在两份半径上按同一比例恢复全部割边时，两侧分子分母的对数导数比较逐边成立。于是两端段使用同一份 $D$ 内的真实时间预算，合计正是
$$
              \tfrac12\langle W^2\bar X_s\bar X_t\rangle_D .
$$
这是[指定配对](../../large-charge/rejoining.md#只披露首链)的两条同向实步列，两枚 $W$ 标签相同使两种配对等权。得 (3) 第一式。第二式用 $C_{st}\le G_{st}$ 和 $L_{st}\ge0$。

## 使用同一向量的接合下界

以 $2t B$ 接合两侧，$0\le t\le1$，当前核记为 $G_t$。令 $m=G_t w$，$n=G_t p$。用[割边行列式微分 (4)](glue.md#接合两张图)，计入此处边强的二倍，
$$
      \frac d{dt}G_t(w,p)
         \ge m_D^{\mathsf T} B n_S-3 n_D^{\mathsf T}B m_S
         \ge d-3 n_D^{\mathsf T}B m_S .                             \tag{4}
$$
第二步在第一乘积中取两侧的自由下界。把第二乘积也用 $d$ 估计很重要。

具体地，分别以 [Simon–Lieb 上界](../../large-charge/schursimon.md#结论)从 $S,D$ 出发，得
$$
  m_S\le t C B^{\mathsf T}m_D
      \le t C p + t^2 C B^{\mathsf T} A B m_S,\qquad
  n_S\le C p+t^2 C B^{\mathsf T} A B n_S,\qquad
  n_D\le t A B n_S.
$$
置 $U=A^{1/2}B C^{1/2}$，$v=(I-t^2 U^{\mathsf T}U)^{-1}C^{1/2}p$。迭代正级数得逐项上界
$$
             n_S\le C^{1/2}v,\qquad m_S\le t C^{1/2}v,\qquad
                                   n_D\le t AB C^{1/2}v.
$$
非负性只在含 $A,B,C$ 的展开上用。故
$$
       n_D^{\mathsf T} B m_S\le t^2\|U v\|^2
                          \le\frac{t^2\rho^2}{(1-t^2\rho^2)^2}d,
               \qquad G(p,p)\le\frac{d}{1-\rho^2}.
$$
代入 (4)，从零到一积分，有
$$
              G(w,p)\ge d\left(1-\frac{\rho^2}{(1-\rho^2)^2}\right).
$$
结合 (3) 即得 (1)。这一步的误差是 $O(\rho^2 d)$，即使 $d\ll A(w,w)$ 也保留相同的相对精度。

## 支撑点数的代价

对 $w$ 的每个支撑点 $i$ 记 $p^{(i)}=w_i B^{\mathsf T} A\delta_i$。在 $L_{st}$ 的两枚 $W$ 腿中，按四点配对去掉两端不同址的非负项，再用[同汇点次乘性](../../switch/visit/bridge.md#软二矩)于同址项，得到
$$
         L_{st}\ge\tfrac12\sum_i p_s^{(i)}p_t^{(i)},\qquad
         T\ge\tfrac12\sum_i\|C^{1/2}p^{(i)}\|^2\ge\frac{d}{2k}.
$$
故 $\rho^2\le1/(16k)$ 时 (1) 中括号不超过 $5\rho^2$，得到 (2)。同样可按 $B$ 在 $D$ 侧的非零行数取 $k$，只需把两枚 $X$ 腿先拆为各自在 $D$ 上的点腿，保留同址部分。
