# 至少一个分量在临界窗口外时的精确双层压力

**研究推导，待复核。** 仍取[极点稿](../planes/pressure.md#假设与尺度)的三维假设，$N=3,4$，二点满足平方尾，单层磁窗四阶亏损 $d\to0$，取剖面 $F$ 收敛的子列。原有[投影定理](../../../dimer-hit/projected.md#记号与结论)允许一轴或两轴临界、其余分量完全不耦合。本页特别包括 $N=4$ 时**三轴临界**，且允许剩余轴以任意比窗口更慢的速度逼近同一极点。

## 结论

写 $\tau=\eta^2=\sqrt d$。取 $1\le p<N$，令 $A$ 为颜色上的对角矩阵，首 $p$ 个对角元为一，余下为 $0\le t_i<1$，允许随窗口改变。要求
$$
        \min_{i>p}(1-t_i)/\tau\longrightarrow\infty .               \tag{1}
$$
记
$$
 \begin{gathered}
     W_A=\sum_j Y_j^{\mathsf T}A Y'_j,\qquad U_A=M^{\mathsf T}AM',\\
     D_R(t)=\prod_{j\ge2}(1-t^2\ell_{j,R}^2)^{-1/2},\qquad
     D_R(1)=D,\qquad
     c_R=\frac{\eta^p}{D^p}\prod_{i>p}
                           \frac{\sqrt{1-t_i^2}}{D_R(t_i)} .
 \end{gathered}
$$
有一个固定 $s_0>0$，对任意固定 $s<s_0$ 及 $q=1+s\tau$，
$$
 \boxed{\quad
   c_R\,\mathbb E e^{q W_A}
     \longrightarrow
    (2\pi)^{-p/2}\int_{\mathbb R^p} e^{s|u|^2} F(|u|^2)\,du .
 \quad}                                                            \tag{2}
$$
对 $q=1$ 的归一化律，还有
$$
  (\eta M,\eta M',T_R)\Rightarrow (\widetilde u,\widetilde u,
             \widetilde u\widetilde u^{\mathsf T}),\qquad
  \tau\mathbb E_{W_A}(W_A-U_A)\to0 ,                                \tag{3}
$$
其中 $T_R=\tau\sum_jY_j{Y'_j}^{\mathsf T}$，$\widetilde u=(u,0)$，$u$ 按 (2) 中 $s=0$ 的归一化密度抽取。推导不需要留空一轴的 Ward 不等式。关键是 (1) 对有两条宏观长行的颜色类型施加了额外衰减。

## 单一颜色类型的权重

令 $\lambda$ 是 $n$ 格偶行图，$\lambda_{N+1}=0$。对颜色槽上 $A^{\otimes n}$ 的二次型，限制在配对张量张成的空间，按[配对矩阵](paint.md#配对矩阵)的分解，每一类型乘一个标量 $g_\lambda(A)$，因为算子与置换可交换且压缩后的表示无重数。有公式
$$
       g_\lambda(A)=\int_{O(N)}
       \prod_{j=1}^N
       \det\big[(O^{\mathsf T}A^2O)_{[j]}\big]^{(\lambda_j-\lambda_{j+1})/2}
                        \,dO .                                     \tag{4}
$$
下标取左上主块，$dO$ 为 Haar 概率，零次幂为一。这是实对称锥的球多项式积分，参见 [Rösler–Voit，§2](https://math.uni-paderborn.de/fileadmin-eim/mathematik/AG_Harmonische_Analysis/Publications_Roesler/Roesler_Voit_JOLT.pdf#page=4)。下面说明这里的归一化。

按 $\lambda$ 的格子排列槽。第 $i$ 行全填 $e_i$，逐列反对称化，所得张量为 $w$。由 Young 对称子定理它属于 $\lambda$ 型，因为先作行对称只会乘常数。把每行相邻格子成对，得到配对张量 $v_0$，等高的两列恰一组。则
$$
    \langle w,X^{\otimes n}v_0\rangle
       = C_\lambda\prod_j
          \det[(XX^{\mathsf T})_{[j]}]^{(\lambda_j-\lambda_{j+1})/2}
$$
由每对等高列的行列式展开得出，$C_\lambda>0$ 是 $X=I$ 时的值。对 $w$ 作整体正交平均得 $\bar w$，它在配对空间中。这也可逐列积分 Haar 正交标架的列向量看出，给定此前各列，下一列的偶矩按余空间投影配对，展开投影再从末列倒推即可。$\bar w$ 仍为 $\lambda$ 型，且 $\langle \bar w,v_0\rangle=C_\lambda$。对 $X=O^{\mathsf T}A$ 积分，左边为 $\langle\bar w,A^{\otimes n}v_0\rangle=C_\lambda g_\lambda(A)$，即得 (4)。

写 $\delta_i=1-t_i^2$（$i>p$），$\delta=\max_{i>p}\delta_i$。对 $n\ge1$，
$$
   0\le g_\lambda(A)\le C_N
        \prod_{i>p}(1+n\delta_i)^{-1/2}
                           (1+\lambda_2\delta)^{-1/2}.              \tag{5}
$$
确实令 $D_0=I-A^2$，$u_j$ 为 Haar 标架的第 $j$ 列。由 $\det(I-H)\le e^{-\operatorname{tr}H}$ 对 $0\preceq H\preceq I$，(4) 的被积函数至多
$$
        \exp\left(-\tfrac12\sum_j\lambda_j u_j^{\mathsf T}D_0 u_j\right).
$$
首列因子以 $\lambda_1\ge n/N$ 代入，即使只用半个指数，其期望也至多常数乘 (5) 中的连乘。为证此事，把首列写为标准高斯向量除以长度，并限制长度不超过 $2\sqrt N$，该事件与方向独立且有固定正概率。用长度上界代入后去掉限制，分别作一维高斯积分即可。取 $i_*$ 使 $\delta_{i_*}=\delta$。若首列在此轴的分量平方超过 $1/2$，余下半个指数就给 $e^{-n\delta/(8N)}$。否则条件于首列，第二列在余空间均匀，此轴向余空间的投影平方长至少 $1/2$。相同的高斯界给第二列因子的条件期望至多 $C_N(1+\lambda_2\delta)^{-1/2}$。两种情况合起来证明 (5)。

## 非主空间次数紧

在[颜色谱测度 (1)](shape.md#两份杨图)中乘
$$
         \frac{c_R}{(\eta/D)^N}\ g_\lambda(A)
$$
得到新正测度 $\zeta_R^A$。其总质量是 $c_R\mathbb E e^{W_A}$，乘 $q^n z^m$ 后则是
$$
        c_R\mathbb E\exp\{q U_A+qz(W_A-U_A)\}.                     \tag{6}
$$
这是先作空间投影再作颜色压缩的精确计算，$G_{a,m}$ 每行仍属于配对空间。空图标量取一。

令 $h=N-p$。由 (5) 及 $D$ 一致有界，乘子对 $n\ge1$ 有上界
$$
           C(\tau n)^{-h/2}(1+\lambda_2\delta)^{-1/2}.             \tag{7}
$$
原测度在每个正偶数 $n$ 的质量至多 $C\tau^{N/2} n^{N/2-1}$，见[逐阶高斯上界](../trace/occupation.md#逐个总次数都有纯主模质量)。因此新测度在 $0<\tau n\le\epsilon$ 的质量至多 $C\epsilon^{p/2}$，空图质量 $c_R=o(1)$。在 $\tau n\ge1$，(7) 有界，故 $\tau n$ 仍有一致小指数矩。

取任意子列，再取到[两份杨图极限](shape.md#两份杨图)存在，且 $(m,\tau\lambda_2,\tau n)$ 在原测度下联合收敛，$m$ 用一点紧化。对任意正紧区间内的 $\tau n$，(7) 在 $\tau\lambda_2\ge\epsilon$ 时趋零，因为 $\delta/\tau\to\infty$。而在原极限下，$m=\infty$ 与 $\lim\tau\lambda_2=0$ 的交集为零测，见[行长的两个尺度](shape.md#行长的两个尺度)。所以在 $\tau\lambda_2\le\epsilon$ 部分用有界乘子、对闭集 $m\ge J$ 取上极限，再送 $J\to\infty$ 和 $\epsilon\downarrow0$，得到
$$
              \lim_{J\to\infty}\limsup_R\zeta_R^A(m>J)=0 .         \tag{8}
$$
这里 $\lambda_2$ 也能识别第一行之外的宏观质量，因为行数至多 $N$。由小指数矩，给新测度乘 $q^n$ 后 (8) 对每个 $s<s_0$ 仍成立，$s_0$ 取充分小。

## 先只耦合主方向

令 $t_i=1$（$i\le p$），沿再取子列假定 $t_i\to t_i^*$，$\ell_{j,R}\to l_j$ 有平方和收敛。定义
$$
   C_R^0=\eta^p\prod_{i>p}\sqrt{1-t_i^2},\qquad
   B_s=(2\pi)^{-p/2}\int e^{s|u|^2}F(|u|^2)\,du .
$$
则
$$
               C_R^0\,\mathbb E e^{qU_A}\longrightarrow B_s .      \tag{9}
$$
用高斯积分表示
$$
 e^{qU_A}=\pi^{-N/2}\int
 e^{-|x|^2+(\sqrt{q A}\,x)\cdot(M+M')
                   -q(M-M')^{\mathsf T}A(M-M')/4}\,dx .
$$
将头 $p$ 个积分变量换为 $u/\eta$，其余换为 $w_i/\sqrt{1-t_i}$。用实场 $\sqrt{q A}\,x$ 分别倾斜两层，记
$\psi(l)=l^2/2-\log\mathbb E e^{l M^1}$。两层场配分与原高斯密度合成的指数因子为
$$
 \exp\left\{s|u|^2-\sum_{i>p}\frac{1-q t_i}{1-t_i}w_i^2
                              -2\psi(|\sqrt{q A}\,x|)\right\}.
$$
由 (1)，比例一致趋一，且 $\eta\sqrt{q A}\,x\to\widetilde u$。所以因子趋于
$e^{s|u|^2-|w|^2}F(|u|^2)$。有固定可积上界，因大于 $T_*$ 的场长 $l$ 有 $\psi(l)\ge l^2/T_*^2$，$\eta T_*$ 有界，且 $s_0$ 可缩小。

在固定 $u\ne0,w$ 下用[大实场高斯逼近](../../../dimer-hit/transverse.md#余模式的实场逼近)。这里场长乘 $\eta$ 趋于严格正的有限数，零点剖面在更大的紧区间也有正底，故该文的估计可沿这些变化的场长使用。用整体旋转对齐场后，中心化主方向读数趋于两份独立标准高斯，且与余模式矩阵的极限独立，见[逐分量逼近](finite.md#在秩一耦合下传递多项式)。所以差模式因子的期望趋于 $\prod_i(1+t_i^*)^{-1/2}$。乘 $C_R^0$ 后换元的额外因子是 $\prod_{i>p}\sqrt{1+t_i}$，与非临界轴的因子相消。再对 $w$ 积分即得 (9)。

同一证明可插入有界连续测试。在 $e^{qU_A}$ 的归一化律下，$(\eta M,\eta M',T_R)$ 趋于 (3) 的向量与矩阵，其中 $u$ 用 $B_s$ 的归一化积分；此外
$$
       W_A-U_A\ \Rightarrow\
          \mathcal R_*=\sum_{j\ge2}l_j\sum_{i=1}^N t_i^* G_{ji}G'_{ji},
$$
极限与 $u$ 独立。这里 $G,G'$ 的条目均为独立标准高斯，余模式级数按均方收敛。

## 恢复所有空间方向

由 (6) 的一致总质量上界、(9) 及行列式有界，在 $e^{qU_A}$ 归一化律下，$e^{q(W_A-U_A)}$ 的一阶矩一致有界。因此对每个 $0<z<1$，$e^{qz(W_A-U_A)}$ 一致可积。由 (9)，(6) 趋于
$$
      B_s\,\frac{\mathbb E e^{z\mathcal R_*}}
                         {\prod_i D_\infty(t_i^*)},
     \qquad D_\infty(t)=\prod_{j\ge2}(1-t^2l_j^2)^{-1/2}.
$$
由 (8) 及 $q^n$ 加权后的同一结论，先取窗长极限再令 $z\uparrow1$ 与直接取 $z=1$ 给同一结果。事实上 $m\le J$ 上的差至多为总质量乘 $J(1-z)$，其余用紧性。因 $\mathbb E e^{\mathcal R_*}=\prod_i D_\infty(t_i^*)$，得 (2)，并由再取子列原理消去各附加收敛的选择。

在主方向律下，正随机变量 $e^{q(W_A-U_A)}$ 已有分布收敛，其均值由 (2)、(9) 也趋于极限均值，故一致可积。乘回该因子即得 (3) 的联合弱收敛。对最后的余迹结论，在 (6) 中取 $q=1$ 对 $z$ 在一处求导，归一化后所求等于新次数律的 $\tau m$ 均值。用 (8) 及 $\tau n$ 的指数矩即得零极限。

**边界。** 若各轴同时在 $O(\tau)$ 内，(7) 在两条宏观行上也只给常数级上界，(8) 便失去依据。因此 (2) 已涵盖任意慢的外侧逼近，但不能据连续性把最后一个分量拉入窗口。

## 窗内各轴可取不同偏移

(2) 中的 $q A$ 还可换成对角矩阵 $A'$，前 $p$ 轴系数为 $1+s_i\tau$，其余直接取 $t_i$。只要 $\max_{i\le p}s_i<s_0$，极限为
$$
      (2\pi)^{-p/2}\int_{\mathbb R^p}
                      \exp\Big(\sum_{i\le p}s_i u_i^2\Big)F(|u|^2)\,du .
$$
确实用 $q=1$ 的 (3)，只需证明 $\exp(\sum_{i\le p}s_i(T_R)_{ii})$ 一致可积。取 $b>1$ 使 $b\max(0,\max_{i\le p}s_i)<s_0$，则 $b$ 阶矩可由 (2) 与 $s=b\max(0,\max_{i\le p}s_i)$ 控制。因为还原配分后，竖边各轴系数最终非负且逐项不超过 $(1+s\tau)A$，按位置及颜色展开的每项都是单层矩的平方乘非负数。这个证明也允许偏移量有有限极限且最大极限严格小于 $s_0$。
