# 宽纪录上的整盒磁报告

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取原温度周期热力学极限。假设 W，取 $3/2<\rho<2$ 的二荷纪录。用[同协方差熵](entropy.md)的 $U,A,Y_t$，$P_t=\mathcal L(Y_t)$，$Q_t=\mathcal N(0,I+tA)$，$U$ 包含固定倍数盒内全部实轴，$U_i=\sqrt{2/(R^3 g_R)}\,s_i$。则对每个 $T<\infty$，
$$
          \boxed{\quad
            \sup_{0\le t\le T}\|P_t-Q_t\|_{\rm TV}\to0 .
               \quad}                                              \tag{1}
$$
即使 $\operatorname{tr} A^2\to\infty$ 也成立。两个输入是全部固定有限分量的[固定阶多项式比较 (2)](../fock/cumulant.md#结论)，以及[反射薄层](../fock/layer.md#hermite-展开与熵)接[同协方差熵的回填](entropy.md#把间隔填回)。

## 从较强一次的报告降下来

沿用[整盒报告的截断](../replica/noise.md#从定阶张量到总变差)，明确所用范数。取 $S=T+1$，对任一 $|\phi|\le1$ 置
$$
        F(y)=\mathbb E_Z
              \phi(\sqrt{T/S}\,y+\sqrt{1-T/S}\,Z)
$$
并在 $Q_S$ 下取次数至多 $m$ 的 Hermite 正交投影 $J$。在 $A$ 的特征基中分别白化 $Q_S,Q_T$，对应坐标的相关系数平方为
$$
              \frac{T(1+S\lambda)}{S(1+T\lambda)}\le q^2<1 ,
$$
因为 $\|A\|_{\rm op}$ 一致有界。故 $\|J\|_{2,Q_S}\le1$，$\|F-J\|_{2,Q_S}\le q^{m+1}$。高斯固定阶超收缩给 $\|J^2\|_{2,Q_S}\le3^m$。

由固定阶比较，$\mathbb E_{P_S}J^2\le1+o_m(1)$，且两律下 $J$ 的均值差为 $o_m(1)$。给任意事件 $E$，二点分割的熵界给
$$
    P_S(E)\log(1/Q_S(E))
          \le D_{\rm KL}(P_S\|Q_S)+\log 2\le C_S .
$$
因此 $|F-J|$ 超过任一固定正数的 $P_S$ 概率，在先送 $R$ 再送 $m$ 后趋零。其二阶界给出一阶误差也趋零，以上对 $\phi$ 一致。两种先验下都从 $S$ 降到 $T$ 即得 (1) 在 $T$ 处成立，再降一次即可。此处只需要熵有界，不要求对数似然有高阶矩。

## 额外的磁读数

设 $\mathcal F$ 为任一确定性线性报告 $BU+Z_1$，$B^\top B\preceq TI$。记 $\mathbb E_{\rm G}[\cdot\mid\mathcal F]$ 为把先验换成 $\mathcal N(0,A)$ 后在同一记录处作高斯回归。对任意固定 $k$、$\|a_i\|_2\le1$ 的确定实向量，置 $F=\prod_{j=1}^k a_j^\top U$。有
$$
        \boxed{\quad
          \mathbb E\big|
          \mathbb E[F\mid\mathcal F]
                    -\mathbb E_{\rm G}[F\mid\mathcal F]\big|
                                      \longrightarrow0 .
              \quad}                                                \tag{2}
$$
收敛对上述测试和方案一致，也允许绝对值取任意固定正次幂。

另给一份独立噪声的报告 $W=U+Z_2$。两份合在一起的精度至多为 $(T+1)I$，故用同一个模拟核从 $Y_{T+1}$ 得到，在两个先验下的联合总变差趋零。用标准高斯 Hermite 张量 $H_k$，令
$$
                 J=\langle a_1\otimes\cdots\otimes a_k,H_k(W)\rangle .
$$
在两种先验下都有 $\mathbb E[J\mid\mathcal F]=\mathbb E[F\mid\mathcal F]$。$J$ 是 $k$ 个线性读数的多项式，系数一致有界。高斯回归量也是固定个数线性读数的多项式，均值的线性算子为
$A B^\top(I+B A B^\top)^{-1}$，协方差至多 $A$。因此两者在两种律下都有任意固定阶矩界，真实律可直接对每个线性读数使用固定阶多项式比较。将 $J-\mathbb E_{\rm G}[F\mid\mathcal F]$ 乘 (2) 中差的符号，在匹配高斯下均值为零，在真报告下的均值即为左边。截断及总变差给出 (2)，再插值即可。

特别允许对 $Y_t$ 的坐标用固定有界非负 $v$ 改成各点精度 $t v(i/R)$，以任意固定光滑体积磁窗作附加磁读数。对与报告区域有固定比例真面间隙的点端，亦可先用[真面反射逼近](../blocktilt/soft.md#只用磁预测的方向取限)换为一个固定小窗，再让窗径趋零。此步只使用跨面二点的连续性。高斯回归算子在大盒中可按算子范数传递，因为固定间距以外的核局部一致收敛，距离小于 $\delta$ 的部分行和在格距上极限为 $O(\delta^{3-\rho})$，无需 Hilbert–Schmidt 范数收敛。
