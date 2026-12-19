# 双副本的二次型与部分振幅条件

本页给出一个只要求单个非负测试的非高斯性目标。把它写成带有正展开的二次型后，可以看出为什么普通 Cauchy–Schwarz 会丢掉四阶亏损。最后的树例进一步表明，另一种在固定振幅下使用 Cauchy–Schwarz 的尝试也无法给出一致常数。

## 二次型

在有限自由 XY 模型取独立副本 $z=e^{i\theta}$ 与 $z'=e^{i\theta'}$。记 $M=\sum f_a z_a$、$M'=\sum f_a z'_a$，$G_{ab}=\mathbb E z_a\bar z_b$，其中 $f,w$ 是非负实权。二点函数下标 $f$ 表示按 $f$ 线性求和。定义

$$
U=(M+M')/2,\quad V=(M-M')/(2i),\quad W=U\bar V,\qquad S=\frac12\sum_x w_x\operatorname{Im}(z_x\bar z'_x).
$$

因为

$$
W=\frac12\operatorname{Im}(M\bar M')+\frac i4(|M|^2-|M'|^2),
$$

利用两副本独立且可分别旋转，即有

$$
\begin{aligned}
\mathbb E W^2&=\frac{2G_{ff}^2-\mathbb E|M|^4}{8}
=-\frac13\kappa_4(\operatorname{Re} M),\\
\mathbb E WS&=\frac18\sum_x w_xG_{fx}^2,\\
\mathbb E S^2&=\frac18\sum_{x,y}w_xw_yG_{xy}^2.
\end{aligned}
\tag{1}
$$

复共轭对照给出 $\mathbb E|W|^2=\mathbb E|M|^4/8$。因此普通 Cauchy–Schwarz 不能直接给出希望的

$$
(\mathbb E WS)^2\le C\,\mathbb E W^2\,\mathbb E S^2.\tag{2}
$$

若能对一个适当测试和一个标记窗口证明 (2)，则

$$
-\kappa_4(\operatorname{Re} M)
\ge \frac{3}{8C}
\frac{(\sum_x w_x G_{fx}^2)^2}{\sum_{x,y}w_x w_y G_{xy}^2}.
$$

例如 $f$ 支持的各点到标记窗口的关联均至少为 $g$，$w$ 为窗口指示函数，窗口中二点平方的平均至多为 $C_1g^2$，且 $G_{ff}\le C_2g(\sum f)^2$。这时最后一式右侧至少为 $3G_{ff}^2/(8CC_1C_2^2)$。这里 $\operatorname{Var}(\operatorname{Re}M)=G_{ff}/2$。(2) 是待证比较，(1) 没有给出 (2)。

## 只固定一套振幅

先写 $\theta=\alpha+\delta$、$\theta'=\alpha-\delta$，用独立 Haar 变量参数化。令 $r_x=|\cos\delta_x|$、$s_x=|\sin\delta_x|$、$q_x=\operatorname{sgn}(\cos\delta_x\sin\delta_x)$。把 $\operatorname{sgn}(\cos\delta_x)$ 吸收到 $u_x=e^{i\alpha_x}\operatorname{sgn}(\cos\delta_x)$。忽略零测集后，参考测度中 $u,q,r$ 各自独立，$u$ 为圆上均匀、$q$ 为公平符号，$r^2$ 的密度是 $1/(\pi\sqrt{t(1-t)})$，各顶点也独立。给定 $r$，条件 Gibbs 分布的作用量为

$$
\sum_{xy}2J_{xy}\big(r_xr_y+s_xs_y q_xq_y\big)\operatorname{Re}(u_x\bar u_y).
$$

边权按两种标签展开，每个标签还可独立选择方向。$u$ 积分要求整数流守恒，$q$ 求和要求第二种标签的度数为偶，插入外腿时分别加上相应的源。固定边重数后，定向的选择与第二种标签的选择彼此独立。此处允许 $r_xr_y-s_xs_y<0$，正展开是在固定 $r$ 而尚未固定 $q$ 时得到。

在新坐标中

$$
U=\sum_a f_a r_a u_a,\qquad V=\sum_a f_a s_a q_a u_a,\qquad S=\sum_x w_x r_x s_x q_x.
$$

写 $\mathbb E_r$ 为条件期望。于是 $\mathbb E_r W^2,\mathbb E_r WS,\mathbb E_r S^2$ 都有逐项非负展开。特别是 $\mathbb E_r W^2\ge0$，其每项来自两份正电荷、两份负电荷，负电荷端点同时带第二种标签的奇源。这一步已避开固定两套振幅时互补分量之间可能的负相关。

## 固定振幅下的反例

若能证明 $(\mathbb E_r WS)^2\le C\mathbb E_r W^2\mathbb E_r S^2$，再对 $r$ 平均就可得 (2)。以下证明这个充分条件在有限图上没有一致常数，即使限定最大度三、同一个耦合常数，并取 $f=w$ 的指示函数。

取深度 $n$ 的满二叉树，$F$ 为其叶集，$f=w=\mathbf1_F$。先令所有 $r_x=r\in(0,1)$，$s=\sqrt{1-r^2}$。条件比较中 $W,S$ 各自都带因子 $rs$，约去后令 $r\uparrow1$。有限图上的积分连续，极限为耦合 $2J$ 的自由 XY 变量 $u$ 和独立公平符号 $q$。此时以 $P=\sum_{j\in F}u_j$ 记叶磁化，约去因子的三个期望分别为

$$
\sum_{i\in F}\mathbb E[P^2\bar u_i^2],\qquad
\sum_{i\in F}\mathbb E[P\bar u_i],\qquad |F|.
$$

树的对称性遂要求对任意一个叶 $i$ 有

$$
(\mathbb E[P\bar u_i])^2\le C\,\mathbb E[P^2\bar u_i^2].\tag{3}
$$

记单边增量的一、二阶余弦矩为 $t,h$。选择固定的有限 $J$ 使 $2t^2>1$，可行性来自耦合趋于无穷时增量集中在零。还有 $0<h<t^2$。为自洽起见，令 $I_j(K)=\int e^{K\cos\theta}e^{ij\theta}\,d\theta/(2\pi)$，$K=2J$。在两个积分中分别取和差角参数 $\alpha,\delta$，得到

$$
I_1(K)^2-I_0(K)I_2(K)
=\int I_2(2K\cos\delta)(1-\cos(2\delta))\,\frac{d\delta}{2\pi}>0.
$$

严格正性来自指数级数给出的 $I_2(x)>0$ 对所有非零实 $x$ 都成立。

对独立抽取的两片叶 $j,k$，分别按概率正比于 $t^{d(i,j)}$、$t^{d(i,k)}$ 取样。记 $L$ 是从 $i$ 到两片叶的简单路共行的边数。树上边增量独立，每条共行边携带两单位电荷，因此

$$
\frac{\mathbb E[P^2\bar u_i^2]}{(\mathbb E[P\bar u_i])^2}
=\mathbb E_{j,k}[(h/t^2)^L].
$$

距 $i$ 为 $2\ell$ 的叶有 $2^{\ell-1}$ 片，$1\le\ell\le n$。若 $i$ 到 $j,k$ 各自上行至少 $\lfloor n/2\rfloor$ 层，则 $L\ge\lfloor n/2\rfloor$。故上式至多为

$$
(h/t^2)^{\lfloor n/2\rfloor}
+2\frac{1+\sum_{\ell=1}^{\lfloor n/2\rfloor}2^{\ell-1}t^{2\ell}}
{1+\sum_{\ell=1}^n 2^{\ell-1}t^{2\ell}},
$$

随 $n$ 指数趋于零，排除了 (3)。有限图上的连续性还说明，对每个候选常数，选定足够大的树后，在靠近常数振幅的正测度开集内也会失败。这排除了只要求几乎处处的统一条件不等式。

这一反例不否定振幅平均后的 (2)。它定位了一个必要的区别。仅利用整数流与模二标签在固定重数下相互独立，不能在任意给定振幅环境中避免双电荷沿长路衰减。必须利用振幅分布，或给出只在特定几何和尺度下适用的估计。
