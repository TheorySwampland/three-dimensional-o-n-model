# 四分量时各阶三角坐标的条件律

**研究推导，待复核。** 采用[独立定向的整数表](imbalance.md)及[严格正定的锚点极限](nonnull.md)。本页只取 $N=4$ 及复矩阵。图有限连通，$V\ge2$，普通零场指数键 $J_{ij}$，每条正边有 $p_{ij},p_{ji}>0$、$p_{ij}+p_{ji}=1$。无向和只计一次，有向和计两个方向。$o$ 是锚点。结论给[一阶高度](hyperbolic.md)在所有阶数的版本，另有二阶时无需保留额外离散标号的有效电阻式。

## 三角分解

在第 $r$ 阶锚点律中取
$$
     A_i=R_i^*R_i,\qquad
     R_i=\operatorname{diag}\big(e^{x_i^a/2}\big)_{a=1}^r U_i ,
$$
其中 $U_i$ 为对角元一的复上三角矩阵。约定 $x_o^a=0$、$U_o=I$。对 $i\ne o$ 记整数表 $b_i=\partial_i$，另有 $b_o=\partial_o-r$。则以各 $x_i^a$ 和各个严格上三角元的实、虚部为平坦坐标，固定 $b$ 以后的未归一密度可写作
$$
 \boxed{\quad
  \exp\left[-\frac12 \sum_{i\to j}J_{ij}p_{ij}
     \sum_{a\le d} e^{x_j^a-x_i^d}
                          |(U_j U_i^{-1})_{ad}|^2\right]
    \sum_\ell |P_\ell(U)|^2
         \exp\left[\sum_{i\ne o,a}(n_{\ell,i,a}-2a-1-b_i)x_i^a\right].
          \quad}                                                     \tag{1}
$$
每个 $P_\ell$ 是全纯多项式，$n_{\ell,i,a}$ 为非负整数。和有限，$P_\ell$ 的总次数及 $\sum_{i\ne o,a}n_{\ell,i,a}$ 均不超过 $r(r+2)(V-1)$。不同 $b$ 可用不同多项式与系数。

由此固定 $b,U,\ell$ 后全部实坐标有格条件，且在任意实线性倾斜下协方差矩阵满足
$$
          \operatorname{Cov}(x\mid b,U,\ell)
            \preceq I_r\otimes (L_c^\circ)^{-1},
           \qquad c_{ij}=J_{ij}\sqrt{p_{ij}p_{ji}} .                 \tag{2}
