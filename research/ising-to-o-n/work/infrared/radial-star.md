# 一个共同高斯坐标与任意多个独立叶点

沿用[有符号径向判据](radial-sign.md)的 $p,M,Q_A$，允许任意实 $\alpha\ge1$。设
$$
           A=\mathbf1\mathbf1^\top+
                  \alpha^{-1}\operatorname{diag}(a_i),\qquad
                    a_i>0,\qquad U=\mathbf1.
$$
这是一个星图的叶点协方差，$A^{-1}\mathbf1>0$。全部叶点各标记一次。将 $a_i$ 相同的叶点编作一组。

**结论。** 在由 $\mathbf1$ 及各组内和为零的向量张成的子空间，有
$$
     V^\top Q_A(U)V\ \ge\
                 (1+1/\alpha)\|M V\|^2.                               \tag{1}
$$
因此所有 $a_i$ 相同就有任意阶数的全空间加强界。对一般 $a_i$，还有
$$
       V^\top Q_A(U)V\ \ge\frac1\alpha (V^\top M U)^2
           \quad\text{若 }|\operatorname{supp}V|\le\alpha+1 .           \tag{2}
$$
这里的支撑是标记行上的 $V$，不是精度乘 $V$ 的支撑。两式都允许任意符号。

## 径向随机变量

令 $z$ 的概率密度正比于
$$
                z^{\alpha-1} e^{-z}\prod_i (z+a_i),\quad z>0 .
$$
写 $l_i=1/(z+a_i)$，$p_i=z l_i$，$h_i=\alpha l_i-z l_i^2$，$m=\mathbb E z$。则
$$
 \begin{aligned}
     M&=\mathbb E B(z),\qquad
          B(z)=z l l^\top+\operatorname{diag}(h_i),\\
       R_i:=(M\mathbf1)_i&=\mathbb E p_i,\\
     Q_A(\mathbf1)&=RR^\top/\alpha-\operatorname{Cov}(z,B(z)).
 \end{aligned}                                                        \tag{3}
$$

为证公式，把公共矩阵 $\mathbf1\mathbf1^\top$ 乘 $\lambda>0$。展开各行时，从对角补项选出的指标自成圈，其余活动集 $S$ 的贡献为
$(\alpha)_{|S|}\lambda^{|S|}\prod_{i\notin S}a_i$。其中 $(\alpha)_k$ 是上升阶乘，等于在 $k$ 个点上一切置换按每圈因子 $\alpha$ 求和。这给出以 $\mathrm{Gamma}(\alpha,\text{尺度 }\lambda)$ 积分 $\prod(z+a_i)$ 的公式。对协方差求导，给定活动集大小 $k\ge1$，若 $i,j\in S$，有向元 $ij$ 的对数导数贡献为
$$
                 \frac{1+(\alpha-1)\delta_{ij}}{\lambda(\alpha+k-1)}.
$$
确实，指定一弧后余下置换相当于删去一个点，自环时另乘 $\alpha$。若任一端不在 $S$，贡献为零。给定 $S$，$z$ 为形状 $\alpha+k$、尺度 $\lambda$ 的 Gamma 变量，故分母倒数正是条件均值 $\mathbb E[1/z\mid S]$。反向给定 $z$，各指标以概率 $p_i$ 独立活动。于是 $M=\mathbb E B(z)$，在 $\lambda=1$ 取行和得 $R_i=\mathbb E p_i$。对 $\lambda$ 在一处求导，只有分布变动，得 (3)。

对任意实向量 $V$，记 $y_i=V_i l_i$，$k=|\operatorname{supp}V|$。逐项微分得到
$$
  (V^\top B(z)V)'=-\alpha\sum_i y_i^2+
                 2\sum_{i<j}(1-p_i-p_j)y_i y_j
                 \ \le\ (k-1-\alpha)\sum_i y_i^2.
$$
故当 $k\le\alpha+1$ 时协方差非正，得到 (2)。

## 同时平移全部叶点

