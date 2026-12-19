# 镜像键外场与触面迹上的首次标记

下文用[触面迹的局部时间](residue/fold-moment.md)给出一个任意场强的统计量。它可精确地检测给定边界连通迹是否在某个区域被独立标记。结论适用于有限反射图。未给出临界下所需的统一收缩率。

## 局部时间的顺序

采用点镜面折叠记号，$C_y=\cos(\theta_y-\theta_{\vartheta y})$，$S_y'=\sin(\theta_y-\theta_{\vartheta y})$。对左内点 $y$ 选非负数 $h_y$，写 $H=\sum_y h_y C_y$，$P(h)=\langle e^H\rangle$。$h$ 的物理作用是增加镜像点之间的铁磁键。

对已抽取的无向配对，记 $\mathcal P$ 为接触镜面的迹，$\mathcal L$ 为内闭迹。每个内点有 $r_y$ 个配对段，把一份单位质量按 $\operatorname{Dirichlet}(1,\ldots,1)$ 分给这些段及一个空位。每段的长度取其所得质量，沿每条迹依次拼成参数区间；在段 $s$ 上，$x(s)$ 是它所属的格点。给每个触面迹 $p$ 任取起点端。记

$$
H_p=\int_p h_{x(s)}\,ds,\qquad
H_{p,<s}=\int_{p\text{ 在 }s\text{ 之前}} h_{x(t)}\,dt,
\qquad H_{p,>s}=H_p-H_{p,<s}.
$$

空位长度记 $L_0(y)$。同样定义内闭迹总权 $H_\lambda$。于是
$\sum_p H_p=\sum_y h_y\Lambda_y$。以下使用

$$
R(h)=\prod_{\lambda\in\mathcal L}\cosh H_\lambda
      \prod_y I_0\big(h_y L_0(y)\big).
$$

## 切面转角

定义
$$
P_h(u)=\left\langle\exp\!\left\{\sum_y h_y
\cos(\theta_y-\theta_{\vartheta y}+2u)\right\}\right\rangle .
$$

有

$$
\boxed{P_h(u)=\mathbb E\left[R(h)
\prod_{p\in\mathcal P}(\cos^2 u\,e^{H_p}+\sin^2 u\,e^{-H_p})\right].}
\tag{1}
$$

由折叠角变量 $\theta_y=\psi_y+\varphi_y$，$\theta_{\vartheta y}=\psi_y-\varphi_y$，统一平移 $\varphi_y$ 使镜面角改为 $u$，插入变回 $\cos 2\varphi_y$。按边次数展开后用 $X=\cos\varphi$、$Y=\sin\varphi$ 作实坐标配对。内闭迹仍以相同权重取 $X$ 色或 $Y$ 色，每条触面迹的两端给出权重 $\cos^2u$ 或 $\sin^2u$，总和保持一。给定染色后，$\cos2\varphi_y$ 等于各段按 $X,Y$ 赋正负号的长度之和，加上独立的反正弦变量乘空位长度，见[局部时间的实坐标证明](residue/fold-moment.md)。这给出 (1)。

## 单点 Ward 式

令 $\langle\cdot\rangle_h=\langle\,\cdot\,e^H\rangle/P(h)$。定义

$$
D_h(x)=\langle C_x\rangle_h-\sum_y h_y
\langle S_x' S_y'\rangle_h .
$$

则

$$
\boxed{D_h(x)=\mathbb E_h^{\rm tr}
\sum_{p\in\mathcal P}\int_{p:\,x(s)=x}
\frac{e^{-2H_{p,<s}}+e^{-2H_{p,>s}}}{2}\,ds,}
\tag{2}
$$

右侧路径律相对于未加场的折叠配对及长度律的密度为
$R(h)e^{\sum_p H_p}/P(h)$。此密度与 $h$ 无关的原始几何权相乘，构成新的概率律。特别地 $D_h(x)\ge0$。

