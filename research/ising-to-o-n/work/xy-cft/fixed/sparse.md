# 局部相位在稀疏片上的逼近代价

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一伸缩不动磁场。若有非平凡物理特征标 $\chi$，令 $d=d_\chi>2$ 为[本荷的底能](cone.md#结论)。给定 $g\in G$，$\chi(g)\ne1$。在单位盘严格内部取两只同心方片 $Q\Subset V$，中心为零，令 $u\in\mathcal D(V)$ 是[在 $Q$ 内实现 $g$ 的模一乘子](../screening/local.md#取掉远框外的相位)。本页给出[小面积乘子逼近](../clock/scatter.md#结论)尚须支付的一项误差。

## 硬留白

存在 $a,c,r_0>0$，使 $B_a\Subset Q$ 且下述结论成立。这里 $B_a$ 是时零平面的开盘。若 $U\subset V$ 开，$h$ 是 $\mathcal D(U)$ 中的任一模一乘子，对每个 $0<r<r_0$ 令
$$
                  A_r=\{x\in B_a:\operatorname{dist}(x,U)>r\}.
$$
则有真空角律下的估计
$$
           \boxed{\quad
               E_p|u-h|^2\ \ge\ c\, |A_r|\,r^{2d-2}.
           \quad}                                                   \tag{1}
$$
因此也有 $E_p\operatorname{Var}(u\mid\mathcal J(U))\ge c\,|A_r|\,r^{2d-2}/4$。确实给定角记录的条件均值可以按其辐角改成模一函数，零处任选。它与 $u$ 的二阶距离至多为原来的两倍。对有界区域的允许读数用[局部面芽及乘子生成](../clock/scatter.md#开区及物理乘子)。

## 一枚固定的外试验

取 $X\in M_1$ 为[非负底态制备](fusion.md#可选保正的制备)，共轭荷为 $\chi$，$E_d\mathcal J X\Omega=v_\chi$，范数容许固定常数。记
$$
    Y=J_1 X J_1,\qquad
    X(r,x)=U(x)L_r X L_r^* U(x)^* ,
$$
其中 $J_1$ 为单位盘模共轭，$U(x)$ 为空间平移。则 $Y\in M_1'$，并对 $|x|\le a$ 及 $r<r_0$ 有
$$
                \Re\omega(YX(r,x))\ge c_1 r^d .                     \tag{2}
$$
在 $x=0$，由[两份模内积 (4)](../screening/low.md#将两份模内积搬到同面小盘)的不同半径版，左侧正是 $\langle\mathcal J X\Omega,r^D\mathcal J X\Omega\rangle\ge r^d$。对位置变化，可先固定 $b<1/2$，将 $X(r,x)$ 的盘模读数写作
$$
        \mathcal J X(r,x)\Omega=
            e^{x_1 P_1+x_2 P_2} b^D (r/b)^D\mathcal J X\Omega .
$$
由[全部物理荷的生成元变换 (3)](../copy/covariant.md#盘内读数按生成元变换)，先在有限输出带作此计算，平移只升能量。$e^{x_1P_1+x_2P_2}b^D$ 在小固定邻域内算子范数解析，因[升算子的线性界 (2)](../copy/cylinder.md#生成元)。右端最后向量范数至多 $(r/b)^d\|X\|$。由此在 $x=0$ 处的改动模至多 $C|x|r^d$，取 $a$ 充分小即得 (2)。

另有
$$
     |\omega(X(r,x)^*X(r,y))|+
     |\omega(X(r,x)X(r,y)^*)|
                \le C\min(1,(r/|x-y|)^{2d}) .                       \tag{3}
$$
两中心相距 $R>4r$ 时，在各中心分别取半径 $R/3$ 的盘，记其代数为 $M,N$。两基盘的开发展严格类空分离，故 $N\subset M'$。对 $A=X(r,x),B=X(r,y)$，写
$$
       |\langle A\Omega,B\Omega\rangle|
              \le\|\Delta_M^{1/4}A\Omega\|
                              \,\|\Delta_M^{-1/4}B\Omega\|
              \le\|\Delta_M^{1/4}A\Omega\|
                              \,\|\Delta_N^{1/4}B\Omega\|.
$$
后一项由真空 Tomita 图包含，$\Delta_{M'}^{1/2}$ 的域含 $\operatorname{Dom}\Delta_N^{1/2}$，且在其上两份范数相等。因而 $\Delta_{M'}\le\Delta_N$ 按形式成立，取平方根后用 $\Delta_{M'}=\Delta_M^{-1}$。两端各由[盘模精确缩放](../screening/low.md#全部荷上的四分之一模幂)得到 $(3r/R)^d\|X\|$。伴随的最低能量相同，见[伴随的正号](fusion.md#可选保正的制备)。其余范围用算子范数即可。

## 同时测试全部漏片

令 $A\subset B_a$ 为任意可测集，取 $X_A=\int_A X(r,x)\,d^2x$。由 (3) 在一个变量上积分，利用 $d>1$，有
$$
                 \|X_A\Omega\|+\|X_A^*\Omega\|
                                    \le C r\sqrt{|A|}.              \tag{4}
$$
现在取 $A=A_r$，则 $h$ 与 $X_A$ 对易，$u^* X_Au=\overline{\chi(g)}X_A$。此外 $Y$ 与这些局部算子全对易。故
$$
 \begin{aligned}
   |1-\chi(g)|\,c_1 r^d |A|
    &\le |\omega(Y h^* X_A h)-\omega(Y u^* X_A u)|\\
    &\le\|Y\|\,\|(h-u)\Omega\|\,
                       \big(\|X_A\Omega\|+\|X_A^*\Omega\|\big).
 \end{aligned}
$$
确实先在左槽换 $h^*$，右槽用 $X_Ah=h X_A$。再在右槽换 $h$，左槽用 $X_A^* u=\chi(g)u X_A^*$。由 (4) 即得 (1)。

若有一列有限片 $U_j$ 在某 $r_j\downarrow0$ 时仍满足 $|A_{r_j}|\ge c'>0$，则对这列逼近得到 $o(r_j^{d-1})$ 的真空二阶误差便足以排除该荷。已有[稀网的全局恢复](../operator/mesh.md#整面与结论)及[各开区的条件恢复](../clock/scatter.md#结论)都没有在本相位上给出这一幂。