$$
这里 $L_c^\circ$ 是在 $o$ 接地的电导 Laplace 矩阵，先按 $a$ 再按点排列坐标。事实上 (1) 中各个势项都是坐标差的指数乘非负常数，负对数混合二阶偏导非正。只取 $a=d$ 部分，按两个方向作算术几何平均即得一致 Hessian 下界。对任意线性读数的方差再用[一阶情形末段的论证](hyperbolic.md#电阻的另一侧)即可。这里需要保留 $\ell$ 才能直接使用凸性。

## 特殊行空间的首项

采用[给定核空间的密度 (5)](nonnull.md#给定核空间的密度)，其中复数情形的指数为 $p=r+2$，此 $p$ 不带边下标。每点有 $m$ 行，$n_i=m+b_i$ 列，$W_{ii}=1+O(1/m)$，$W_{ij}=J_{ij}p_{ij}/(2m)$，缺边按[独立定向](imbalance.md#让列标签带变量)加更小的正数。用 $M_i$ 记合同前的核矩阵，$\sum M_i=I$，$D_i=\sum_j W_{ij}M_j$。特殊行空间取为各点 $\mathbb C^r$ 的直和中正交于由 $M_i^{1/2}$ 堆叠成的列的部分。令
$$
  L_{ij} v=e_j\otimes M_j^{-1/2}v-e_i\otimes M_i^{-1/2}v .
$$
标签 $i$ 的条件列在特殊行空间上的协方差首项为
$$
          \Sigma_i^0=\frac1{2m}
                          \sum_j J_{ij}p_{ij} L_{ij}M_j L_{ij}^* .    \tag{3}
$$
事实上在整个特殊块上，第 $j,l$ 个子块为
$$
 \delta_{jl} W_{ij} I-W_{ij}W_{il}
                   M_j^{1/2}D_i^{-1}M_l^{1/2}.
$$
把 $D_i^{-1}$ 在 $(W_{ii}M_i)^{-1}$ 处展开一次即可。对 $M$ 在正定区域的任一紧集，误差算子范数为 $O(m^{-2})$。普通行保留原来的协方差，独立于特殊行。

在未归一密度中用 (3) 代替实际特殊块，只给出 $o(1)$ 的局部误差，这里已除[共同尺度](nonnull.md#比较共同尺度)。确实，条件行列式矩 $\mathbb E|\det Y|^{2p}$ 随每列的协方差增加而不减，由独立高斯相加及 Jensen。给任一种特殊协方差同时加 $t I/m$，所得是 $t$ 的非负系数多项式，因为 $\det Y$ 的 $p$ 次幂是高斯元的全纯多项式，复单项式彼此正交。$t=1$ 时特殊块范数仍为 $O(1/m)$，故[按列组的矩界 (6) 至 (8)](nonnull.md#列组高斯行列式矩)给出固定 $b$ 后同阶上界。用 $t=C/m$ 即可从两侧比较。该估计包括某些首项退化为零的列数表。

### 合同的体积因子

取 $A_i=M_o^{-1/2}M_i M_o^{-1/2}$，即 $M_o=(\sum_i A_i)^{-1}$。有
$$
             \prod_{i\ne o} dM_i
                   =(\det M_o)^{rV}\prod_{i\ne o}dA_i .            \tag{4}
$$
可先取无约束的正定 $H_i$，用 $H=\sum H_i$ 与 $H^{-1/2}H_i H^{-1/2}$ 为坐标，或用 $H_o$ 与 $H_o^{-1/2}H_i H_o^{-1/2}$ 为坐标。后种坐标给的 $A$ 与此处只差共同酉共轭。对任意共同酉不变的测试，加 $e^{-\operatorname{tr}H}$ 再积分，分别得到常数倍的左侧及右侧，因为固定合同的平坦 Jacobian 为 Gram 行列式的 $r$ 次幂，对 $H_o$ 再作 $(\sum A_i)^{-1/2}$ 合同。更直接地，在以 $M_o$ 及除两个指定点外的 $M_i$ 为坐标时，先作固定的合同 $A_i\mapsto M_i$，然后用 $(\sum A_i)^{-1}=M_o$ 消去另一个坐标。固定合同给 $(\det M_o)^{r(V-2)}$，逆变换给 $(\det M_o)^{2r}$，即为 (4)。

特殊空间可由 $(v_i)_{i\ne o}$ 作线性参数，取 $v_o=-\sum_{i\ne o} v_i$，在每块放 $M_i^{-1/2}v_i$。这个映射的 Gram 行列式为
$$
                        \prod_i(\det M_i)^{-1},
$$
因为 Gram 阵是非根块对角 $M_i^{-1}$ 加全一块上的 $M_o^{-1}$，用行列式引理即可。因此 (3) 中的各列可以先在删去根行的关联阵上实现。对一个 $i\to j$ 的分量，用
$$
         (e_j-e_i)\otimes R_j^* g
                    \sqrt{J_{ij}p_{ij}/(2m)} ,                      \tag{5}
$$
约定 $e_o=0$，每个列及有向选择用独立的标准复高斯 $g$。各个分量相加后，在所有非根特殊行块左乘 $M_o^{1/2}$，再作上述线性映射，就给出 (3)。所以每份 $|\det Y|^2$ 变换时要乘
$$
         (\det M_o)^{V-1}\prod_i(\det M_i)^{-1}
                   =(\det M_o)^{-1}\prod_{i\ne o}(\det A_i)^{-1}.
                                                                    \tag{6}
$$

### 取极限

由[核空间密度](nonnull.md#给定核空间的密度)，其余的 $M$ 因子为
$$
 (\det M_o)^2\prod_i(\det M_i)^{-r-b_i}
                       \prod_i (\det M_i/\det D_i)^{m+b_i}.
$$
最后的乘积在紧集上一致趋于常数乘
$$
                 \exp\left[-\tfrac12\sum_{i\to j}J_{ij}p_{ij}
                                    \operatorname{tr} A_i^{-1} A_j\right].
$$
乘入 (4) 和 (6) 的第 $p$ 次幂后，$\det M_o$ 的幂次合为 $2-rV+r+rV-p=0$。每个非根块留下 $(\det A_i)^{-2r-2-b_i}$。因
$$
 \operatorname{tr} A_i^{-1} A_j
             =\|R_jR_i^{-1}\|_{\rm HS}^2,\qquad
     dA_i=\mathrm{const}\prod_a e^{(2(r-a)+1)x_i^a}\,dx_i^a\, dU_i ,
$$
得到 (1) 中的势和不含 $n_{\ell,i,a}$ 的幂次。后一平坦体积可逐次先取 $A_{11}$ 及首行其余元，再取 Schur 补来核对。

还要处理 (5) 与普通行合成的行列式矩。把行列式的 $p$ 次幂按全部高斯元的单项式展开。每项恰用 $r(V-1)p$ 个特殊高斯元。每用一次 (5) 中目标为 $j$ 的第 $a$ 个高斯元，就要带出一个 $e^{x_j^a/2}$ 及至多一次的 $\overline U_j$ 矩阵元。故同一高斯单项式合并系数再取绝对值平方，正好给出 (1) 所用的多项式及指数类型。普通行的系数、列数组合数和归一因子都只进入常数。实际的高斯元个数随 $m$ 增加，但上述次数及 $n$ 表的选择数有共同界。

固定 $b$ 及 $n$ 表后，用同一有限单项式基将多项式绝对值平方和写成正半定 Gram 阵。归一后的这些阵有界。取 $x,U$ 都在有内点的紧长方体上，非多项式因子一致离零，密度总积分有界。又多项式基在该长方体上的 Gram 阵正定，故正半定系数阵的迹有界。取可数对角子列，极限阵再分解成有限平方和。由[列数紧性及边界控制](nonnull.md#排除向边界集中的质量)没有其它质量。这证明 (1)。

## 二阶上的电阻读数

写 $r=2$，
$$
   a_i=e^{x_i^1},\qquad d_i=e^{x_i^2},\qquad
   U_i=\begin{pmatrix}1&u_i\\0&1\end{pmatrix},
   \qquad A_i=\begin{pmatrix}
          a_i&a_i u_i\\ a_i\bar u_i&d_i+a_i|u_i|^2
                   \end{pmatrix}.
$$
在 $o$ 取 $a_o=d_o=1,\ u_o=0$。在抽到的表上定义无向电导
$$
       w_{ij}=J_{ij}\left(p_{ij}a_j/d_i+p_{ji}a_i/d_j\right).
$$
设 $G_w$ 是在 $o$ 接地的逆 Laplace，补上根的零行零列，$\mathcal R_w$ 是相应电阻。$K_{ij}$ 记原自旋在 $s_o=e_X$ 后的单轴横向二点，$m_i=\langle C_{oi}\rangle$，$C_{ij}=s_i\cdot s_j$。则有
$$
 \boxed{\begin{aligned}
       K &\succeq \mathbb E\,\operatorname{diag}(a)\,
                         G_w\,\operatorname{diag}(a),\\
       \langle C_{oi} C_{oj}\rangle-K_{ij}
          &\ge \tfrac12\mathbb E[a_i d_j+a_j d_i]
                      +\mathbb E[a_i a_j\mathcal R_w(i,j)] .
 \end{aligned}}                                                      \tag{7}
$$
第一式为半正定序，第二式逐项成立。左侧第二式也等于两枚同号平面腿的期望，由[同号上界](harmonic.md#改变场强的两个界)至多为 $m_i m_j$。当 $i=j$ 时第二式取等。因共同酉不变性及[一阶角落](nonnull.md#无余项的锚点公式)，$\mathbb E a_i a_j=g_{ij}=\langle C_{ij}\rangle$。所以在 $a_i a_j/g_{ij}$ 加权后两点的平均电阻至多为 $m_i m_j/g_{ij}$。

为证 (7)，给定 $a,d$，由 (1) 得到 $u$ 的条件密度正比于
$$
       e^{-\sum_{ij} w_{ij}|u_i-u_j|^2/2}
                                   \sum_\ell c_\ell |P_\ell(u)|^2
                         \qquad (c_\ell\ge0).
$$
可先保留整数表。若标准复高斯列 $z$ 按 $|P(z)|^2$ 重权，则对任意复线性式 $l$，
$$
                  \mathbb E |l(z)P(z)|^2
                                \ge \|l\|^2\mathbb E |P(z)|^2 .
$$
把 $l$ 旋到第一个坐标，再按复单项式的阶乘范数即得。故 $u$ 的条件二阶矩矩阵支配 $2G_w$。用[共同高斯行](wishart.md#固定图的三个二阶公式)计算，
$$
       \mathbb E\,a_i a_j u_i\bar u_j
                   =\mathbb E\operatorname{tr}(B_i B_j)=2K_{ij}
$$
在非根坐标成立，含根时也显然。另一方面对[两份行列式](nonnull.md#无余项的锚点公式)在一侧取两枚根腿，另一侧取 $i,j$，得
$$
     \langle C_{oi} C_{oj}\rangle-K_{ij}
         =\tfrac12\mathbb E\big[
                    a_i d_j+a_j d_i+a_i a_j|u_i-u_j|^2\big].
$$
代入条件二阶下界即证。

(7) 的随机电导与 $a,d$ 相关。各个 $a_i$ 与 $d_i$ 的边缘未分离，也尚未由 (7) 得到共端点协方差的符号。
