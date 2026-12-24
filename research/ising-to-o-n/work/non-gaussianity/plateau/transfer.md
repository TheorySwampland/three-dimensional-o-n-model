# 一点的时间分拆对整块同圈读数的影响

**研究推导，待复核。** 在[单点公式](site.md)的有限图和记号下，写

$$
       B_{jk}=\sum_\gamma T_j^\gamma T_k^\gamma,\qquad
       A_i(j_1,\ldots,j_d)=
            \Big\langle\prod_{u=1}^d z_{j_u}\,\Big|\,s_i=e_1\Big\rangle .
$$

这里 $B_{ii}=P_i$，允许任意位置重合。

## 任意两点

有严格的条件期望公式

$$
 \boxed{\quad
           \mathbb E[B_{jk}\mid p_i]-\mathbb E B_{jk}
                =\left(P_i-\frac1{\theta+1}\right) A_i(j,j,k,k),
     \qquad 0\le A_i(j,j,k,k)\le H_2(i,j)H_2(i,k).
           \quad}                                                    \tag{1}
$$

第二个比较和 $A_i(j,j,k,k)=(\theta)_{\uparrow4}\langle\bar z_i^4 z_j^2 z_k^2\rangle/4!$ 都由[钉点同号源 (2)](../reconnect/pin.md#钉点后的同号源)得到。$j=k$ 恢复[单点协方差 (2)](site.md#结论)。这里一端可放大到任意一块。具体对任意实窗 $u,v$，令 $B(u,v)=\sum_{jk}u_jv_kB_{jk}$，再记 $H_i(u)=\sum_j |u_j|H_2(i,j)$。则

$$
      \left\|\mathbb E[B(u,v)\mid p_i]-\mathbb E B(u,v)\right\|_\infty
                                \le H_i(u)H_i(v).                    \tag{2}
$$

## 回线逐根抽样

拆开 $i$，暴露编号边数、其余点的配对和时间，包括那些点的零步圈。除已闭合的圈以外，得到 $d$ 根起于 $i$ 又回到 $i$ 的回线。记 $t_{m,j}$ 为第 $m$ 根回线在点 $j\ne i$ 的总时间。由[单点插回](site.md#两个拆点共同给出的分拆)，$p_i$ 与这些已暴露的资料独立。给定 $p_i$，$d$ 根回线落入哪个圈，可由按 $p_i$ 的质量各自独立抽一次编号 $\xi_m$ 实现。确实插回的分拆按 (4) 生成，分配时间正是给定分拆后的条件律，倒转次序即得。这里只读同圈关系及各圈的时间，无须沿圈恢复方向与先后。

对 $j,k\ne i$，在 $B_{jk}$ 中依赖 $\xi$ 的部分恰为

$$
             \sum_{m\ne n}t_{m,j}t_{n,k}
                                      \mathbf1_{\{\xi_m=\xi_n\}} .
$$

故其条件均值对 $p_i$ 的依赖为 $P_i$ 乘异线时间和。只须证明该时间和的无条件均值等于 $A_i(j,j,k,k)$。更一般地，对任何 $j_1,\ldots,j_r\ne i$，

$$
     \boxed{\quad
       \mathbb E\sum_{m_1,\ldots,m_r}^{\ne}
                  t_{m_1,j_1}\cdots t_{m_r,j_r}
                    = A_i(j_1,j_1,\ldots,j_r,j_r).
           \quad}                                                    \tag{3}
$$

把 $s_i$ 固定在 $e_1$ 后，在每个 $j_a$ 放两个零向量 $w=e_1+\mathrm i e_2$。凡两条新增腿在 $i$ 外相连都给 $w\cdot w=0$。剩下每条都到 $i$，给 $w\cdot e_1=1$。在每个 $j_a$ 把两条腿的接头拼回，恰在一根回线上指定了一次访问，且所有指定回线互异。反过来每次切开一个指定访问可用两种分向安上两条有编号的腿。在某点原有 $D$ 次访问，切开 $l$ 个不同访问，点积分比连同分向数正是

$$
              2^l\prod_{a=0}^{l-1}(N+2D+2a)^{-1}
                            =1/(\theta+D)_{\uparrow l}.
$$

这等于该点 Dirichlet 比例中这 $l$ 次访问所得时间乘积的均值。不同点的时间比例条件独立。各新增腿在 $i$ 外无互接的要求，也排除了有两次切口落在同一回线和切到已闭合圈。所有外点配对图的分母仍是原图配分，因固定 $s_i$ 时的零场边缘均匀，得 (3)。

若 $j=i,k\ne i$，则 $B_{ik}=\sum_m p_{i,\xi_m}t_{m,k}$，给定 $p_i$ 后对每个编号取平均都给 $P_i$，用 (3) 的 $r=1$ 即可。$j=k=i$ 显然。至此得到 (1)。

## 同圈取任意次

若 $j_1,\ldots,j_r$ 都不等于 $i$，记 $P^{(l)}(p)=\sum_b p_b^l$，特别 $P^{(1)}=1$。则

$$
      \mathbb E\!\left[\sum_\gamma\prod_{a=1}^r T_{j_a}^\gamma
                                \,\middle|\,p_i\right]
                   = c_0+\sum_{l=2}^r c_l P^{(l)}(p_i),
         \qquad c_l\ge0 .
$$

$r\ge2$ 时最高系数 $c_r=A_i(j_1,j_1,\ldots,j_r,j_r)\le\prod_a H_2(i,j_a)$。展开每个 $T$ 时，除原已闭合的圈外，有 $l$ 根互异回线承担所有访问，它们抽到共同编号的概率是 $P^{(l)}(p_i)$，全异时由 (3) 得最高系数。故对[单点正交空间](site.md#抽样算子的各次特征值)中次数恰为 $r$ 的读数，只有该最高系数有贡献。

还有一条不经高阶展开的估计。取非负窗 $u$，$u_i=0$，实函数 $\phi$ 满足 $\phi(0)=0$ 且导数的 Lipschitz 常数至多 $L$。令 $U_\gamma=\sum_j u_j T_j^\gamma$。则

$$
 \left\|\mathbb E\!\left[\sum_\gamma\phi(U_\gamma)\mid p_i\right]
                    -\mathbb E\sum_\gamma\phi(U_\gamma)\right\|_\infty
                                 \le L H_i(u)^2 .                   \tag{4}
$$

事实上 $|\phi(x+y)-\phi(x)-\phi(y)|\le Lxy$。若不合并回线则总读数与 $p_i$ 独立。把回线按编号合并的误差至多为 $L\sum_{m<n} t_m(u)t_n(u)$，其中 $t_m(u)=\sum_j u_jt_{m,j}$。分别对条件和无条件取平均，再用 (3) 及 (1) 的上界。特别 $\phi(x)=x e^{-ax}$ 可取 $L=2a$，适用于按各圈总时间作指数保留后的平均剩余量。这里比较的是一个拆点与其余任意多点，未控制两端同时放大成块的情形。

