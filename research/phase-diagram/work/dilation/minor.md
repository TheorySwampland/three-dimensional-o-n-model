# 删除指定点的全部行后比较两阶

研究推导，待复核。沿用[添一行](row.md)的任意有限图、$N\ge3$、投影维数 $m\in\{3,4,6\}$ 和各阶测度。把该文的行数公式也用于 $r=0$，按[边逐列展开 (1)](../inequality/incidence.md#每条边给一列)有 $\Omega_0(1)=1$。记 $\mathbb E_r$ 为 $\Omega_r$ 归一后的期望。固定 $i$，以下都取 $j\ne i$。把[二阶收缩](collision.md#对角收缩)拆出同号二荷后，剩余两项都能用删去 $i$ 全部行后的同一个局部矩阵计算。

## 结论

把[添行](row.md#一阶样本和加行规则)中的原始高斯矩阵去掉 $i$ 的全部行，得到 $Y$。从 $D_h$ 删除这些行列得到 $D^\circ$。在列空间记 $P$ 为只保留与 $i$ 关联的列的正交投影，记
$$
   K=\ker Y,\qquad L=(\operatorname{im}P)\cap K^\perp,\qquad
   T_0=\Pi_L\big((D^\circ)^{-1/2}Y\big)^\dagger,\qquad
   B_j=h_i^{-1}T_0 E_j T_0^*,\qquad B=\sum_{j\ne i}B_j .
$$
$\Pi_L$ 是到 $L$ 的正交投影，$\dagger$ 为 Moore–Penrose 逆，$E_j$ 投影到 $j$ 的全部行。空矩阵按零算。记
$$
 \begin{aligned}
   \alpha&=m/2,\qquad c=\alpha-1=2/\delta,\qquad
   U=1+\operatorname{tr} B,\quad U_j=\operatorname{tr} B_j,\\
   T&=\operatorname{tr} B^2,\quad T_j=\operatorname{tr}(B B_j),
                               \quad P_j=\operatorname{tr}(B^2 B_j).
 \end{aligned}
$$
迹取实部。记 $q=\dim\ker Y^*$。零阶必有 $q=0$，一阶有 $q\in\{0,1\}$，且 $q=1$ 正是[一阶端点表](row.md#结论)的 $\ell_i=0$。在一阶上定义
$$
 \widehat U_j=
 \begin{cases}
      U_j,&q=1,\\[2mm]
      \displaystyle\frac{\alpha}{\alpha+1}
       \frac{(U^2+\alpha T)U_j-2UT_j-cP_j}{U^2+cT},&q=0 .
 \end{cases}
$$
用 $z_l=s_l^1+\mathrm i s_l^2$ 和 $n_{ij}=\langle z_i z_j\bar z(\mathbf1)^2\rangle$，则
$$
 \boxed{\quad
       G_{ij}=\frac N m\mathbb E_0 h_i^2 U_j,\qquad
       G_{ij}^\star=\frac N{4\Gamma} n_{ij}
                    +\frac N m\mathbb E_1 h_i^2\widehat U_j .
       \quad}                                                       \tag{1}
$$
逐样本有
$$
     0\le\widehat U_j\le U_j,\qquad
           \sum_{j\ne i}\widehat U_j
             \le\frac{\alpha}{\alpha+1}\sum_{j\ne i} U_j
                               \quad\text{若 }q=0.                  \tag{2}
$$
特别地在三维偶周期最近邻 $X=\chi_L,\ V=L^3$ 下，
$$
   \frac{X'}{3X^2}=\frac N{4X^2} n_{ij}
             +\frac{NV}{mX}\big(\mathbb E_1 h_i^2\widehat U_j
                                         -\mathbb E_0 h_i^2 U_j\big)
                      \qquad (i\sim j).
                                                                    \tag{3}
$$
首项在 $[0,2/N]$，由[同号两枚端点](../doubling/charge.md#均匀两枚端点标签)的上界。这里直接使用两个正项的差，若在一阶先把 $\widehat U_j$ 写成 $U_j$ 减非负项，可能产生两个发散的积分。

## 固定删行后的矩阵

固定隐去坐标、所有边重数、其余各点的行数及 $Y$。把数域维数记为 $\delta$。在阶数 $r=0,1,2$ 中，要有非零质量则 $r\ge q$，且根行数等于 $d+p$，其中
$$
                d=\dim K,\qquad p=r-q .
$$
还须 $P|_K$ 单射。只要满足此要求，便可以从同一 $Y$ 考虑从 $q$ 开始的各阶。把列按 $K\oplus K^\perp$ 分开。根行矩阵 $R$ 在 $K$ 上的限制记作 $R_K$，它的每行协方差为 $P$ 在 $K$ 上的压缩。给定 $R_K$，在根行空间选取 $(\operatorname{im} R_K)^\perp$ 的一组标准正交基，用它将 $R$ 左乘压成 $p$ 行。在 $PK$ 上为零，在 $L$ 上同律于 $G\Pi_L$，$G$ 是独立的 $p$ 行标准高斯。这用到 $\operatorname{im}P=PK\oplus L$。

令
$$
          A=I_p+G B G^*,\qquad D_j=G B_j G^* .
$$
在按 $D_h^{-1/2}$ 加权的原矩阵中，把 $K$ 对应的列空间剔去，剩下的 Gram 行列式在 $K^\perp$ 上是
$$
   \det\nolimits_{K^\perp}\big(Y^*(D^\circ)^{-1}Y\big)\det A .
$$
这是行列式引理，并使用
$T_0 T_0^*=\Pi_L(Y^*(D^\circ)^{-1}Y)^\dagger\Pi_L$。计入原来的 $\det D_h$ 及 $K$ 上 $d$ 维的贡献，[原权中的 $H$](row.md#一阶样本和加行规则)就是
$$
  h_i^p\,\det D^\circ\,
       \det\nolimits_{K^\perp}\big(Y^*(D^\circ)^{-1}Y\big)
       \det(R_K^*R_K)\det A .
$$
如[指定点行积分](../inequality/incidence.md#指定点的行积分)，$\det(R_K^*R_K)^2$ 的积分给压缩协方差的行列式平方乘 $\prod_{l=1}^d(p+l)(p+l+c)$。与根的行数阶乘、上升阶乘相消后，同一 $Y$ 在 $\Omega_{q+p}$ 中的贡献相对 $\Omega_q$ 正好是
$$
              \frac{h_i^{2p}}{2^p p!(\alpha)_p}
                              \mathbb E_G (\det A)^2 .               \tag{4}
$$
有附加测试时把测试保留在高斯积分内。

在新核中，先取根行上所选的 $p$ 列标准正交基，在其它行的填充值为 $-T_0^* G^*/\sqrt{h_i}$，所得列的 Gram 矩阵正是 $A$。它们与支撑在其它行上的 $q$ 维旧核正交。先在这 $p$ 列右乘 $A^{-1/2}$，再补旧核的标准正交基。于是 $M_i$ 是 $A^{-1}\oplus0_q$，$M_j$ 的左上块是 $A^{-1/2}D_j A^{-1/2}$，特别是
$$
              \operatorname{tr}(M_i M_j)=\operatorname{tr}(A^{-2}D_j).
                                                                    \tag{5}
$$
$q=0$ 的一阶取 $p=1$，$\ell_i\ell_j(\det A)^2=D_j$，$q=1$ 时 $\ell_i=0$。因此 $\Gamma\mathbb E_1\ell_i\ell_j$ 用 (4) 和 $\Omega_1(1)=\Gamma/N$ 即给 (1) 首式。

## 二阶的两个情形

按[加行的式 (4)](row.md#两阶的质量和核)，将
$$
      a_i a_j(1-\lambda+\lambda\xi_i\cdot\xi_j)
       =\tfrac14\operatorname{tr}(M_i M_j)
                       +\tfrac1N a_i a_j(1-\xi_i\cdot\xi_j)
$$
代入，得
$$
     G^\star_{ij}
       =\frac N{4\Gamma} n_{ij}
                  +\frac{N^2}{\Gamma}\Omega_2(\operatorname{tr}(M_i M_j)).
                                                                    \tag{6}
$$
$q=2$ 时 $M_i=0$。$q=1$ 时 $p=1$，(4)–(5) 给最后一项在这一部分的贡献为 $(N/m)\mathbb E_1[1_{\{q=1\}} h_i^2 U_j]$。注意若在此直接对 $\operatorname{tr} M_i\operatorname{tr} M_j$ 作同一替换，会漏掉 $M_j$ 在旧核上的迹。

剩下 $q=0$，二阶取 $p=2$。写两行高斯为 $g,g'$，记 $D=D_j$ 和 $C=g B (g')^*$。则
$$
 \begin{aligned}
   \mathbb E[A_{22}^2 D_{11}]&=(U^2+cT)U_j,\\
   \mathbb E[|C|^2 D_{11}]&=T U_j+cP_j,\\
   \mathbb E\operatorname{Re}(A_{11} C D_{21})
       &=\mathbb E\operatorname{Re}(A_{22} C D_{21})=U T_j+c P_j .
 \end{aligned}
$$
后两行先对一行高斯积分，再用实二次型协方差 $c\operatorname{tr}(B B')$，非自伴积先取自伴部。展开二阶伴随矩阵的平方可得
$$
       \mathbb E_G[(\det A)^2\operatorname{tr}(A^{-2}D_j)]
          =2\big((U^2+\alpha T)U_j-2UT_j-cP_j\big).
$$
而一阶 $p=1$ 时 $\mathbb E_G (\det A)^2=U^2+cT$。按 (4) 分别代入，得到 (1)。

(2) 的非负性由 (5) 保证，另一边由
$$
    U_j-\widehat U_j
      =\frac{(U^2-T)U_j+2\alpha UT_j+\alpha cP_j}
                   {(\alpha+1)(U^2+cT)}
        \qquad (q=0)
$$
读出。对 $j$ 求和用 $\sum_j U_j=U-1,\sum_j T_j=T$ 即可。不可积性可在一条边的一份副本上看出。令 $N=m$，根以外的另一个点恰有一行，则 $Y$ 为一个标量高斯 $y$，$U_j=|y|^{-2}$。一阶积分在零附近的密度相对该高斯律正比于 $|y|^4(U^2+cT)$，有严格正的极限。若 $\delta\le2$，一阶单独的 $U_j$ 不可积。式 (1) 中先合并的量则可积。

(3) 的余项还须比较同一删行观测在零阶与一阶的分布，尤其 $q=1$ 时 (2) 不带严格增益。
