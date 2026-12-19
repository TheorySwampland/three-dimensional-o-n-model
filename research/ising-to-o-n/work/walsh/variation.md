# 共同条件后的总变差可无界

[四角判据](angle.md)中单角的条件正性与四角共同条件有本质区别。本页证明，即使最大度为六，全部边取同一个固定正耦合，且一起使用全部叶端的非负标记，也没有与有限图无关的 $V_*$ 上界。例子是由四环拼成的树，不是三维临界格点系统。该例不排除实际格点的四角判据。

## 共同条件的精确表示

记 $\alpha=(\theta+\theta')/2,\ \delta=(\theta'-\theta)/2$，可先从两角各自独立的 Haar 测度生成两个副本。四角共同资料 $\mathcal M$ 等价于逐点观察
$$
c=|\cos\alpha|,\qquad s=|\sin\alpha|,\qquad e^{2i\delta}.
$$
确实四个绝对值给出 $c,s$ 和 $\cos(2\delta-t)$，其中两个角即可恢复完整相对相位。每点可按已观察资料选择 $\delta$ 的任意模 $\pi$ 提升，同时按需把 $\alpha$ 加 $\pi$。先验条件下 $\cos\alpha,\sin\alpha$ 的两个符号独立均匀。两副本的作用为 $2J\sum_{xy}\cos(\delta_x-\delta_y)\cos(\alpha_x-\alpha_y)$，故在 $\mathcal M$ 下两种符号恰是独立零场 Ising，耦合分别为
$$
K^c_{xy}=2J c_x c_y\cos(\delta_x-\delta_y),\qquad
K^s_{xy}=2J s_x s_y\cos(\delta_x-\delta_y).
$$
记它们的二点为 $T^c_{xy},T^s_{xy}$，$b_x=2c_xs_x$。则
$$
\mathbb E[H_xH_y\mid\mathcal M]=b_xb_y T^c_{xy} T^s_{xy}.
\tag{1}
$$
改变某点提升会同时翻转两个 Ising 系统中的该点符号，因而乘积不变。树上每条路径唯一，两套边耦合符号相同，两个二点乘积非负，$V_*=1$。一般含环图不具此性质。

## 单个四环