活动集的大小记为 $L$。行和公式在一般 $\lambda$ 下为
$(M\mathbf1)_i=\mathbb E p_i/\lambda$。因活动集权随 $\lambda$ 按 $\lambda^L$ 变化，故
$$
         \mathbf1^\top Q_A(\mathbf1)\mathbf1
           =\frac{(\mathbb E L)^2}{\alpha}+\mathbb E L-\operatorname{Var}L.
$$

令 $L_0(z)=\sum_i l_i$。以后仍取 $\lambda=1$。分部积分给
$$
       m=\alpha+\mathbb E[zL_0],\qquad
       \mathbb E z^2=(\alpha+1)m+\mathbb E[z^2 L_0].
$$
在 $z$ 倾斜下，$z$ 与 $L_0$ 负关联，故
$\mathbb E[z^2L_0]\le(\mathbb E z^2)\mathbb E[zL_0]/m$，于是
$\mathbb E z^2\le(1+1/\alpha)m^2$。仍在 $z$ 倾斜下分别以 $p_i,z$ 和递减的 $p_i/z$ 作比较，得到
$$
      \mathbb E p_i^2 \le
        \frac{\mathbb E[z p_i]}{m}\mathbb E p_i
           \le\frac{\mathbb E z^2}{m^2}(\mathbb E p_i)^2 .
$$
由 Cauchy–Schwarz 知 $\operatorname{Cov}(p_i,p_j)\le R_i R_j/\alpha$。由给定 $z$ 的条件独立性，
$$
    \operatorname{Var}L
       =\sum_i R_i(1-R_i)+2\sum_{i<j}\operatorname{Cov}(p_i,p_j)
       \le \mathbb E L+\frac{(\mathbb E L)^2}{\alpha}
                                  -(1+1/\alpha)\sum_i R_i^2 .
$$
这就证明 (1) 在 $\mathbf1$ 方向成立。

## 组内零和方向

先取 $a_i=a_j=a$ 的两个指标。组内差 $e_i-e_j$ 是 $B(z)$ 的特征向量，特征值为
$$
                    h(z)=\frac{\alpha-1}{a+z}+\frac{a}{(a+z)^2}.
$$
所以 (1) 在该方向等价于
$$
              -\operatorname{Cov}(z,h(z))\ge
                    (1+1/\alpha)(\mathbb E h(z))^2.                  \tag{4}
$$

将其余叶点因子按 $z$ 的幂展开，可将当前分布写为下列各律的凸组合，
$$
       d\nu_\beta(z)
          =\frac{(a+z)^2}{B_\beta}\frac{z^{\beta-1}e^{-z}}{\Gamma(\beta)}\,dz,
   \qquad B_\beta=a^2+2\beta a+\beta(\beta+1),\qquad \beta\ge\alpha.
$$
随 $\beta$ 增大，$z$ 的均值递增而 $h$ 的均值递减，因密度比单调。因此 (4) 左侧不少于各项左侧的加权平均，右侧不超过各项右侧的加权平均。只需逐项证明。

写 $D_\beta=\alpha a+(\alpha-1)\beta$，则
$$
    \nu_\beta(h)=D_\beta/B_\beta,\quad
   -B_\beta^2\operatorname{Cov}_{\nu_\beta}(z,h)
       =2\beta(a+\beta+1)D_\beta-\beta(\alpha-1)B_\beta .
$$
从后式减去 $(1+1/\alpha)D_\beta^2$，所得恰为
$$
   (\alpha+1)(\beta-\alpha)a^2+
     2\beta\big(\alpha(\beta-\alpha)+\alpha+1\big)a+
     \beta^2(\alpha-1)\big(\beta-\alpha+1+1/\alpha\big)\ge0 .
$$
由此得 (4)。每组零和空间由这些差张成，$M,Q_A(\mathbf1)$ 在该空间都按标量作用，且与常数向量正交，故 (1) 对所述整个子空间成立。

这些计算没有给出多个不同参数组的全体组常数向量上的比较。尤其 (2) 不能直接用于两个物理端点的任意有符号组合，因为乘 $A$ 后的方向可能遍及全部叶点。
