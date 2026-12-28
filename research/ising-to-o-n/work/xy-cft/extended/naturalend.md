# 真空环根积的一端可换成自然正锥单位向量

**伸缩不动磁聚点上的研究推导，待复核。** 用 $0<\rho<1$，$a=-\log\rho$。[完整环](../clock/rate.md#观察和结论)的 $n$ 层扩张表记为 $A_n=(C_n,t)$，相应的[单元转移](../clock/word.md#有限字母的转移)及整段转移在物理零荷空间上分别记为 $T_{0,1},T_{0,n}$。它们给真空律 $p_n(F)=\langle\Omega,T_{0,n}(F)\Omega\rangle$。记 $\tau_\chi$ 为全体相位同时加 $\chi$，$\tau_\chi p_n$ 表像测度。把两份有限正测度的几何平均写成 $\sqrt{\lambda\lambda'}$，特别
$$
                 H_{\chi,n}=\sqrt{p_n\,\tau_\chi p_n}.
$$

## 自然锥上的作用

用单位盘代数 $M_1$ 的真空自然正锥，取其在物理零荷 $\mathcal K_0$ 内的部分
$$
       \mathscr N=\overline{\{x_1(X): X\in M_1,\ X\ge0,\
                          X\text{ 的荷为零}\}},
                \qquad x_b(X)=L_{1/b}\Delta_b^{1/4}X\Omega .
$$
这里 $X\ge0$ 指自伴正算子，和[保正制备的锥](../oddgain/contraction.md#盘模坐标上的锥)的构造不同。由 Tomita 自然锥定理它在 $\mathcal K_0$ 自对偶。确实群保持真空和盘代数，故保持自然锥，群平均为保锥投影，投影后即得上式的闭包和自对偶性。也可用[盘的真空图在磁空间上的约化](../fixed/inversion.md#磁层与完整模共轭)。

对任意 $0\le F\le1$ 的扩张表读数，$T_{0,n}(F)$ 及其伴随均保持 $\mathscr N$。因为 $F$ 是正乘子，与内盘中一切**零荷** $X$ 交换。对带相位的 $F$，正是[交换式](../clock/word.md#有限字母的转移)中平移为零的情形。因此 $X\ge0$ 时 $FX\ge0$，且
$$
                T_{0,n}(F)x_{\rho^n}(X)=x_1(FX)\in\mathscr N .
$$
取闭包及自对偶即可。特别任意 $\xi,\zeta\in\mathscr N$ 给正测度
$$
           \gamma_{\xi,\zeta;n}(F)
                     =\langle \xi,T_{0,n}(F)\zeta\rangle .
$$
质量至多 $\|\xi\|\|\zeta\|$。可数可加性由[完整表上的连续性](../clock/rate.md#概率律和两侧的相容性)或先在有界制备上、再经一致算子范数界传递。$A_n$ 中的各恒等式可按真空几乎处处使用。确实对真空零投影 $F$，从总质量 $\gamma_{\Omega,\Omega;n}(F)=0$ 得到对 $0\le X,Y\le 1$ 的两端亦零，因 $0\le_{\mathscr N} x_1(X),x_1(Y)\le_{\mathscr N}\Omega$；再由张成稠密即可。

## 更换一个端点

以 $M_{\chi,n}(F)$ 记把 $\sqrt{p_n\tau_\chi p_n}$ 中的四个端点任意一枚换成 $\mathscr N$ 中范数至多一的向量以后，非负测试 $F$ 积分的上确界。含两份测度中任意一份、内外任意一端。特别 $H_{\chi,n}(F)\le M_{\chi,n}(F)$，$M_{\chi,n}(1)\le1$。以下两端各去一层后，若 $F$ 仍可读，使用同一字母指相应短表上的函数。

对任意 $\epsilon>0$ 有固定 $L_\epsilon$ 使
$$
       \boxed{\qquad
       M_{\chi,n}(F)\le L_\epsilon H_{\chi,n-2}(F)
                              +\epsilon M_{\chi,n-2}(F)
        \qquad (n>2).
             \qquad}                                              \tag{1}
$$
先把两份测度都投到短表，由给定短表的 Cauchy，根积积分只会增加。相位平移与投影交换。此时待换端点 $\xi$ 已成为 $\rho^{D_{\rm p}}\xi$，其余均仍为 $\Omega$。因[热步紧](../copy/purity.md#结论)，这些向量在 $\mathscr N$ 中有紧闭包。按自然锥定义取有限逼近，每根误差范数至多 $\epsilon^2$，各逼近形如 $x_1(X)$，$0\le X\le L_\epsilon^2\,1$。误差在自然锥实空间，取其正部，即到锥的正交投影，范数不增，故有
$$
              \rho^{D_{\rm p}}\xi
                  \le_{\mathscr N} L_\epsilon^2\Omega+\epsilon^2 u,
          \qquad u\in\mathscr N,\quad \|u\|\le1 .
$$
由保锥性将不等式传到正测度，再用根号次可加性得 (1)。

特别设 $d=d_\chi$，有
$$
        e^{and} M_{\chi,n}(1)
          \le C\left(1+\max_{1\le j\le n}e^{ajd}H_{\chi,j}(1)\right).
                                                                    \tag{2}
$$
只须在 (1) 取 $\epsilon e^{2ad}\le1/2$ 并迭代。也可逐次把四个端点中任意多个换成锥中单位向量，按数目归纳，每步只换一枚，得到 (2) 同形上盖。这个推论暂不需要根积率有固定常数误差。
