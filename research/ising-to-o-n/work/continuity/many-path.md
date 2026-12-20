# 高斯标记的开路径条数与添标比较

取有限阶实对称正定逆 $M$ 矩阵
$$
       A_+=\begin{pmatrix}A&b\\b^\top&a\end{pmatrix},
         \qquad A_+^{-1}\mathbf1\ge0 ,
$$
$A$ 为 $n$ 枚旧标记的协方差，末点 $x$ 为新标记。$N=2\alpha\ge2$ 为整数。以 $X$ 表示各列独立且单列协方差为 $A_+$ 的中心高斯场，给定 $y\in\mathbb R^N,\ z=|y|^2/2$。记
$$
   p(z)=\mathbb E\prod_{i=1}^n\frac{|X_i+y|^2}{2}
       =\sum_k p_k z^k,\qquad
   q(z)=\mathbb E\prod_{i=1}^{n+1}\frac{|X_i+y|^2}{2}
       =\sum_k q_k z^k .
$$
若均值原为 $u_i y$，其中 $u$ 严格正且 $A_+^{-1}u\ge0$，则各行除以 $u_i$ 即回到上述形式，比较时 $q_k/p_k$ 多一个公共因子 $u_x^2$。

## 靠近最高次的统一区间

只用旧矩阵定义
$$
       h_i=(\alpha-1)A_{ii}+\sum_j A_{ij},\qquad
       H=\max_i h_i,\qquad \Lambda=\sum_i h_i .
$$
取 $k=n-d$，$1\le d\le n$。有
$$
 \boxed{\quad
  \frac{q_{k+1}}{p_{k+1}}-\frac{q_k}{p_k}
     \ \ge\ \frac{\Lambda}{8d^2}
       \qquad\text{若}\quad 64 d H\le\Lambda .
 \quad}                                                            \tag{1}
$$
$d=1$ 无须该条件。特别地，行和 $h_i$ 相同时有与 $n,N$ 无关的一个固定比例区间。新点的方差 $a$ 可以任意大。按[路径覆盖](../dimer-hit/cubic/first-delete.md#插入标记的公式)，$p_k$ 对应恰有 $k$ 条开路径的配置，单点也可自成一条开路径。式 (1) 控制[树枝求和](branch-mark.md#对树枝精确求和)所用的系数比较在一般图上的一部分。直接用于[标记正关联](../infrared/wave-root.md#对数导数和所需的协方差)仍需 $k=0$ 的符号。

## 从大平移展开

令
$$
 E(t)=t^n p(1/t)=\sum_{j=0}^n e_j t^j,\qquad
 E_+(t)=t^{n+1}q(1/t),\qquad
 \frac{E_+(t)}{E(t)}=1+\sum_{l\ge1}\eta_l t^l .
$$
按[高斯多项式的实根性](../infrared/wave-root.md)，$E(t)=\prod_i(1+r_i t)$，$r_i>0$，并有 $e_1=\sum_i r_i=\Lambda$。这里 $t$ 记录配置内的有向弧数。每条弧有权 $t A_{ij}$，圈另乘 $\alpha$，开路径无额外因子。

我们先证
$$
              \max_i r_i\le16 H,\qquad
                       |\eta_l|\le(16H)^l\quad(l\ge2).               \tag{2}
$$
记 $E_V$ 为旧标记子集的对应多项式。若 $|t|\le1/(16H)$，则对每个 $s\in V$，
$$
                     \left|\frac{E_V}{E_{V-s}}-1\right|\le1/2.
$$
归纳时在 $s$ 处展开所在的非平凡路径或圈，余下图与 $E_{V-s}$ 之比按归纳至多为 $2^l$，因为含 $l$ 条弧的连通块另用至多 $l$ 个点。经过 $s$ 的有向开路径总弧权的绝对值和至多 $(l+1)(H|t|)^l$，按 $s$ 所在的位置逐端求和即可。圈的总权至多 $(H|t|)^l$，把最后一弧用 $\alpha A_{is}\le \alpha A_{ss}\le H$ 控制。这里 $A_{is}\le A_{ss}$ 来自对角占优的精度矩阵的最大值原理，或见[超调和条件](../dimer-hit/cubic/minor.md#向量归一与非对角检验)。于是比值的误差至多 $\sum_{l\ge1}(l+2)8^{-l}<1/2$。这同时给出所用分母非零和根的界。

新点有 $b=Av,\ v\ge0,\ \sum v_i\le1$，由分块逆矩阵的末行即得。故 $\sum b_i\le H$ 且 $\alpha b_i\le H$。在 $x$ 处同样展开，单独去掉自环 $\alpha a t$ 后，其余非平凡块完全适用刚才的估计。因此 $|E_+/E-1-\alpha a t|\le1/2$。由 Cauchy 公式得到 (2)。

## 邻次比较

置 $s_j=e_{j-1}/e_j$，$s_0=0$，$1\le j\le n$ 时写 $\rho_j=1/s_j$，另令 $\rho_{n+1}=0$。以 $\prod_{i\in I}r_i$ 为权在 $j$ 元子集上取概率，记 $m_j$ 为 $\sum_{i\in I}r_i$ 的均值。则
$$
       \rho_j=(\Lambda-m_{j-1})/j,\qquad
       0\le m_j-m_{j-1}\le 16 H.
$$
第一式通过再选一个点得到。第二式中，各点的入选概率随 $j$ 不减，因为去掉该点的初等对称函数列对数凹，所有入选概率的增量之和为一。由此，当 $64dH\le\Lambda$ 且 $j\le d$，
$$
 \rho_d-\rho_{d+1}\ge \frac{3\Lambda}{4d(d+1)},\qquad
 s_j\le\frac{4d}{3\Lambda},\qquad
   0\le s_j-s_{j-1}\le\frac{16}{9\Lambda}.
$$
末式只须在 $j/(\Lambda-m_{j-1})$ 的相邻差中，分别估计分子增量与分母的变化。

由 $q_k=[t^{d+1}]E_+$，
$$
 \frac{q_k}{p_k}
     =\rho_{d+1}+\eta_1+
            \sum_{l=2}^{d+1}\eta_l\,s_d s_{d-1}\cdots s_{d-l+2}.
$$
将 $d$ 换为 $d-1$ 作差，乘积中只需比较首末两个因子，其余相同。由 (2)，去掉 $\rho_d-\rho_{d+1}$ 后误差的绝对值至多
$$
 \sum_{l=2}^{d+1}
 (16H)^l \left(\frac{4d}{3\Lambda}\right)^{l-2}
             \frac{16(l-1)}{9\Lambda}
      \le \frac{1024H^2}{\Lambda}\le\frac{\Lambda}{4d^2}.
$$
得 (1)。若 $d=1$，差为 $\rho_1-\rho_2-\eta_2/\Lambda$。由[全部留数之和](../dimer-hit/cubic/residue.md#最末前缀与两枚旧标记)，$\eta_2\le0$，故此时总有下界 $\Lambda/2$。
