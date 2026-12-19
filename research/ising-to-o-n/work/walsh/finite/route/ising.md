# 双场公式在 Ising 中的匹配实现

有限图 Ising，$\sigma_x=\pm1$，边耦合 $J_{xy}\ge0$，作用量为 $\sum J_{xy}\sigma_x\sigma_y+\sum h_x\sigma_x$，先验为独立公平符号。令 $m_x(h)=\langle\sigma_x\rangle_h$，$L_h(x,y)=\operatorname{Cov}_h(\sigma_x,\sigma_y)$。本页从[圆自旋的匹配表示](../../../sector/matching.md)和[双场 Gram 恒等式](gram.md)得到一种辅助核 $K_h^*$。它在代数上具有 XY 横向核的若干性质，不是 Ising 自旋的第二分量。

## 取一般匹配图

令 $\rho_j=(j-1/2)\pi$，$c_j=\rho_j^{-2}$。由余弦的无穷乘积
$$
\cosh t=\prod_{j\ge1}(1+c_j t^2).
$$
在每个格点 $x$ 放置 $n$ 对克隆，每对有一条内边，权 $1/c_j$。每个原图边 $xy$ 连接 $x$ 和 $y$ 的每一对克隆顶点，包括同号的组合，每条权 $J_{xy}$。克隆顶点 $a$ 所在原格点记作 $x(a)$，若该点未被匹配则贡献 $h_{x(a)}$。记这个图为 $H_n$，其任意诱导子图的匹配权和为 $P_H(h)$。令
$$
C_n=\prod_{x\in V}\prod_{j\le n} c_j,\qquad Z_n(h)=C_n P_{H_n}(h).
$$
有
$$
Z_n(h)=\exp\left(\sum_{xy}J_{xy}\partial_{h_x}\partial_{h_y}\right)
\prod_x\prod_{j\le n}(1+c_j h_x^2).
$$
因各个未覆盖克隆的因子本来是不同变量的一次式，微分选择尚未使用的端点，指数阶乘消去选边顺序。$n\to\infty$ 时系数单调趋于原 Ising 配分函数 $Z(h)$ 的系数，后者由将微分作用于独立符号的生成函数直接得到。有限图上全部系数和在任意复紧集上可用取场模长后的非负和控制，故为局部一致收敛，包括各有限阶偏导数。

## 交替路径

固定场 $h,k$。对一条从克隆 $a$ 到克隆 $b$ 的定向简单路 $\gamma$，包括 $a=b$ 时的零长路，记 $w_\gamma$ 为边权积，$P_\gamma(h)=P_{H_n\setminus\gamma}(h)$，删去路上所有顶点。令
$$
\begin{aligned}
\widetilde A^{(n)}_{xy}(h,k)&=C_n^2\sum_{a\in x,b\in y}
\sum_{\gamma:a\to b,\ |\gamma|\text{ 奇}}w_\gamma P_\gamma(h)P_\gamma(k),\\
\widetilde B^{(n)}_{xy}(h,k)&=C_n^2\sum_{a\in x,b\in y}
\sum_{\gamma:a\to b,\ |\gamma|\text{ 偶}}w_\gamma P_\gamma(h)P_\gamma(k),
\end{aligned}
$$
路长按边数计，$a\in x$ 表示 $x(a)=x$。对固定 $x,y$ 这两个核在实场变量中均为 Gram 核，在 $x,y$ 间也对称。有完全的多项式恒等式
$$
\partial_{h_x} Z_n(h)Z_n(k)
=\sum_y\left(\widetilde A^{(n)}_{xy}(h,k) h_y
       +\widetilde B^{(n)}_{xy}(h,k) k_y\right).                 \tag{1}
$$
证明取两份匹配，在第一份选择一个位于 $x$ 的未覆盖点 $a$ 并移除它的外场因子。从 $a$ 先沿第二份边走，之后交替换色，直至没有下一条边。奇长路在第一份未覆盖点终止，偶长路在第二份未覆盖点终止。两个匹配都未覆盖 $a$ 时是零长路。在余图中两份匹配仍可独立选择，反向添路时各边颜色由其位置唯一决定。无需二分假设。