证明考虑把 $\sin(\theta_x-\theta_{\vartheta x}+2u)$ 乘入 $P_h(u)$。在 $u=0$ 取导数再除以 $2P(h)$ 得左边。用 (1) 的坐标变换，此插入为 $2X_xY_x$。在 $x$ 加一条有标签的配对标记，令其两半口分别取 $X,Y$ 或 $Y,X$，每种权重一。其余边的颜色沿迹传播。因此标记不能落于闭迹，也不能落于空位，只可把一条触面迹从中截为两段，二段颜色不同。给定原来的配对后，插入标记的位置相当于以长度均匀选择一处切点。确切地说，原来 $r_x$ 对口添一对口后，配对分母多出 $2(r_x+1)$，原任一配对段有两种插入标号次序，故每个段的质量乘 $1/(r_x+1)$。在选中这一段以后，原 Dirichlet 律对该坐标按长度偏置，恰使参数一变为二，再均匀切成两段得到两个参数一。空位和其他段不变。这正是插入之后所需的 Dirichlet 律。

带标记的触面迹给出
$\sin u\cos u\,(e^{H_{p,<s}-H_{p,>s}}+e^{H_{p,>s}-H_{p,<s}})$，其余各因子仍见 (1)。在零点求导即得 (2)。若 $h=0$，右端退回 $\mathbb E\Lambda_x=G_{x,\vartheta x}$。

## 首次标记与累计代价

条件于加场后的路径、长度和每条触面迹的随机均匀方向。在一条迹上按位置 $s$ 以强度 $2h_{x(s)}\,ds$ 取独立 Poisson 标记。式 (2) 的被积因子在方向平均前恰为从起点到 $s$ **尚未遇到标记** 的概率。因此

$$
\boxed{2\sum_x h_x D_h(x)=
\mathbb E_h^{\rm tr}\sum_{p\in\mathcal P}(1-e^{-2H_p}).}
\tag{3}
$$

两边也等于 $-P_h''(0)/(2P(h))$。左边按 $x$ 的每一项 $2h_xD_h(x)$ 是在 $x$ 发生首次标记的触面迹数的期望，不把同一条迹上的重复访问另计。

若局部时间总权很小，$1-e^{-2H_p}$ 与 $H_p$ 同阶；总权很大时这一因子有界。因此该式能区分集中在少数长迹上的质量与分散在多条短迹上的质量。不过 (3) 在加场后的律下，不能直接估计未加场下的条件首次命中。可保留一个总配分代价，例如 (2) 给出

$$
\mathbb E\!\left[\Lambda_x\,e^{-2\sum_p H_p}\right]
\le P(h)D_h(x).
\tag{4}
$$

这里仅用到 $R(h)\ge1$ 以及触面迹的每个前缀都不超过全部触面总权。对于上界问题 (4) 仍有明显损失；尤其 $P(h)D_h(x)\ge G_{x,\vartheta x}$，因为
$e^{H_p}(e^{-2H_{p,<s}}+e^{-2H_{p,>s}})/2\ge1$。故不能以 (4) 自身声称收缩。

## 只有一个磁点的情形

当镜面由一个公共辅助点构成，左右是同一图的独立副本，各自到公共点的耦合为 $b_i\ge0$，固定公共角为零即可。原图每一侧就处在纵场 $b$ 下。额外镜像键 $h$ 保持不变时，$P_h(u)$ 的角度依赖也可由将两侧的纵场相对转动 $2u$ 得到。故[两源转角的零点表示](../lee/phase/angle.md)适用，$T=\sum_xh_xD_h(x)$ 是相对转角的曲率。

具体地，设 $p_\lambda=(1-e^{-2H_\lambda})/2$，只对触面迹计入。条件于加场后的配对与长度，从每条触面迹独立取一枚成功率 $p_\lambda$ 的硬币，总成功数记 $N$。式 (1) 给出

$$
\mathbb E z^N=\frac{P_h(u)}{P_h(0)},\qquad z=\cos(2u).
$$

右侧作为 $z$ 的函数，与两非负外场的相对转角函数相同。故即使不作条件化，$N$ 也服从某列确定参数、每个成功率不超过 $1/2$ 的独立 Bernoulli 和的极限律。特别地，

$$
\mathbb EN=T,\qquad
\frac T2\le\operatorname{Var}N\le T,\qquad
\operatorname{Var}_{h}^{\rm tr}\left(\sum_\lambda p_\lambda\right)
\le \mathbb E_h^{\rm tr}\sum_\lambda p_\lambda^2.
$$

最后一个不等式由条件方差分解。由纵场下的全局转角 Ward 式和横向相关非负性还有 $T\le\sum_i b_i$，因为左、右外场的横向混合二次型不超过左场与总场的横向二次型，而后者等于左场与磁化的内积。此处用到单个公共点，未把零点结论用于一般多点镜面。