令菱形块有根 $o$、末端 $v$、两个中间点 $p,q$，恰有两条长二的路 $opv,oqv$。单份 XY 的端点二点记为 $g(J)=\mathbb E\cos(\theta_o-\theta_v)$。根的原始两份自旋固定时两副本仍分别独立，每一份末端自旋的条件均值是根自旋乘 $g(J)$。这是全局旋转与反射的结果。因此
$$
\mathbb E[H_v\mid\theta_o,\theta'_o]=g(J)^2 H_o .
$$
先给定块内 $\mathcal M$ 再固定根的原始自旋，末端两个 Ising 符号的条件均值各等于根符号乘相应二点。在根的提升选好后，知道原始自旋即知道这两个符号。写 $T=T^c_{ov} T^s_{ov}$，得
$$
\mathbb E[b_v T\mid\theta_o,\theta'_o]=g(J)^2 b_o .
\tag{2}
$$

**绝对传递严格较大。** 对任意紧区间 $I\subset(0,\infty)$ 存在 $\eta>0$，使得所有 $J\in I$ 及几乎处处的根数据都有
$$
\mathbb E[b_v|T|\mid\theta_o,\theta'_o]\ge (g(J)^2+\eta)b_o .
\tag{3}
$$

为证此式，对 $j=c,s$ 记
$$
r^j_p=\tanh K^j_{op}\tanh K^j_{pv},\qquad r^j_q=\tanh K^j_{oq}\tanh K^j_{qv}.
$$
四环 Ising 逐边展开立刻得 $T^j_{ov}=(r^j_p+r^j_q)/(1+r^j_p r^j_q)$，允许负边。选取以下角度的小固定邻域，提升按根平移，

$$
\delta_v-\delta_o\simeq\pi/2,\quad
\delta_p-\delta_o\simeq\pi/4,\quad
\delta_q-\delta_o\simeq-\pi/4,
\qquad
\alpha_v\simeq\pi/4,\quad \alpha_p\simeq0,\quad \alpha_q\simeq\pi/2.
$$

经 $p$ 的两条边余弦均为正，经 $q$ 的两个符号相反，绝对值均有正下界。故 $r_p^c$ 正且至少为 $C_1 c_o$，$r_q^s$ 负且绝对值至少为 $C_1 s_o$，这里使用有限区间上 $\tanh t/t$ 在零点取连续值后的正下界。另两个反向干扰项的绝对值分别至多 $C_2 c_o c_q^2$ 与 $C_2 s_o s_p^2$。将邻域缩小，可使它们不超过相应主项的一半。分母至多为二，$b_v$ 有正下界，故该事件上 $b_v T\le -C_3 b_o$。事件的条件概率有一致正下界，因为先验 Haar 体积与根无关，块内作用在 $J\in I$ 时一致有界。两倍负部加到 (2) 即证 (3)。

## 二叉拼接

$g$ 在 $J\ge0$ 连续，$g(0)=0$ 且 $g(J)\to1$ 当 $J\to\infty$。最后一点可直接由紧性看出，四环总能量最大值只在所有角相等时达到，远离这组构型有固定能量缺口。选取 $g(J)^2$ 第一次达到 $1/\sqrt2$ 的正点，在它的紧邻域取 (3) 的统一 $\eta$。再从左侧取一个固定 $J$ 使
$$
2g(J)^4<1<2r^2,\qquad r=g(J)^2+\eta .
\tag{4}
$$

把深度 $n$ 的完全二叉树每条边换成一块上述菱形，块仅在原树顶点相接。图的最大度为六。所有叶端取 $w=1$，其余点取零。单份和双份 Gibbs 测度均可从根往下采样，每个子块在给定其根自旋后按独立单块分布生成。原因是子树配分函数与根角度无关。固定 $\mathcal M$ 后，两套 Ising 的二点又分别沿块链相乘，因为每一块以下的零场配分函数不依赖根符号。

若叶端 $x,y$ 的最近共同祖先是 $z$，各距 $z$ 为 $k$ 块，则
$$
G_{xy}=g(J)^{2k},\qquad
\mathbb E|\mathbb E(H_x H_y\mid\mathcal M)|\ge r^{2k}\mathbb E b_z^2=\tfrac12 r^{2k}.
$$
后一不等式用 (1)，再给定 $z$ 的原始自旋，沿两条独立子链分别从末端向上迭代 (3)。$k=0$ 时就是对角等号。给定 $x$，有 $2^{k-1}$ 个叶端 $y$ 对应每个 $1\le k\le n$。代回[四角页](angle.md)的归一化，
$$
V_*\ge
\frac{1+\sum_{k=1}^n 2^{k-1}r^{2k}}
     {1+\sum_{k=1}^n 2^{k-1}g(J)^{4k}}
\longrightarrow +\infty .
$$
式 (4) 使分母有界而分子指数发散。这个树形拼接障碍也说明，仅为每个角分别寻找正的条件符号展开，不能直接给出共同的非负权。

## 平方核可以由有限块逼近

反例还可置于[四角页](angle.md)中 $e$ 小且总测试方差受控的情形。另取固定 $J$ 使 $2g^4>1$，式 (3) 仍给 $r>g^2$。两侧叶端和都指数增长，$V_*$ 至少按 $(r/g^2)^{2n}$ 的量级发散。

令 $m<n$ 固定，把叶集按第 $m$ 层祖先分成 $2^m$ 块，每块 $L=2^{n-m}$ 个顶点，取 $f_j=L^{-1/2}\mathbf1_{\text{第 }j\text{ 块}}$。只看叶集上的 $G$，则 $W=I$，$F$ 是分块平均的正交投影。$G$ 在各对不同块间为常数，块内行和也为常数，故与 $F$ 交换。记 $S_k(a)=1+\sum_{j=1}^k 2^{j-1}a^j$，有
$$
e^2=\frac{\|(I-F)G\|_{\mathrm{HS}}^2}{\|G\|_{\mathrm{HS}}^2}
\le \frac{S_{n-m}(g^4)}{S_n(g^4)}
\le C_J(2g^4)^{-m}.
$$
这里 $(I-F)G$ 在块外为零，块内投影不增 Hilbert–Schmidt 范数。另一方面
$$
\frac{\operatorname{Var}(X_{\sum_j f_j})}{h}
=\frac{2^{m-1} S_n(g^2)}{\sqrt{2^{n-1} S_n(g^4)}}\le C'_J 2^m .
$$
所以可以先按误差选定 $m$，再让 $n$ 无界。共同条件后的总变差失控并非只发生在标记的微观对角项占优时。
