# 任意单点多项式的梯度高斯支配

**研究推导，待复核。** 取[酉伸缩](../center/dilate.md#结论)中的齐次单位球面，单点先验任意且相同，耦合 $\beta>0$。沿用其边特征的反射证明，将单点实多项式的次数限制去掉。下文还允许边长各为偶数的周期长方体，格子维数任意。

令 $P(x)=\sum_\alpha c_\alpha x^\alpha$ 有限，取一条正向边 $e=ij$ 对应实权 $b_e$。有
$$
 \boxed{\quad
      \log\mu\exp\sum_{e=ij} b_e(P(s_i)-P(s_j))
         \le C_{N,\beta}\left(\sum_\alpha |c_\alpha|
                      C_{N,\beta}^{|\alpha|}\sqrt{\alpha!}\right)^2
                                      \sum_e b_e^2 .
       \quad}                                                        \tag{1}
$$
这里 $\alpha!=\prod_{a=1}^N \alpha_a!$。常数可在正紧逆温区间一致选取。因此也允许右边收敛的无穷级数。对零和点表，取有给定散度且平方和最小的边表，得同一常数乘格 Green 二次型。

## 边向量

用多重指标标记实 Hilbert 空间中的正交单位基 $e_\alpha$。令
$$
          \psi_x=e^{-\beta/2}
                 \sum_{\alpha\ge0}\frac{\beta^{|\alpha|/2}x^\alpha}
                                         {\sqrt{\alpha!}}e_\alpha,
                         \qquad |x|=1 .
$$
则 $\|\psi_x\|=1$，且 $e^\beta\langle\psi_x,\psi_y\rangle=e^{\beta x\cdot y}$。按坐标用降次算子 $a_j e_\alpha=\sqrt{\alpha_j}e_{\alpha-e_j}$，零次时取零。因 $a_j\psi_x=\sqrt\beta\, x_j \psi_x$，若
$$
                  B=\sum_\alpha c_\alpha\beta^{-|\alpha|/2}a^\alpha,
$$
则 $B\psi_x=P(x)\psi_x$。以下只用到对这些向量的作用及有限秩截断。记 $\Pi_R$ 为至多 $R$ 次的投影，令
$$
          H_R=\Pi_R(B^*-B)\Pi_R,\qquad O_R(b)=e^{bH_R}.
$$
这是实正交变换，$O_R(-b)=O_R(b)^*$。有
$$
      e^\beta\langle\psi_x,H_R\psi_y\rangle
           \longrightarrow e^{\beta x\cdot y}(P(x)-P(y))
$$
且收敛一致。为核对界，记
$K=\sum |c_\alpha| C_{N,\beta}^{|\alpha|}\sqrt{\alpha!}$，常数选得充分大。对单个升次单项，
$$
 \begin{aligned}
    \|(a^*)^\alpha\Pi_R\psi_x\|^2
       &= e^{-\beta}\alpha!
           \sum_{|\nu|\le R}\frac{\beta^{|\nu|}x^{2\nu}}{\nu!}
                          \prod_j\binom{\nu_j+\alpha_j}{\alpha_j}\\
       &\le e^\beta\alpha!\,2^{|\alpha|}.
 \end{aligned}
$$
降次项由特征向量公式直接有界。故 $\sup_{x,R}\|H_R\psi_x\|\le C_\beta K$，各单项的级数尾给所用一致收敛。

## 反射与取极限

记 $L_{R,b}(x,y)=e^\beta\langle\psi_x,O_R(b)\psi_y\rangle$。两次导数中可把一份 $H_R$ 移到左边的向量上，因此其绝对值至多 $C_\beta K^2$，不需 $H_R$ 的算子范数一致有界。原核有严格正的统一下界，故 $|b|K$ 足够小时，
$$
 \log L_{R,b}(x,y)\ge
      \beta x\cdot y+b(P(x)-P(y))-C_\beta b^2 K^2-|b|\epsilon_R,
                       \qquad \epsilon_R\to0 .
$$
在 $|b|K$ 超过上述固定阈值时直接用 $b=0$ 的核，放大二次项常数即可保持不等式。$K=0$ 时结论平凡。

全部所用核为正，反向取伴随。故按[边上酉变换的反射](../center/dilate.md#反射的上界)，改过核的配分至多为原配分。先在固定有限图取 $R\to\infty$ 即得 (1)。证明只需紧图上每一条边的标量权，不要求对一族多项式的频率作共同截断。

## 应用范围

若 $P$ 也是有界区域中的 Gibbs 场，例如给有限个邻点自旋后单点的密度 $x\mapsto c e^{H\cdot x}$ 且 $|H|,c$ 有界，则右端级数有统一界。这里所说的是对确定的 $P$ 使用 (1)，并没有允许边系数或 $H$ 读取该次抽样的其它自旋。也未从 (1) 推出对常数模式的高斯支配。
