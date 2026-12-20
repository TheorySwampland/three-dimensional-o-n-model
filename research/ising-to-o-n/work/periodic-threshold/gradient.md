# 从带噪自旋差读出弱场不稳定性

取三维最近邻单位球面，$N\ge3$。在偶周期立方体 $\Lambda_L$ 上，$\nabla$ 把向量值自旋送到沿三个正坐标方向的有向邻差，$\nabla^*$ 用普通计数内积取伴随。一条无向边只出现一次。记 $\chi_L$ 为零场点积磁化率。以下为研究推导。

## 结论

固定 $\alpha>0$，假设 $m_*(\alpha)=0$ 且周期极限的零场二点不可和。例如可以取 $\alpha=\beta_*$。则
$$
                 \chi_L(\alpha)/L^{1/3}\longrightarrow\infty .       \tag{1}
$$
对每个充分小的 $t>0$，取 $L$ 为不小于 $t^{-9}$ 的最小偶数。存在两组实向量值边函数 $y,f$，使
$$
 \boxed{\qquad
 \|y\|_\infty\le C\sqrt{\log(1/t)},\qquad \|f\|_2=1,\qquad
 \operatorname{Var}_{L,\alpha+t,\sqrt t\,\nabla^*y}
                   \langle f,\nabla s\rangle >\frac1{2t}.
 \qquad}                                                          \tag{2}