由于原图克隆总数偶，奇长路删去偶数点，偶长路删去奇数点。因此 $P_\gamma(-k)$ 相对于 $P_\gamma(k)$ 分别取正负号。交换两场后从 (1) 相减，令 $k=h+\varepsilon f$，比较一阶项，得
$$
\nabla^2\log Z_n(h)
=\frac{\widetilde A^{(n)}(h,h)-\widetilde B^{(n)}(h,h)}{Z_n(h)^2}
$$
于分母非零处成立。另一种看法是 (1) 除去分母后，两份的梯度之差恰是差核乘上场之差。

## 极限与实场传输

非归一化的每个核系数随 $n$ 不减，因为旧图的路和两份余匹配可保留，在所有新增克隆对上选两次内边，权恰被 $C_n^2$ 抵消。取常正场 $h=k=H\mathbf1$，(1) 以 $\partial_{h_x}Z_n(h) Z_n(h)/H$ 控制该行全部非负项。利用非负系数和任意大的 $H$ 得到两核的整函数极限。分别除以 $Z(h)Z(k)$ 后记 $A,B$，实场分母严格正。由有限阶 Gram 矩阵取极限，仍为 Gram 核。令
$$
Q^*(h,k)=A(h,k)+B(h,k),\qquad K_h^*=Q^*(h,h).
$$
对任意实场，
$$
\begin{aligned}
Q^*(h,k)(h+k)&=m(h)+m(k),\qquad K_h^* h=m(h),\\
Q^*(h,-h)&=A(h,h)-B(h,h)=L_h,\qquad K_0^*=L_0,\\
|L_h(x,y)|&\le K_h^*(x,y).
\end{aligned}
$$
这里 $Q^*$ 的归一化比 XY 的 $Q$ 小一倍。特别地
$$
[(K_k^*-K_h^*)(h-k)]_x=
\sum_y(h_y+k_y)\big[K_k^*(x,y)+K_h^*(x,y)-2Q^*(h,k)_{xy}\big].
$$
逐括号非负，故有与 XY 相同的逐行反单调性。核在实场中解析，通过差商极限也有 [Gram 页 (6)](gram.md#响应算子和导数)的 Fisher 信息下界。此处未声称 $K_h^*$ 随每个场强逐项单调。

对复场，极限恒等式先不除分母，取 $k=\overline h$。在所有实部严格正时，配分函数无零可直接由匹配递推给出。对任一非空诱导子图 $H$ 和其中一点 $a$，有
$$
\frac{P_H}{P_{H\setminus a}}
=h_{x(a)}+\sum_{b\sim a}w_{ab}\frac{P_{H\setminus\{a,b\}}}{P_{H\setminus a}}.
$$
以图大小归纳，右边各项是正实部的数或其正倍倒数，所以 $P_H$ 无零。由局部一致收敛及 Hurwitz 定理，$Z$ 同样无零，因为它在实正场非零。这里多变量结论也可通过连接任一给定复点与实正点的复直线得到。以下只用实部严格正的区间。若 $u$ 逐点严格正，$v\ge0$，在 $u+i\xi v$ 处按[复场推导](complex.md)作 Poisson 平均，得到
$$
u^{\mathsf T}K_{u+v}^* v=
\sum_{x,y} u_xu_y\,\operatorname{Var}_{\xi} W^*_{xy}(u+i\xi v),
$$
其中 $\langle W^*_{xy}(h),W^*_{xy}(k)\rangle=Q^*(h,\overline k)_{xy}$，$\xi$ 为标准 Cauchy 随机变量。这样的解析向量可直接取非归一化核的系数矩阵的 Gram 向量作幂级数，随后除以 $Z$。确实每个有限截断的系数矩阵半正定且非负，极限保持；在半径 $R$ 处各系数向量范数乘 $R^{|\alpha|}$ 之和由半径 $2R$ 处的对角和及 $\sum_\alpha4^{-|\alpha|}<\infty$ 控制。该式给的是辅助核的传输量，不将它等同于 Ising 的物理边界条件翻转代价。
