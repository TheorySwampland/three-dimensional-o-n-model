# 累积小场行列式的有限部

**研究推导，待复核。** 本页从[逐层树规范的精确式 (6)](../diagonal/tree.md#合并高斯消元)提取有限部。取末层格距 $d$ 充分小，$L=5^N$，细格距 $\epsilon=d/L$，细格体积 $V=(ML)^3$。$H_j(c)$ 为[一步压力](../diagonal/window.md#结论)中常量实标量 $c$、键角零时不含相互作用修正的第 $j$ 步 Hessian。记
$$
C_{N,M}=\frac{1}{2V}[c^2]\sum_{j=1}^N\log\det H_j(c),\qquad
G_*=\int_{[-\pi,\pi]^3}\frac{1}{4\sum_a\sin^2(k_a/2)}\frac{d^3 k}{(2\pi)^3}.
$$
则下列反项有限部存在，
$$
\boxed{\qquad
D(d)=\lim_{N\to\infty}L\left[\lim_{M\to\infty} C_{N,M}-(8\kappa+1)G_*\right].
\qquad} \tag{1}
$$
它只用经典格高斯量计算，保留了树规范中所有层的纵向相位。以下给出收敛积分表达。$d$ 依赖的是末层的配平选择，未要求 $D$ 与该选择无关。

## 粗格 Bloch 坐标

将粗胞看成长一，取 $\xi\in[-\pi,\pi]^3$。令
$$
q=\xi+2\pi n,\qquad n\in\mathbb Z^3,\qquad q\in[-\pi L,\pi L)^3.
$$
在一个粗胞上，用归一化体积元 $L^{-3}$，基为 $e^{iq\cdot x/L}$。键取起点为相位原点。$\nabla_L=L\nabla$，其频率列为 $k_q=(L(e^{iq_a/L}-1))_a$。记 $\mathcal L=\nabla_L^*\nabla_L$。以下除零频点外逐 $\xi$ 工作，$|\xi|\ne0$。$P$ 是格站粗胞平均再延为常数的正交投影，秩一，$Q$ 是[长 $L$ 的键线均值](../diagonal/tree.md#在各级块树上置零)。取
$$
V_0=\mathrm{pin}(N)P-4\kappa d^2 I,\qquad
K=\mathcal L+V_0 .
$$
[块 Poincaré 界](../diagonal/tree.md#合并高斯消元)给 $K\ge c I$，且 $K\ge c(I+\mathcal L)$，常数对小 $d$ 及 $L$ 一致。

粗梯度列记 $\delta=(e^{i\xi_a}-1)_a$。令 $G$ 为细格横向协方差，在每个 $q$ 上取 $|k_q|^{-2}$ 乘到 $k_q^\perp$ 的 Hermitian 投影。取 $T$ 为这个中心高斯再施加
$$
\Pi_{\delta^\perp} Q T=0
$$
的线性约束，记协方差为 $\Gamma$。这里复模只用于计算逐频的迹，可等价地用实场及共轭频率对。取
$$
\bar\lambda=-\frac{\delta^* Q T}{|\delta|^2},\qquad
\lambda=\bar\lambda^\uparrow-\sum_{s=L/5,L/25,\ldots,1}
\frac{s}{L}\operatorname{tw}(Q_s T)^\uparrow .
\tag{2}
$$
$\uparrow$ 表示把相应高度的量逐块延回，$\operatorname{tw}$ 为该级树路径和减本块均值。这样 $T+\nabla_L\lambda$ 是有零粗键平均且各级树键为零的代表，见[树规范 (3)](../diagonal/tree.md#在各级块树上置零)。

## 积分式

令 $\mathbb E_\Gamma$ 只表示以 $\Gamma$ 收缩二次型。以 $d\xi$ 的体积元除 $(2\pi)^3$ 积分。则 (1) 内方括号乘 $L$，在 $M\to\infty$ 后是
$$
\begin{aligned}
\int\bigg[
 &8\kappa\operatorname{Tr}(K^{-1}-\mathcal L^{-1})\\
 &+\frac12\operatorname{Tr}(\Gamma-G)
 +\frac12\mathbb E_\Gamma
   \langle\lambda,(V_0-V_0K^{-1}V_0)\lambda\rangle
\bigg]\,\frac{d^3\xi}{(2\pi)^3}.
\end{aligned} \tag{3}
$$
要核对，先在有限环面作 Bloch 和。[树规范精确式 (6)](../diagonal/tree.md#合并高斯消元)中的标量块按 $L^2$ 重标为 $K^{-1}$，细格横向协方差也有 $L^2$ 因子，细点数相对粗点数多 $L^3$。这正好由外面的 $L$ 抵消。横向核的迹为两个标量无质量核的迹。横向与梯度的交叉为零，而纵向项用
$$
\mathcal L-\mathcal L K^{-1}\mathcal L=V_0-V_0 K^{-1}V_0 .
$$
这里的 $\lambda$ 与原格树式的相位相差梯度重标所需的 $1/L$，且高斯协方差也已剔掉 $L^2$。在 $\xi=0$ 的单个 Bloch 块，固定 $L$ 时去掉细常模及另行施加粗常模条件只改变有限项，热力学极限不贡献。下述估计对邻近零的非零频率给 $C(1+|\xi|^{-2})$ 上界，固定 $L$ 时树和有限，故相应 Riemann 和也趋于积分，细格 Green 均值趋于 $G_*$。

## 两个迹的极限

把各纤维按 $n$ 嵌到 $\ell^2(\mathbb Z^3)$，区外补零。$|k_q|\asymp |q|$。固定 $\xi\ne0$ 时，$\mathcal L^{-1}$ 在 Hilbert–Schmidt 范数收敛到对角 $|q|^{-2}$。$P,Q$ 的各均值行在二范数收敛到单位胞上的连续块积分和线积分均值。确实，逐模由 Riemann 和收敛；块均值行的范数为一，极限范数也为一。每个键方向另乘线均值的因子，模至多一，故同样成立。又 $\mathrm{pin}(N)\to2(1-1/25)$，故 $K^{-1}$ 由预解式在 Hilbert–Schmidt 范数收敛。具体可写
$K^{-1}=(I+\mathcal L^{-1}V_0)^{-1}\mathcal L^{-1}$，逆的范数由 $I-K^{-1}V_0$ 一致控制。
因此
$$
\operatorname{Tr}(K^{-1}-\mathcal L^{-1})
=-\operatorname{Tr}(K^{-1}V_0\mathcal L^{-1})
$$
有极限，且模至多 $C(1+|\xi|^{-2})$，因 $K^{-1}$ 的 Hilbert–Schmidt 范数一致有界。

令 $J=\Pi_{\delta^\perp}Q$。则
$$
\Gamma=G-GJ^*(JGJ^*)^{-1}JG
$$
其中逆只在二维 $\delta^\perp$ 取。对固定 $\xi\ne0$，$J$ 从细横向空间满射到该平面，极限也满射。只需用 $q=\xi$ 的三维块。$Q$ 在此块为可逆对角，因为连续几何均值在 $[-\pi,\pi]$ 内没有零点，且 $Q k_\xi$ 是 $\delta$ 的非零倍数，由梯度交换式可见。故 $J$ 在此块的核恰为 $\mathbb C k_\xi$。由此 $\Gamma-G$ 在迹范数收敛，且迹绝对值至多 $2\|G\|\le C|\xi|^{-2}$。$\Gamma$ 本身在算子范数收敛到一个紧算子。

## 纵向相位的极限

先只保留 (2) 的均值项及最粗的 $m$ 层。对均值项，由 $\Gamma\preceq G$，
$$
\mathbb E_\Gamma|\bar\lambda|^2
\le |\delta|^{-2}\operatorname{Tr}\big(
 \Pi_{\mathbb C\delta} QGQ^* \Pi_{\mathbb C\delta}\big)
\le C(1+|\xi|^{-2}).
$$
第二步中非零倒格像由 $Q$ 的行范数及相应 $G$ 的有界性控制。对 $q=\xi$，$Q=I+O(|\xi|)$，$\delta$ 与 $k_\xi$ 的单位方向相差 $O(|\xi|)$，所以横向高斯投到 $\mathbb C\delta$ 后抵消 $G$ 的零频奇性。

对任何固定层 $s=L/5^j$，$Q_s$ 在单位胞内有固定行数，每个行的归一化二范数只依赖 $j$，因它是最多 $O(s^3)$ 项的平均，最大权不超过 $s^{-3}$。各行逐模收敛。故这些有限个读数在 $\Gamma$ 下的协方差收敛，可用 $\Gamma$ 的算子范数收敛及极限的紧性，也可直接用各层均值行的强收敛。相位延拓的块指标作为向量也在二范数收敛。于是对保留的有限项，(3) 最后一项逐点有极限，且被 $C_m(1+|\xi|^{-2})$ 支配。

最后，[树相位的逐层估计 (7)](../diagonal/tree.md#横向投影与纵向修正)给
$$
\int\mathbb E_\Gamma
\left\|\sum_{s\le L/5^{m+1}}
   (s/L)\operatorname{tw}(Q_sT)^\uparrow\right\|^2
\,\frac{d^3\xi}{(2\pi)^3}
\le C\sum_{s\le L/5^{m+1}}s/L\le C'5^{-m}.
$$
求和只沿五次幂。换算时原格上的每点相位平方平均除以 $L$ 即为此式左端，因每胞 $L^3$ 点，协方差的 $L^2$ 与相位的 $L^2$ 各给一次因子。各层条件均值为零使提升正交。由 $V_0-V_0 K^{-1}V_0$ 一致有界和 Cauchy–Schwarz，可先取固定层数的极限再送 $m\to\infty$。这证明 (1)，并将 $D(d)$ 表示为 (3) 的连续胞极限。特别地，此表示保留 $Q$ 的横向约束与树相位的整个几何级数。
