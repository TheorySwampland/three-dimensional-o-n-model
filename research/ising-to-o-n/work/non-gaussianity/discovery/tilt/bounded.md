# 用平衡双曲余弦倾斜把两份磁读数同时有界化

**研究推导，待复核。** 适用于[逐面读取](../plane.md)的三、四分量零场周期磁化率端点，也适用于自由临界 XY。$N=d+e$，各块一或二维，$p=d/N,\ p'=e/N$。$X,Y$ 为各块的一根实色，$q_i$ 为第一块平方振幅减 $p$，$\mathbb E X_f^2=1$，$f\ge0$。设
$$
    h_i=d\,\mathbb E[X_f^2 q_i]=-e\,\mathbb E[Y_f^2 q_i],\qquad
                  D=de(1-\mathbb E X_f^4/3).
$$
本页引入两份有界读数，使原图中 $h_i,D$ 的尺度都保留，同时允许按原图的一侧预测处理测量。**不要求 W。**

## 有界的两份删场读数

置 $A=\cosh(\sqrt p\,X_f)$，$B=\cosh(\sqrt{p'}\,Y_f)$。在共同倾斜 $d\nu=AB\,d\mu/Z$ 下取
$$
        Z=\mathbb E_\mu AB,\qquad
           P=1-A^{-1},\qquad Q=B^{-1}-1 .
$$
$\mu$ 是零场原图律。任意再乘逐点振幅正权后，$P,Q$ 对每个 $q_i$ 的协方差、二者的协方差及 $q$ 的两两协方差都非负。确实给定振幅后，两块角度独立。$A$ 的条件配分是第一块在同轴正场下的相对配分，由反号对称。$P$ 给定振幅后的均值是 $1$ 减去这份相对配分的倒数。配分的非负偶次展开中每一项都随第一块振幅递增，用同块 Ising 或 XY 的角比较。$Q$ 在第二块同理，因第二块振幅随第一块递减，所取符号仍给递增。倾斜的振幅律有格条件，因为两块的角配分可分别用同向场和幽灵点处理，见[带场格条件](../../spur/lock.md#第一枚根不能单独消失)。这些有限图符号按有限支撑的实际读数取热力学极限，亦适用于后文的报告后验。

有精确的比较
$$
 \boxed{\begin{aligned}
   &\mathbb E_\nu q_i=0,\qquad
       \operatorname{Cov}_\nu(P,q_i),\
       \operatorname{Cov}_\nu(Q,q_i)\ge h_i/(2N Z),\\
   &0\le\operatorname{Cov}_\nu(P,Q)\le C_N D ,
                         \qquad 1\le Z\le e^{1/2}.
 \end{aligned}}                                                       \tag{1}
$$
确实 $AB$ 是沿四个平衡方向的磁指数的平均。对每个方向 $n$，$q_i$ 的无迹矩阵 $S$ 满足 $n^{\mathsf T}S n=0$，绕 $n$ 旋转给第一式。两份协方差分别为 $-\mathbb E_\mu[B q_i]/Z$ 和 $\mathbb E_\mu[A q_i]/Z$。各个偶次项都有正确符号，由零场的两块振幅偏序，保留二次即得下界。

记 $L(s)=\mathbb E_\mu e^{\sqrt{2s}X_f}$。则 $Z=L(1/2)$，且
$$
  \operatorname{Cov}_\nu(P,Q)=
          \frac{L(p/2)L(p'/2)-L(1/2)}{Z^2}.
$$
由[实方向根式 (3)](../../traceaxis/tilt.md#与普通源相同的交错)，
$L(s)=e^{a s}\prod_j(1+\lambda_j s)$，$a+\sum\lambda_j=1$，
$\sum\lambda_j^2=D/(de)$，末式比较二次系数。因而
$$
   0\le\log \frac{L(p/2)L(p'/2)}{L(1/2)}
          =\sum_j \log\left(1+\frac{pp'\lambda_j^2}
                                           {4(1+\lambda_j/2)}\right)
           \le pp'D/(4de).
$$
这给 (1)。顺便由相同乘积下界，$\operatorname{Cov}_\nu(P,Q)\gtrsim_N D$。

## 一侧预测

若 $f$ 支于第零面及其过去，$\nu$ 的倾斜因子也只用该过去，且 $\|AB\|_{L^2(\mu)}\le C$，由磁指数界。故在任意后续第 $k$ 面，给出两份独立后验的已启用振幅无序对，按[逐面非负密度 (2)](../plane.md#一枚新点的预测)取
$$
             Z_i^P=\tfrac12\mathbb E_s[
                        (P-P')(q_i-q_i')\mid\mathcal U].
$$
这里撇指副本。对 $l=i_1-k\ge0$，联合报告及两份后验有
$$
               0\le Z_i^P,\qquad
                 \|Z_i^P\|_m\le C m^2/(1+l)\qquad(m\ge2).           \tag{2}
$$
同理适用于 $Q$。事实上在有序真实过去上，未来的两份 $q_i$ 仍可分别换成**零场原图**的过去预测。由 $|P-P'|\le1$，单份的边缘为 $\nu$，使用 Hölder 及[单点二次界 (1)](point.md)的 $2m$ 阶即可。符号由给定全部振幅时两条件均值的递增性及交换格条件给出，$l=0$ 直接用有界性。
