# 第一行之外的精确整数极限

**研究推导，待复核。** 用[颜色分解 (1)](shape.md#两份杨图)的记号及假设，取 $N=3,4$，$\tau=\eta^2$。给定 $n,m,\lambda$，记
$$
      b=n-\lambda_1,\qquad c=m-b .
$$
两者非负，$b$ 必为偶数。记 $l_j$ 为协方差的第 $j$ 个极限特征值，用 $B_k$ 表示概率母函数为
$$
     \mathbb E z^{B_k}=\prod_{j\ge2}
       \left(\frac{1-l_j^2}{1-z^2 l_j^2}\right)^{k/2}
$$
的非负整数。以下 $B_1,B_{N-1}$ 独立。

**定理。** 对所有固定非负整数 $b_0,c_0$ 及有界连续 $f$，
$$
 \boxed{\quad
 \lim_R\int f(\tau n)\mathbf1_{\{b=b_0,\ c=c_0\}}\,d\zeta_R
     =\mu_*(f(S))\,\Pr(B_{N-1}=b_0)\Pr(B_1=c_0).
 \quad}                                                            \tag{1}
$$
所以上批[有限空间次数](../trace/occupation.md#正次数测度)中的 $B_N$ 被拆成了横向和纵向两项。结合[行长的两个尺度](shape.md#行长的两个尺度)，在 $b=0$ 即颜色完全对称的扇区，总极限质量为
$$
               \mu_*(1)\prod_{j\ge2}(1-l_j^2)^{(N-1)/2}.
$$
额外质量没有任何一部分能落在 $b$ 有限的扇区。

## 固定后槽数并标出跨槽换位

固定 $m=b_0+c_0$，令 $a=n-m$。对 $0\le h\le m$，在 $S_a$ 固定的向量空间上用
$$
        \tau^h e_h(J_{a+1},\ldots,J_{a+m}),
$$
其中 $e_h$ 为基本对称式，$J$ 如[前页](shape.md#两份杨图)。头 $a$ 个标号占据第一行前 $a$ 格，此后恰有 $c$ 个格子仍在第一行，内容为 $a+O_m(1)$，其余格子的内容为 $O_m(1)$。所以上式在 $\lambda$ 型上的读数为
$$
       (\tau a)^h\binom{c}{h}
             +O_m\big(\tau(1+\tau a)^{h-1}\big)\qquad(h\ge1).
$$
另一面，展开算子只保留 $h$ 个不同后槽各与一个不同前槽交换的部分。抛弃的项数为 $O_m((1+a)^{h-1})$，因此乘 $\tau^h$ 后算子范数误差有同一上界。$h=0$ 恰为恒等。所有误差对 (1) 的总积分均趋零，由 $\tau n$ 的小指数矩即可。

令
$$
    L_R=\sum_i (PY)_i(PY')_i^{\mathsf T},\quad
    C_R={V'_R}^{\mathsf T} L_R V_R,\quad z_R=e^{-s\tau},\quad s\ge0.
$$
把上述两次计算放入相同的二次型，按 $a$ 求和，得到
$$
 \int_{\{m\}} e^{-s\tau a}(\tau a)^h\binom{c}{h}\,d\zeta_R
   =\frac{(\eta/D)^N z_R^h}{h!(m-h)!}
      \mathbb E\left[e^{z_R U} C_R^h(\operatorname{tr} L_R)^{m-h}\right]+o(1).
                                                                    \tag{2}
$$
确实可选后槽有 $\binom mh$ 种，前槽指派有 $a^{\underline h}$ 种。一个换位收缩为
$\tau\operatorname{tr}(M{M'}^{\mathsf T} L_R)=C_R$。未标记槽的收缩分别为 $U$ 与 $\operatorname{tr}L_R$。该计算可直接对全部 $a$ 求和，奇数总阶的张量恒为零。

## 在秩一耦合下传递多项式

在 $e^U$ 归一化律下有
$$
 (V_R,V'_R,L_R)\Rightarrow
 \left(u,u,\mathcal L_0=\sum_{j\ge2}l_j G_j {G'_j}^{\mathsf T}\right).
$$
$u$ 按 $\mu_*$ 的归一化向量律抽取，独立于所有独立标准高斯向量 $G_j,G'_j$。这里用[实场逼近 (8)](../../../dimer-hit/transverse.md#余模式的实场逼近)的逐分量版本。具体地，在辅助实场下每一对分量的投影内积都可作同一空间分块近似。投影均值的二范数为 $o(1)$，投影协方差在 Frobenius 范数下逼近 $PKP$。因两层独立，舍去的两层中心化内积二阶矩至多为两个被舍弃协方差的 Frobenius 范数之积。由平方尾的分块逼近，此误差在先扩大窗再细分时趋零。保留的有限个分块读数联合趋于匹配协方差的高斯。对高斯对照用相同近似，再沿谱基展开，得所示矩阵级数。辅助场积分中的差模式权极限只依赖主模涨落，故不改变余模式的律。

说明 (2) 所需的一致可积性。任意颜色矩阵 $\|A\|_{\rm op}\le1$ 有
$$
     \mathbb E e^{U+\langle A,L_R\rangle}\le\mathbb E e^W,
$$
因为两层之间的算子为 $vv^{\mathsf T}\otimes I+P\otimes A$，逐阶取算子范数即可。所以 $e^U$ 律下 $L_R$ 有一致小指数矩。再取 $f=|V_R|^{2q}$，对两层同矩展开用 Cauchy 得
$$
   (\mathbb E e^U f)^2\le
            (\mathbb E e^W)(\mathbb E e^W f f'),
$$
其中 $f'$ 在第二层取值。由[磁化插入](../planes/pressure.md#只需余迹在极点尺度下消失)和两配分函数比有界，$V_R,V'_R$ 在 $e^U$ 律下有任意固定阶一致矩界。最后 $e^{(z_R-1)U}$ 在此律下的二阶矩至多一，由 $2z_R-1\in[0,1]$ 及非负展开得到。故 (2) 的右边可以传到联合极限。

## 识别两个整数

给定 $u$，沿其方向取 $\mathcal L_0$ 的对角元 $A$，其余对角元之和记为 $B$。二者独立且联合律不依赖 $u$。记 $D_\infty=\lim D$。因 $\eta^N\mathbb E e^U\to\mu_*(1)$，(2) 右边的极限为
$$
 \mu_*(e^{-sS}S^h)\,
       D_\infty^{-N}\frac{\mathbb E[A^h(A+B)^{m-h}]}{h!(m-h)!}.
$$
第二个因子是 $\mathbb E\big[\binom{B_1}h\mathbf1_{\{B_1+B_{N-1}=m\}}\big]$。确实
$D_\infty^{-N}\mathbb E e^{z A+w B}$ 正是这两个整数的联合概率母函数，比较 $z^j w^{m-j}$ 的系数再乘 $\binom jh$ 求和即可。

由 Laplace 变换唯一性，可识别每个 $h$ 时乘过 $S^h$ 的极限测度。极限在 $S=0$ 无质量，可去掉 $S^h$。对 $0\le h\le m$ 作二项反演，且 $\tau a$ 与 $\tau n$ 只差 $\tau m\to0$，即得 (1)。这个结论精确识别有限部分，仍然允许 $b$ 正比于 $n$ 的另一部分。
