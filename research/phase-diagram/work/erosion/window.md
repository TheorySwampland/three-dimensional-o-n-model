# 让一个磁窗的二阶矩下降的稀薄删点集

研究推导，待复核。三维最近邻 XY，固定 $\beta_\chi<\beta<\beta_c$。在[删点极小化](price.md)中选取位置依赖的价格，并惩罚每个小盒内过多的删点。可以把全格中一个磁窗的二阶矩压低到原来的任意小比例，同时任何远近尺度的分隔面都没有被删完。下述结论只控制删点数，没有预设稀薄集合一定不能造成这样的下降。

## 结论

$G$ 是全格零场自由点积，$R=2^n$，$X_R=\sum_{Q_R}G$，$d_n=R^{-2}X_R$。对点集 $S$ 写
$$
           U_R(S)=\sum_{x,y\in Q_R\setminus S}
                               G^{\mathbb Z^3\setminus S}(x,y)
$$
为余下诱导图的自由点积和。存在无界指标列，在每个指标可以选一个有限集 $S_R$，使
$$
 \boxed{\begin{aligned}
       U_R(S_R)&\le C d_n^{1/16} U_R(\varnothing),\\
       \sum_{v\in S_R}\frac1{(R+|v|_\infty)^2}
              &\le C d_n^{3/4}.
 \end{aligned}}                                                       \tag{1}
$$
并且对于每个固定 $C_0\ge1$ 和 $\alpha>0$，
$$
     \sup_{|z|_\infty\le C_0 R,\ L\ge R^\alpha}
           \frac{|S_R\cap(z+Q_L)|}{L^2}\longrightarrow0.             \tag{2}
$$
因此不能将 (1) 的损失仅仅解释成把大盒分割成许多比磁窗窄的条带。以包含 $Q_R$ 的 $Q_L$ 为例，第二式直接限制了整个 $Q_L$ 内至多有 $O(d_n^{3/4}L^2)$ 个删点。式 (2) 还限制了在磁窗附近更小的、但至少按任意正幂增长的盒子。

## 一个保留根的指数矩

