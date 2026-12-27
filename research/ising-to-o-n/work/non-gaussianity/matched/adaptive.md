# 匹配高斯回归与自适应报告

**研究推导，待复核。** 沿用[整盒磁报告](channel.md)的三维最近邻、偶周期磁化率端点、原温度周期热力学极限、W 和 $3/2<\rho<2$ 二荷纪录。对固定有限 $N\ge3$，假设所用分量数满足[同协方差对数似然 (1)](moment.md#同协方差对数似然的一切固定阶矩)，此时[总变差 (1)](channel.md#宽纪录上的整盒磁报告)的证明亦成立。由[真面给定的薄层](../fock/layer.md#结论)及回填，此条件在全部固定有限分量均成立。

## 在给定记录处重新中心化

写 $U,A$ 如前。允许[有限步自适应线性试验](../posterior/prediction.md#有限总精度)
$$
       Y_j=B_j U+Z_j,\qquad \tau=\sum_j B_j^\top B_j\preceq TI ,
$$
$T<\infty$ 固定，矩阵 $B_j$ 可由过去及独立种子选择，$Z_j$ 是独立新标准高斯。记全部记录为 $\mathcal F$。在同一份记录上按先验 $\mathcal N(0,A)$ 计算
$$
            H=(I+A\tau)^{-1}A,\qquad
            m=H\sum_j B_j^\top Y_j .
$$
这是高斯先验下的条件协方差和均值。定义
$$
      C_k(\mathcal F)=
        \mathbb E\left[{:}(U-m)^{\otimes k}{:}_H\mid\mathcal F\right],
$$
右侧用**真实后验**，冒号由 $e^{a^\top (U-m)-a^\top H a/2}$ 在零取导。则对所有固定 $k\ge1,\ p\ge1$，一致于这些试验，
$$
 \boxed{\qquad
      D_{\rm KL}(P_{\mathcal F}\|Q_{\mathcal F})\to0,\qquad
                  \mathbb E\|C_k(\mathcal F)\|_{\rm HS}^p\to0 .
               \qquad}                                             \tag{1}
$$
$P,Q$ 为真实和匹配高斯先验下的记录律。特别是均值、协方差分别在欧氏及 Hilbert–Schmidt 范数下恢复，三阶以上任意固定次条件累积量也在 Hilbert–Schmidt 范数下趋零。确实取条件生成函数对数后，除前二阶外只用 $(C_j)_{j\ge1}$ 的有限张量积。这里没有对任意阶**未经中心化**的条件矩张量作差，因 $\operatorname{tr} A^2$ 可以发散。

## 多读一份

在试验后另加 $W=U+Z'$，$Z'$ 为独立标准高斯。整份联合记录可由精度 $(T+1)I$ 下的报告按[同一个核](../posterior/prediction.md#一个强观测可以模拟整个试验)模拟。整盒的总变差趋零迫使对数密度比在真实律下依概率趋零，由固定阶矩界，熵亦趋零。故 (1) 首式由数据处理得到。对联合记录下的任何事件 $E$ 和实数 $x>0$，还有
$$
                  P(E)\le e^x Q(E)+C_{T,r} x^{-r}
$$
对每个固定 $r$ 成立，只需把同一事件拉回模拟以前的报告，在真实律下删去整盒对数密度比大于 $x$ 的部分。

令 $D$ 为 $\mathcal F$ 可测的对称 $k$ 张量，Hilbert–Schmidt 范数至多一。置
$$
                  J=\langle D,{:}(W-m)^{\otimes k}{:}_{I+H}\rangle .
$$
在 $Q$ 下给定 $\mathcal F$ 后，$W-m$ 仍为中心高斯，协方差 $I+H\preceq I+A$。故 $J$ 条件均值为零，条件二阶矩至多 $k!(1+\|A\|_{\rm op})^k$，从而有 $C_k e^{-c_k u^{2/k}}$ 的条件尾界。在上述移测度式取 $x=c_k u^{2/k}/2$，$r$ 任意大，则 $P$ 下 $J$ 有全部固定阶的一致矩界。

在 $P$ 下先对 $Z'$ 积分，再按真实后验求期望，就有 $\mathbb E[J\mid\mathcal F]=\langle D,C_k(\mathcal F)\rangle$。取 $D$ 为 $C_k$ 的单位方向，零处取零。联合总变差与上述尾界给出 $\mathbb E_P J\to0$，即 (1) 的一次矩。由 Jensen 和高阶界插值得全式。

这份结论与[可积纪录的后验](../replica/noise.md)在同一精度单位 $1/(R^3g_R)$ 上。若 $b_R/g_R\to0$，还不能将精度放大到 $1/(R^3 b_R)$。
