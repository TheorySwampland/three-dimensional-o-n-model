# 任意阶单点谐波之间的逐行比较

**研究推导，待复核。** 取[两轴同强的有限图](product.md)，记 $z_i=X_i+\mathrm i W_i$，场为 $h_i X_i$，$h_i\ge0$，角平面外允许同一页的其它作用。令
$$
 \begin{gathered}
   I_{ki}=\operatorname{Im}z_i^k,\qquad B_{ki}=\operatorname{Re}z_i^k,
     \qquad c_{ki}=\mu B_{ki},\qquad c_{0i}=1,\\
   M_i=c_{1i},\qquad A_i=c_{2i},\qquad
   K_{ij}=\mu(W_i W_j),\qquad H_{ki,j}=\mu(I_{ki}W_j).
 \end{gathered}
$$
以下 $k,l\ge1$。两位置可重合。则 $H_{ki,j}$ 逐项非负，满足
$$
          \sum_j h_j H_{ki,j}=k c_{ki}.                              \tag{1}
$$
又有
$$
 \boxed{\quad
   \max\{|\mu(I_{ki} I_{lj})|,\
                |\operatorname{Cov}(B_{ki},B_{lj})|\}
    \le l c_{l-1,j} H_{ki,j}
     +\sum_{r=2}^{\min(k,l)}
        \binom kr\binom lr r!\,2^{r-1} c_{k-r,i}c_{l-r,j} K_{ij}^r .
 \quad}                                                              \tag{2}
$$
右端还可与交换两端后的式子取小。特别在有场图上，把 $H_{ki,j}$ 粗估成 $k c_{k-1,i}K_{ij}$ 会损失 (1) 中真正的 $c_{ki}$。

## 子式

用[同号与异号的两个行列式](product.md#二元行列式)，对每个逼近把两块 $R,S$ 正交对角化，其本征值非负，分别记为 $\lambda,\kappa$。以 $e_j$ 记基本对称多项式。$x^k y^l$ 系数乘 $k!l!$，再减去两个边缘相应系数的乘积，得到
$$
 \sum_{r=1}^{\min(k,l)}(-\sigma)^r C_r^\sigma,\quad
 C_r^\sigma=k!l!\!\!\sum_{|U|=|V|=r}
       e_{k-r}(\lambda_{\setminus U})e_{l-r}(\kappa_{\setminus V})
                                   |\det T_{U,V}|^2\ \ge0 .
$$
这是先在两块中选取共用非对角矩阵元的行、列，再按剩余位置选对角项的展开。$T$ 及本征值允许依赖 $\sigma$。在极限中，左式是 $z_i^k$ 和 $z_j^l$ 或 $\bar z_j^l$ 的双线性协方差。两个符号的半和给实部读数的协方差，半差给虚部读数的协方差，后者就是二点矩。若 $l=1$，仅有 $r=1$，且
$$
     H_{ki,j}=\lim\tfrac12(C_1^++C_1^-)\ge0 .
$$
在一般 $l$ 下将 $e_{l-1}(\kappa_{\setminus V})$ 换成 $e_{l-1}(\kappa)$，第一项因此至多为 $l c_{l-1,j} H_{ki,j}$。对 $r\ge2$，两侧基本对称式都放大，并用
$$
         \sum_{|U|=|V|=r}|\det T_{U,V}|^2
                    \le\|T\|_{\rm HS}^{2r}/r!.
$$
两个符号的 $\|T\|_{\rm HS}^2$ 之和趋于 $2 K_{ij}$，所以半和的极限上界正是 (2) 所列。最后在 $X,W$ 作共同转动，对 $I_{ki}$ 分部即得 (1)。

## 主根与其余根

以有限逼近中的 $M=\sum\lambda_\alpha,\ A=2e_2(\lambda)$ 表示第 $i$ 点的前两阶读数。在 $M>0$ 时，
$$
          M-\lambda_\alpha\ge A/(2M).
$$
确实 $A=M^2-\sum\lambda_\alpha^2\le2M(M-\lambda_\alpha)$。因此 $k=2,l=1$ 的子式还给出
$$
       A_i K_{ij}/M_i\le H_{2i,j}\le 2 M_i K_{ij}
                          \qquad(M_i>0).                             \tag{3}
$$
更一般对任意 $k\ge2$，
$$
       \frac{c_{ki}}{M_i}K_{ij}\le H_{ki,j}
                              \le k c_{k-1,i}K_{ij}.
$$
因为 $e_k(\lambda)\le M e_{k-1}(\lambda_{\setminus\alpha})$，后者按是否使用 $\alpha$ 分开即可见。特别当 $A_i>0$ 时，以 (1) 将 $h_j H_{2i,j}$ 归一为概率，该行至少保留了 $h_jK_{ij}/M_i$ 的一半。这里没有要求两行都随场强单调。

## 二次谐波行和

若各 $M_j\le M$，则
$$
  \sum_j h_j\,\max\{|\operatorname{Cov}(B_{2i},B_{2j})|,
                       |\mu(I_{2i}I_{2j})|\}
                 \le 4M A_i+4\sum_j h_j K_{ij}^2 .                  \tag{4}
$$
其中第一项相对[逐点比较](product.md#同一强平面中的两点二次谐波)用 $M A_i$ 代替 $M^2 M_i$。在三维齐次易平面图上，令 $V$ 为体积。若 $0<h\le1$ 固定并先取热力学极限，余项每行至多 $C\sqrt{hM}+o_V(1)$。事实上 $\widehat K(k)\le C/|k|^2$ 于非零格频，另有 $0\le\widehat K(k)\le M/h$，因此取截断 $\sqrt{h/M}$，对两个区域的平方和分别估计即可。

各向同性时，$Y$ 为任意横轴，还得到
$$
      \frac hV\operatorname{Var}\sum_i Y_i^2
            \le C[M A+\sqrt{hM}]+o_V(1).
$$
确实 $1-N Y_i^2$ 是 $X_i^2-Y_i^2$ 加其余横轴与 $Y$ 的平方差之和。任一对空轴的平方差二点为四倍混合二点，后者至多 $K_{ij}^2$，由[横向二路](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#结论)。用方差平方根的三角不等式即得。本页没有将 (4) 中的 $M A$ 改成 $A^2/M$，也没有从这个行和独立得到较强的正场磁化幂次。