$$
下标的最后一项是实向量外场，相应指数为 $\sqrt t\,\langle y,\nabla s\rangle$。外场均值为零，逐点模长一致趋于零。作为比较，同一环面与同一逆温度的零场方差至多 $1/(\alpha+t)$，由[周期高斯支配](../continuity/endpoint.md#周期盒的穿越)得到。这里不要求外场共轴。

特别地，若两阈值分开，上述不稳定性也发生在一个完全无自发磁化的正紧温区内部。排除这一情形只需在每个这样的区间，固定任意内点 $\alpha$，找到一列 $t\downarrow0$ 使所有 (2) 中的方差都不超过 $1/(2t)$。事实上只需控制下文一份记录律的 Poincaré 常数，或者仅控制一个对原始自旋差做三次运算的统计量。这里尚未取得这些上界。

## 一　周期磁化率的有限尺度下界

令 $P_{\alpha,L}(h)$ 为均匀场作用下每点压强增量。由零场次高斯估计与[表面积阶误差](../os/vector/trade.md#压强的方向导数)，
$$
       P_\alpha(h)\le P_{\alpha,L}(h)+C/L
                    \le \frac{h^2}{2N}\chi_L(\alpha)+C/L .
$$
取 $h=L^{-2/3}$，用[正场下界 (2)](field.md#不可和时的积分下界)得 (1)。这里只用一个固定温度，在温度和体积同时变化时不能直接套用该发散速度。

## 二　自旋差的三次读数

在逆温度 $\alpha$ 的零场环面写 $S=\sum_i s_i$、$g_{ij}=\langle s_i\cdot s_j\rangle$、$\chi=\chi_L(\alpha)$。沿第一轴取固定正整数 $l$，令 $j=i+l e_1,\ k=i+2l e_1$。考虑
$$
      T_i=(s_k-s_i)|s_j-s_i|^2 .
$$
取 $l$ 充分大后固定，则对充分大 $L$，
$$
            \langle T_i\cdot S\rangle\ge c_N\chi .                  \tag{3}
$$
因此该读数只用长度 $2l$ 的一段自旋差，求和后仍检测到零动量的发散。一次自旋差求和则恒为零。

给出证明。以 $G=g/N$、$W_{ij|uv}=\langle X_iX_jY_uY_v\rangle$ 用两个正交分量，记一个指标为 $\Sigma$ 表示在该槽全图求和。四标签配对给
$$
 \langle(s_i\cdot s_j)(s_i\cdot S)\rangle
     =\chi/N + (N-1)(N+2) W_{ij|i\Sigma}\ge\chi/N.
$$
确实 $W_{ii|j\Sigma}$ 的系数为 $N$，$W_{ij|i\Sigma}$ 的系数为 $N(N+1)$，而 $N W_{ii|j\Sigma}+2 W_{ij|i\Sigma}=\chi/N$ 来自 $|s_i|^2=1$。另一方面
$$
 \langle(s_i\cdot s_j)(s_k\cdot S)\rangle
       = N^2 W_{ij|k\Sigma}
                +N(W_{ik|j\Sigma}+W_{i\Sigma|jk})
       \le C_N\chi\max(g_{ij},g_{ik},g_{jk}).
$$
这里对[四腿估计 (2)](../continuity/cut.md#两个交叉配对)用 $(\sqrt a+\sqrt b)^2\le2(a+b)$ 后逐项求和。由零场平移不变态混合与偶周期局部收敛，先取 $l$ 足够大再取 $L$ 大，最后一项至多 $\chi/(2N)$。展开 $|s_j-s_i|^2=2-2s_i\cdot s_j$，利用 $\langle(s_k-s_i)\cdot S\rangle=0$ 即得 (3)。

## 三　梯度观测的方差比

在该零场图上另取每边每分量独立的标准实高斯 $\xi$。记
$$
 Y=\xi+\sqrt t\,\nabla s,\qquad 0<t\le1 .
$$
此处 $Y$ 是整套记录。令 $U_i$ 为从 $i$ 到 $k$ 的 $2l$ 条记录之和，$V_i$ 为其中前 $l$ 条之和。取第一个坐标，定义
$$
   F(Y)=\sum_i
       \left[ U_i|V_i|^2-Nl U_i-2l V_i\right]_1.
$$
给定自旋后，$U_i,V_i$ 的噪声部分每分量的交叉协方差为 $l$，故 $\mathbb E(F\mid s)=t^{3/2}\sum_i T_i^1$。由 (3) 及内部对称性，$F$ 与 $S^1$ 的协方差至少为 $c t^{3/2}|\Lambda_L|\chi$，而 $\operatorname{Var}(S^1)=|\Lambda_L|\chi/N$。于是
$$
     \operatorname{Var}F\ge c t^3 |\Lambda_L|\chi,\qquad
     \mathbb E|\nabla_Y F|^2\le C|\Lambda_L| .                       \tag{4}
$$
后式因为每个记录仅进入至多 $2l$ 个三次多项式，噪声平移有界，各固定阶矩一致有界。常数可依赖已固定的 $l$。

这一发散并非线性记录上的方差发散。对任意边函数 $w$，周期高斯支配给
$$
      \log\mathbb E e^{\langle w,Y\rangle}
       \le \tfrac12(1+t/\alpha)\|w\|_2^2 .
$$
因为 $\nabla(\nabla^*\nabla)^{-1}\nabla^*$ 在去掉零频后是正交投影。

将 $Y$ 限制在各实坐标绝对值不超过 $C_0\sqrt{\log L}$ 的闭立方体 $\mathcal B_L$ 内，再归一化，(4) 的下界至多损失一个固定因子。事实上取 $C_0$ 足够大，补事件概率小于 $L^{-30}$，用高斯尾及并集界即可。$F$ 的四次矩至多 $C|\Lambda_L|^4$，在补事件上的二次矩贡献因而为 $o(1)$。原律及截断律均在 $Y\mapsto-Y$ 下不变，$F$ 的均值都是零。上界由除以截断事件概率得到。这里对所选 $t,L$ 使用 (1)，故 $t^3\chi\to\infty$。

## 四　后验的曲率

$Y$ 的密度正比于
$$
 e^{-|y|^2/2} Z_{L,\alpha+t}(\sqrt t\,\nabla^* y).
$$
确实展开高斯平移时的 $-t\|\nabla s\|^2/2$ 正好将每条边的耦合增加 $t$，另有常数。令 $V(y)$ 为该密度的负对数，则
$$
 f^{\mathsf T} \nabla^2 V(y) f
   = \|f\|_2^2-t\operatorname{Var}_{L,\alpha+t,\sqrt t\,\nabla^* y}
                                    \langle f,\nabla s\rangle .
$$
若 (2) 的方差不等式对 $\mathcal B_L$ 内一切 $y$ 及单位 $f$ 都不成立，则截断密度满足 $\nabla^2 V\ge I/2$，故其 Poincaré 常数至多二。这与截断后的 (4) 矛盾。

为完整起见，在立方体上用如下证明。取算子 $\mathcal A=\Delta-\nabla V\cdot\nabla$ 的首个非常数 Neumann 特征函数 $u$，特征值记为 $-\lambda$。在本固定维数的紧立方体上密度有正上下界，取均值为零、方差为一的 Dirichlet 积分极小者即得，使用 $H^1$ 到 $L^2$ 的紧嵌入。因 $\Delta u=\nabla V\cdot\nabla u-\lambda u$ 在 $L^2$，按长方体的余弦基展开可知 $u\in H^2$，且其有限余弦展开在 $H^2$ 收敛。对有限展开分部积分有
$$
 \int (\mathcal A u)^2 e^{-V}=
 \int [\|\nabla^2 u\|_{\rm F}^2+
       (\nabla u)^{\mathsf T}\nabla^2 V\,\nabla u]e^{-V}.
$$
平面边界上 $\partial_n u=0$ 且 $\partial_n|\nabla u|^2=0$，故边界项都消失。取极限，得 $\lambda^2\ge\lambda/2$，即所需结论。由 $L\asymp t^{-9}$，截断边界正具有 (2) 的量级。
