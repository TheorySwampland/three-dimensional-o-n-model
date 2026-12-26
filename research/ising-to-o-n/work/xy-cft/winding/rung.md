# 用一张单层正场控制全部竖边

**有限图定理，研究推导待复核。** 有限铁磁 XY，单位圆先验。对非负纵场 $h$，写 $m(h)_i=E_h X_i$、$K_h(i,j)=E_hY_iY_j$，$X,Y$ 是自旋 $s$ 的两个分量。取相同的两层，在对应点加竖边 $\lambda_i\ge0$，以 $\Lambda$ 表对角阵，$\langle\cdot\rangle_x$ 表竖边为 $x\lambda_i$、两层原场都是 $h$ 的真实平均。对单层场 $H\ge h$ 取
$$
     d=m(H),\qquad
     A=\sqrt\Lambda K_H\sqrt\Lambda,\qquad N=d^{\mathsf T}\Lambda d.
$$
只须 $H$ 满足
$$
                            \|A\|\le\tfrac16 .                       \tag{1}
$$
后文的条件都可先在给定 $H$ 上检验。与[双层小盒](../charge/difference.md#小盒内真实的双层磁化)相比，这里不缩短尺度。另加的场只用来减小横向行和。

## 竖边的三个估计

记原场 $h=u+v$，$u,v\ge0$，$T=u^{\mathsf T} K_h v$。层间差核和增压分别为
$$
 K_x^-(i,j)=\tfrac12\langle(Y_i-Y'_i)(Y_j-Y'_j)\rangle_x,\qquad
 \mathcal B_h(x)=\log\langle e^{x\sum_i\lambda_i s_i\cdot s'_i}\rangle_0 .
$$
$\langle\cdot\rangle_0$ 是仍有两份纵场的独立律。对于 $0\le x\le3$ 有
$$
 \boxed{\begin{aligned}
    \sum_i\lambda_i\langle X_i\rangle_x^2&\le4N,\\
 0\le T-u^{\mathsf T}K_x^-v&\le8xN,\\
 \mathcal B_h(x)&\le x^2\operatorname{Tr}A^2+4x N
                                    + C x^4\operatorname{Tr} A^4 .
 \end{aligned}}                                                     \tag{2}
$$
同时有 $K_x^-\ge0$ 逐点，$2x\sqrt\Lambda K_x^-\sqrt\Lambda\preceq I$ 为二次型比较。

把两份纵场都增到 $H$，用波浪号标记。以双层矩阵记横向二点 $\widetilde K(x)$，令
$$
   \mathcal L=\operatorname{diag}(\Lambda,\Lambda),\qquad
   P=\begin{pmatrix}0&I\\ I&0\end{pmatrix},\qquad
   C(x)=\sqrt{\mathcal L}\widetilde K(x)\sqrt{\mathcal L},\qquad
   b(x)=\sqrt{\mathcal L}\widetilde m(x).
$$
用[保留原场的普通边导数 (2)](../../large-charge/derivative.md)及 $\widetilde m=\widetilde K(H,H)^{\mathsf T}$，逐项有
$$
         C'(x)\le C(x)P C(x),\qquad b'(x)\le C(x)P b(x).
$$
初值 $C(0)=\operatorname{diag}(A,A)$ 与 $P$ 对易。右端在非负表上逐项单调，(1) 保证等式解存在到 $x=3$，故逐项有
$$
        C(x)\le(I-x C(0)P)^{-1}C(0),\qquad
        b(x)\le(I-x C(0)P)^{-1} b(0).
$$
比较可从略微提高的初值及右端出发再取极限。由第二式、两层对称及 $\|\,(I-x C(0)P)^{-1}\|\le2$ 得到增场以后的第一行，再用 Ginibre 缩回 $h$。

第二行上界直接用[层间增边 (2)](../charge/difference.md#层间增边的有限图比较)。下界和逐点非负性用[实色路的比较 (3)](../arm/project.md#非负切段核)。最后的二次型界见[双层差读数 (1)](../charge/difference.md#结论)，也可直接用高斯积分。以 $\xi_i$ 为独立标准平面高斯，把密度乘 $Z(h+\sqrt{x\Lambda}\xi)^2$ 并归一。两层条件于 $\xi$ 独立同律，故 $K_x^-$ 是单层场下横向协方差的均值。对新密度的对数在第二坐标求 Hessian 再取均值，得到 $2x\sqrt\Lambda K_x^-\sqrt\Lambda-I$。它是对数梯度二阶矩的负数。

对 $\mathcal B'_h(x)$ 中各个对应点的点积，同样先以 Ginibre 增场，纵向连通二点不超过横向二点。故
$$
   \mathcal B'_h(x)\le4 N+2\operatorname{Tr} C^{12}(x)
       \le4 N+2x\operatorname{Tr}A^2+
             2\sum_{j\ge1}x^{2j+1}\operatorname{Tr}A^{2j+2}.
$$
尾项由 (1) 至多 $C x^3\operatorname{Tr}A^4$。积分即得。这里二次迹的常数为一，下节要消去这一整项。

## 给定远端真角的报告

允许原图还有一组额外点 $B$。在全图取非负纵场，给定 $B$ 的真角表 $V$，在其余点观测
$$
             \mathcal Y_i=\sqrt{\lambda_i}\,s_i+Z_i
$$
其中 $Z_i$ 是独立标准平面高斯。上面的单层图取去掉 $B$ 后的诱导图。$h$ 为保留的纵场加上把 $B$ 固定到第一轴正向所得的纵场。$A,N$ 一律由这张单层图和同一张 $H$ 读取。令 $J$ 同时转动所有观测的两个分量、保持 $V$ 不动，$I_J$ 为角参数在零的 Fisher 信息。则
$$
 \boxed{\quad
    I(\mathcal Y:V)+I_J(\mathcal Y,V)
               \le C\big(N+\operatorname{Tr} A^4\big).
       \quad}                                                      \tag{3}
$$
两项亦可把 $V$ 换成经过独立通道的记录。$B$ 可为空。没有要求 $V$ 的各角同号，右边也没有 $\operatorname{Tr}A^2$。

给定 $V$ 后独立取两份样本，把 $\mathcal B_h(x)$ 换成这两份的重叠增压。其导数由[给定角后再对齐](../charge/mixed.md#条件化后再对齐)压到 $\mathcal B_h'(x)$，故 (2) 末行逐份成立。写 $\mathcal A=A\otimes I_2$，$M$ 为实际全图中 $\sqrt\Lambda s$ 的非中心二阶矩阵。令 $G$ 是去掉 $B$ 后的单层零场核。对剩余点 $i,j$，
$$
         2K_H(i,j)\le2G(i,j)\le E(s_i\cdot s_j)
                     \le 2K_H(i,j)+d_i d_j.
$$
确实下界先撤场再恢复普通边，用 Ginibre 即可。上界把 $B$ 全钉、增场至 $H$，再用[纵向连通二点上界](../arm/vacuum.md#记号与抽路)。因而
$$
    \operatorname{Tr}(\mathcal A M)\ge\operatorname{Tr}\mathcal A^2,
 \qquad
    \operatorname{Tr}(\mathcal A^3 M)
                  \le\operatorname{Tr}\mathcal A^4+\|A\|^3 N .
$$
对给定 $V$ 的报告 $\sqrt{x\Lambda}s+Z$ 用[后验双抽样 (2)](../charge/posterior.md#一般报告)，参考协方差取 $I+x\mathcal A$。先对 $V$ 积分就可使用上面的两项迹，因含二阶矩处都是线性的。对 $0\le x\le3$ 得
$$
 E_V D\big(\mathcal L(\sqrt{x\Lambda}s+Z\mid V)\Vert
                           \mathcal N(0,I+x\mathcal A)\big)
                  \le C \big(x N+x^4\operatorname{Tr}A^4\big).
$$
二次项的抵消用 $\operatorname{Tr}\mathcal A^2=2\operatorname{Tr}A^2$。在 $x=1$ 得互信息上界，在 $x=3$ 用[匹配高斯的旋转 Fisher 界 (1)](../pressure/rotation.md)和 (1) 即证 (3)。

## 单层场的选取

若能找到 $a>0$，使得 $H=h+a\Lambda\mathbf1$ 时 $\max_{i:\lambda_i>0}m_i(H)\le a/6$，则由 $K_H H=d$ 及 Schur 检验即有 (1)。也可在每点自适应。取方程
$$
                         d=m(h+6\Lambda d)
$$
的最大非负解，$H=h+6\Lambda d$ 同样满足 (1)。确实先把 $h$ 换成 $h+\epsilon\mathbf1$，从全一表开始迭代。由 Ginibre 单调下降得到严格正解。在解上 $6K_H\Lambda d\le d$ 给出 (1)。送 $\epsilon\downarrow0$，由单调性与连续性得到原方程的解和范数上界。任一原方程非负解都逐步不超过上述迭代，故所得解最大。这一选场论证不需要两层图本身的磁化率估计。