先在任意有限自由子图上应用[全阶标记](../../../ising-to-o-n/work/xy-threshold/erasure/potential.md#全阶标记)，取零场、根 $j$，写其点积为 $G^*$。根闭迹访问点集为 $D$，每点耗时为 $\ell_v$。对任意有限点集 $A$，写 $K=(G^*_{uv})_{u,v\in A}$，$g=(G^*_{jv})_{v\in A}$。若 $t>0$ 且 $\operatorname{Tr}(2tK)^2\le1/2$，有
$$
     \boxed{\quad
        \mathbb E_j[e^{t|D\cap A|}-1]
                 \le C t\sum_{v\in A}(G^*_{jv})^2.
       \quad}                                                        \tag{3}
$$
已删掉的点可以从 $A$ 中去掉。证明时先取 $j\notin A$。由[凸函数比较 (16)](../../../ising-to-o-n/work/xy-threshold/erasure/pairing.md#凸函数与访问指标的指数矩)的零场情形，用 $l=1$，可将左边放大至 $\mathbb E_j[\exp(2t\sum_A\ell_v)-1]$。再用 $e^x-1\le2\sinh x$，只需奇阶矩。给定 $l$ 为奇数，[全阶标记 (1)](../../../ising-to-o-n/work/xy-threshold/erasure/potential.md#全阶标记)和分量 Wick 给
$$
   \mathbb E_j\prod_{i=1}^l\ell_{v_i}
         \le 2^l \left(\mathbb E Y_j\prod_{i=1}^l Y_{v_i}\right)^2
$$
其中 $Y$ 为协方差 $G^*/2$ 的中心实高斯向量。故上述双曲正弦的均值至多
$$
    \mathbb E\left[Y_jY'_j\exp\left(4t\sum_A Y_vY'_v\right)\right]
       =\det(I-4t^2 K^2)^{-1/2}\,t\,g^{\mathsf T}
                                (I-4t^2 K^2)^{-1}g ,
$$
$Y'$ 为独立副本。等式由高斯积分或对 $Y_jY'_j$ 的系数求导得到。迹假设控制行列式和逆矩阵，得到 (3)。若 $j\in A$，先去掉该点，再用它必命中且 $G^*_{jj}=1$。此时迹假设也包含 $t\le1$。

## 位置价格和盒内价格

记
$$
           a_k=\left(\sum_{i=0}^k 2^{i-k}d_i^2\right)^{1/2},
           \qquad W_k=2^{2k}a_k .
$$
由[内壳估计](../../../ising-to-o-n/work/os/temperature.md)和轴向位置比较，$\sum d_i<\infty$，$d_l\le C d_i$ 对 $l\ge i$ 成立。因此
$$
 \sum a_k<\infty,\qquad k a_k\to0,\qquad
 a_l\le C a_i\quad(l\ge i),\qquad
 \sum_{Q_{2^k}}G^2\le C 2^k a_k^2.                                  \tag{4}
$$
$a_l$ 的比较只须把平方和在 $i$ 处分开，旧项乘 $2^{i-l}$，新项用 $d_l$ 的比较。对任意边长 $2^k$ 的格点立方块，(3) 可取 $t=c/W_k$，其中 $c>0$ 只依赖 $\beta$。事实上迹中的双重和由 $2^{3k}$ 乘 (4) 末项控制。

以下固定大 $R$，令
$$
       \epsilon=d_n^{1/4},\qquad
       \lambda=\epsilon R^3,\qquad
       w_v=\frac{R^2}{(R+|v|_\infty)^2},\qquad
       k_*=\lfloor\log_2(\epsilon R)\rfloor .
$$
由[二点倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)，$R^{1/2}d_n\to\infty$，所以 $k_*\ge0$。$\mathcal B_k$ 为边长 $2^k$ 的不交半开格点立方块铺砌，取 $w_B=\min_{v\in B}w_v$，$c_k=(k+1)^{-2}$。在包含 $Q_R$ 的有限自由盒 $V$ 中，对 $S\subseteq V$ 最小化
$$
    U_R^V(S)+\lambda\Psi(S),\qquad
    \Psi(S)=\sum_{v\in S}w_v+
      \sum_{k=0}^{k_*}c_k W_k\sum_{B\in\mathcal B_k}
             w_B\left(e^{c|B\cap S|/W_k}-1\right).
                                                                        \tag{5}
$$
这里 $U_R^V$ 为在 $V$ 中读磁窗。任取极小集 $S$，与空集比较得
$$
                \Psi(S)\le C R^2 d_n/\epsilon .                    \tag{6}
$$

## 磁窗损失

记当前余图的 $Q_R$ 行和为 $u_j=\sum_{v\in Q_R\setminus S}G^*_{jv}$，删点行置零。对 $j\in Q_R\setminus S$，在[单点行和式 (2)](price.md#有限图与单点行和)的证明里仅对磁窗施加均匀场。由极小性和 (3)，
$$
 \begin{aligned}
   u_j^2
     &\le2\lambda\mathbb E_j[\Psi(S\cup D)-\Psi(S)]\\
     &\le C\lambda\sum_{v\in V}G(j-v)^2
       \left(w_v+\sum_{k=0}^{k_*} c_k
          w_{B_k(v)} e^{c |B_k(v)\cap S|/W_k}\right),
 \end{aligned}                                                        \tag{7}
$$
$B_k(v)$ 是包含 $v$ 的块。指数中的一先单独取出，因 $w_{B_k(v)}\le w_v$，这一部分可与 $w_v$ 合并。对每个 $j\in Q_R$，
$$
                   \sum_v G(j-v)^2 w_v\le C R a_n^2.
$$
内区用 (4)，外区逐壳再乘 $C2^{2(n-l)}$，用 $a_l\le C a_n$。对指数的剩余部分先求 $j$ 和，$\sup_v\sum_{j\in Q_R}G(j-v)^2\le C R a_n^2$，由 (4) 和位置比较得到。又由 (6)，
$$
  \sum_{k=0}^{k_*} c_k\sum_{B\in\mathcal B_k}
           |B|w_B(e^{c|B\cap S|/W_k}-1)
    \le \max_{k\le k_*}\frac{2^k}{a_k}\Psi(S)
    \le \frac{C\epsilon R}{a_n}\frac{R^2d_n}{\epsilon}
    \le C R^3 .
$$
所以 (7) 右边对 $j$ 求和后至多 $C\lambda R^4 a_n^2$。用 Cauchy，
$$
                 U_R^V(S)\le C \sqrt\epsilon R^5 a_n .              \tag{8}
$$

## 删点数和选列

由 (6) 得 (1) 第二项。对 $L\ge 2^{k_*}$ 和 $|z|_\infty\le C_0R$，只用该项就有
$$
        |S\cap(z+Q_L)|/L^2\le C_{C_0} d_n/\epsilon^3=o(1).
$$
对 $R^\alpha\le L< 2^{k_*}$，取 $k=\lceil\log_2 L\rceil$，用固定数目的铺砌块覆盖所测盒。这些块的 $w_B$ 有正下界。由 (6) 逐块取对数，
$$
             |S\cap(z+Q_L)|\le C_{C_0} W_k(1+n).
$$
其中 $W_k\ge1$，$c_k^{-1}$ 至多多项式增长。因 $k\ge\alpha n$，由 (4) 得 (2)。

取 $2^{8n/15}d_n$ 的向上纪录指标，允许取等。它们无界，因为 $2^{n/2}d_n\to\infty$。此时 $d_{n-j}\le C\min(1,2^{8j/15}d_n)$，将几何和在后一参数达到一处分开，有
$$
       a_n^2\le C\sum_{j\ge0}2^{-j}\min(1,2^{16j/15}d_n^2)
                  \le C d_n^{15/8}.
$$
全格 $U_R(\varnothing)\asymp R^5 d_n$，下界用磁窗内半径 $R/2$ 的子窗求和和 $X_{R/2}\ge cX_R$。于是 (8) 右边至多 $C d_n^{1/16} U_R(\varnothing)$。

## 送盒并截断

固定 $R$ 沿自由盒穷竭对极小集取一个逐点收敛子列。极限集满足同样的 (6) 和 (2)。在每个固定小窗读自由点积，再将小窗增大，由单调性得出全格删点后的 (8)。

最后这个极限集可截断成有限集。对固定 $x,y\in Q_R$，逐次在远处整星删点，用[两腿配对上界](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)沿降键积分，改变点积的总量至多
$$
       C_\beta\sum_{v\in S\text{ 且在截断窗外}}G(x-v)G(y-v).
$$
移动一格用带荷三角乘积。先在固定有限自由盒上执行，再增盒。对每个固定 $R$，由 (6) 和 $G(z)\lesssim(1+|z|)^{-1}$，此和随截断窗增大趋零。因此可选足够大的有限截断，保持 (1) 两项及 (2)。

本页给的是特定删点集的存在性。第二式的空间代价本身不足以保证每条普通臂的响应稳定。由[实际删臂](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md#结论)，完整的普通单臂削弱已经有响应耗尽现象。任何反向比较还需利用超过单纯空间稀薄性的输入。
