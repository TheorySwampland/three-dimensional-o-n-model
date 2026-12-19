# 相邻荷的端场导数及原截面上的软场低能投影

## 每端至多一个单位

取有限连通铁磁 XY 图，另加两个角标签 $L,H$，各通过若干场腿接到原图。场腿强度记为 $h_e>0$，允许平行腿，两组都非空。把两端相对角配分的 Fourier 系数记为 $b_j$，即整数流在 $L,H$ 的净流出为 $j,-j$ 的未归一化权重。原图无其他场。取 $j\ge1$，置
$$
 D_{e,j}=\partial_{\log h_e}\log(b_j/b_{j-1}).
$$
各组的导数都是次概率，
$$
 \boxed{\quad D_{e,j}\ge0,\qquad
 \sum_{e\ \text{接到}\ L}D_{e,j}\le1,\qquad
 \sum_{e\ \text{接到}\ H}D_{e,j}\le1 .\quad}                            \tag{1}
$$
因此若每端的各场腿强度从原值分别改为原值的 $[\alpha_L,1]$ 和 $[\alpha_H,1]$ 倍，$0<\alpha_L,\alpha_H\le1$，用撇号表示改后读数，则
$$
 \alpha_L\alpha_H\le
 \frac{b'_j/b'_{j-1}}{b_j/b_{j-1}}\le1,\qquad
 (\alpha_L\alpha_H)^{|q|}\le
 \frac{b'_q/b'_0}{b_q/b_0}\le1\quad(q\in\mathbb Z).                     \tag{2}
$$
整组场都趋零时，最低阶要求每端至少 $|q|$ 条腿，因而幂次本身不能改小。此处只对端场腿断言 (1)，普通内部边两端都没有指定净流出。

**证明。** 用具有独立箭头副本的指数展开。取红蓝两份独立流，分别指定 $j,j-1$。对每条无向边先合并总数 $n_e$，区别每个副本。每个副本的权为 $J_e/2$，另除以 $n_e!$，场腿处 $J_e=h_e$。分配颜色与走向自动给出所需的阶乘重数。以 $\sigma$ 为原走向，$\tau$ 为反转蓝色后的走向。两套走向唯一决定颜色，且两套在内点均平衡，在 $L$ 的净流出分别为 $2j-1,1$。因此给定全部 $n_e$，它们独立，各自在满足所给散度的定向中均匀。参见[双定向与轨道](trajectory.md)。

将 $L$ 的每个副本 $\ell$ 以流出为正，记 $u_\ell=\mathbb E(\sigma_\ell\mid n),v_\ell=\mathbb E(\tau_\ell\mid n)$。两者均非负。事实上在原图内每点均匀配对入出半边，端标签不配对。给定无向配对，圈及同端开迹均可公平反向，异端开迹若有 $k$ 条，在给定净流出 $a>0$ 时它们的走向在总和为 $a$ 的选择中均匀。故 $L$ 处每条异端迹的期望方向为 $a/k$。这是因为每个可行定向对应的配对总数只依赖各点度数。分别取 $a=2j-1,1$ 即得所称符号。

每个副本对红蓝数之差的贡献恰为 $\sigma_\ell\tau_\ell$。所以
$$
 D_{e,j}=\mathbb E\sum_{\ell\in e}u_\ell v_\ell,\qquad
 0\le \sum_{\ell\text{ 在 }L}u_\ell v_\ell
 \le\sum_{\ell\text{ 在 }L}v_\ell=1.
$$
在 $H$ 改用流入为正即可。有限图的指数级数保证逐项微分合法。沿对数强度的线段积分，利用 $b_{-q}=b_q$ 得 (2)。

## 在原来的自由侧壁上选择两条带

现在取 $\beta=\beta_\chi$，$B_R=[-4R,4R]^2$，$M=(8R+1)^2$，
$T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$，考虑 $T$ 充分大的纪录。记 $P=K_R/\lambda_0$，$\psi_0$ 是归一化真空，$A_h$ 乘以 $\exp(h\sum_{x\in B_R}\cos\theta_x)$。取
$$
 g_h=\frac{A_h(PA_h)^{w-1}\psi_0}
 {\langle\psi_0,A_h(PA_h)^{w-1}\psi_0\rangle},\qquad
 b^h_q(l)=\langle g_h,\mathbf1_{\{Q=q\}}P^l g_h\rangle .
$$
$Q$ 为整体旋转荷。$b^h_q(l)$ 是宽度 $w$、最近间距 $l$ 的两条场带的角系数，单带归一化不影响比值。在轴向外接自由柱后先令长度趋于无穷即得这一解释，所以 (2) 对它们成立。整个传播区间均用原零场算子。

存在只依赖模型的常数 $C_*,c,C>0$ 和整数 $l,w\asymp R$，使
$$
 H=C_* \sqrt T/R^2,\qquad
 c T\le T_H(l)\le C T,\qquad t_{\lfloor l/2\rfloor}(B_R)\le C T,         \tag{3}
$$
其中 $T_h(l)$ 是两条场带的相对角曲率，$t_i$ 为两硬端距离 $i$ 的曲率。给出取长度的方法，以免从更大截面下的下界反推原截面。

沿用[软带替代](casimir.md)的平板极限 $s_j$。有
$$
 cT/R^2\le s_j\le CT/j^2\qquad (2\le j\le R).
$$
下界用 $s_j\ge s_{2R+2}\ge T/M$，上界用[放大估计](amplify.md)式 (4) 之前的贴片论证。置 $k=\lfloor n/32\rfloor$，$l=n-8k,\ w=2k+1$。存在固定的 $0<\tau<1/4$，对所有充分大 $n\le R$ 及 $S'=s_{\lfloor\tau n\rfloor}$ 有
$$
 \begin{aligned}
 t_n(B_R)&\ge M s_n-C M S'n/R,\\
 T_H(l)&\ge t_n(B_R)-C M S'
       \left[(\sqrt{S'}/(nH))^{2/3}+n/R\right].                        \tag{4}
 \end{aligned}
$$
第一式用[周长误差](rim.md)式 (1)，第二式用[两条软带](amplify.md)式 (4) 证明中极限前的估计。说明这里将历史最大值局部化的依据。两篇的贴片上界中，所需的标准柱只取有限种半径 $r$，每种均在 $[c_0 n,n]$，$c_0>0$ 由固定的几何比例决定。对每片用
$\mathcal T_r\le (8r+1)^2s_{2r+2}\le C n^2 S'$，只要 $\tau<c_0$。切口两端的响应上界、体积平均和两侧壁对角误差只经这些贴片使用 $S$，所以同一证明可全程改用 $S'$。

固定 $\tau$ 后取大常数 $D$，从 $n_0=\lfloor R/D\rfloor$ 起令 $n_{i+1}=\lfloor\tau n_i\rfloor$。在固定步数内必有 $s_{n_{i+1}}\le\tau^{-3}s_{n_i}$。否则在第 $j$ 步给出
$c\tau^{-3j}T/R^2\le s_{n_j}\le C D^2\tau^{-2j}T/R^2$，先固定充分大的 $j$ 再取 $R$ 大即矛盾。令 $n=n_i$，则 $n\asymp R$ 且 $S'\le\tau^{-3}s_n$。先前取 $D$ 足够大使 (4) 的两项周长误差之和不超过 $M s_n/4$。再取 $C_*$ 充分大，使其余误差也不超过 $M s_n/4$，因 $S'\le C_\tau T/n^2$ 且 $R/n$ 已有固定上界。由 $T_H(l)\le t_l(B_R)$ 及 $t_{\lfloor l/2\rfloor}\le M s_{\lfloor l/2\rfloor}$，得到 (3)。

## 每个荷和能量截断

存在固定小常数 $\eta>0$，使得对所有 $0<h\le H$、$|q|\le\eta T$，置
$$
 L_q(h)=q^2/T+2|q|\log(H/h),
$$
有
$$
 \boxed{\begin{aligned}
 b_q^h(l)&\ge b_0^h(l)\exp[-C q^2/T-2|q|\log(H/h)],\\
 \left\|\mathbf1_{\{Q=q,\ E\le C(T+L_q(h))/R\}}g_h\right\|^2
 &\ge \tfrac12 \exp[-C q^2/T-2|q|\log(H/h)] .
 \end{aligned}}                                                       \tag{5}
$$
$E=-\log P$，谱投影在题设的同一自由柱取。第一行由 (3)、[精确到固定荷的鞍点界 (5)](terminal.md)及 (2) 得到。第二行用 $b^h_0(l)\ge1$ 和
$$
 b_q^h(\lfloor l/2\rfloor)\le
 \sum_j b_j^h(\lfloor l/2\rfloor)\le
 \exp[2\log(2)t_{\lfloor l/2\rfloor}]\le e^{C_1 T},
$$
其中混合压强以两带相对曲率控制，再将两带最近层各自固定。能量超过 $U$ 的部分在 $l$ 时至多 $e^{C_1 T-lU/2}$。取 $U=C(T+L_q(h))/R$ 且常数充分大，该项不超过第一行右端的一半。投影范数平方去掉时间权后只会增加。

例如取满足 $h_0 M(h_0)=T/R^3$ 的全格场值，$M(h_0)$ 在此表示磁化。由[临界横向削弱](../lee/transverse.md)及 $T\le C R$，有 $h_0\le C(T/R^3)^{3/4}\le H$（可增大 $C_*$）。又由磁化不超过一，$h_0\ge T/R^3$。因此 (5) 特别给出
$$
 \boxed{\qquad
 \left\|\mathbf1_{\{Q=q,\ E\le CT/R\}}g_{h_0}\right\|^2\ge e^{-C T}
 \quad\text{同时对}\quad
 |q|\le\frac{cT}{1+\log(H/h_0)} .
 \qquad}                                                              \tag{6}
$$
该下界也适用于未归一化向量，因单带对真空的配分至少一。若能把 (6) 的荷窗扩大到固定比例的 $T$，由[两段正场谱界 (2)](pulse.md)就会得到 $R\rho(h_0)\gtrsim T$。这里 $\rho(h_0)$ 是全格横向核乘 $h_0^2$ 的轴向半二阶矩。事实上 $w\asymp l\asymp R$，$M w$ 乘单位体积场压增量至多 $C T$，在该上界取 $b$ 为固定比例的 $T$ 时，若 $R\rho(h_0)=o(T)$，上界将小于任意 $e^{-C T}$。目前 (6) 仍有对数分母，若 $T$ 发散很慢，所列非零整数荷窗甚至可能为空。

## 取尽弱场的最低阶

固定截面，记 $Z_+$ 为乘以 $\sum_{x\in B_R}e^{\mathrm i\theta_x}$ 的算子，对 $q\ge1$ 令
$$
 v_q=2^{-q}[z^q]\ e^{z Z_+}(P e^{z Z_+})^{w-1}\psi_0 .
$$
由于得到 $q$ 荷至少需要 $q$ 个场插入，且恰好 $q$ 个时必须全取正号，有
$h^{-q}\mathbf1_{\{Q=q\}}g_h\to v_q$。这一步在固定截面、固定 $q,w$ 利用有界乘算子的幂级数。由 (5) 第一行乘 $h^{-2q}$ 再取极限，
$$
 \langle v_q,P^l v_q\rangle\ge H^{-2q}\exp(-Cq^2/T),\qquad 1\le q\le\eta T.
$$
另有与 $h$ 无关的截断
$$
 \boxed{\quad
 \left\|\mathbf1_{\{E\le U_q\}}v_q\right\|^2
 \ge \tfrac12 H^{-2q}\exp(-Cq^2/T),\qquad
 U_q=\frac{C q}{R}\left[1+\log_+\!\left(\frac{T X_R}{qR}\right)\right] ,
 \quad}                                                               \tag{7}
$$
$X_R$ 为半径 $R$ 立方体内的临界全格自由点积之和。确实，对 $j=\lfloor l/2\rfloor$，$\langle v_q,P^j v_q\rangle$ 是两条带上 $q$ 个正、$q$ 个负自旋的相关之和除以 $4^q(q!)^2$。逐腿展开 $e^{\pm\mathrm i\theta}$ 为两个分量。由[分量 Wick 界](../os/cluster.md)式 (2)，每项至多为全部配对的点积乘积之和，系数的总损失至多 $4^q$。该界允许重合标签，平稳柱由有限自由柱极限得到。配对数为 $(2q)!/(2^q q!)\le 2^q q!$。

每一对的求和至多为 $C R^3 X_R$，因全格增边、支撑的直径 $O(R)$ 及[自由态两尺度比较](../infrared/scale.md)。所以
$$
 H^{2q}\langle v_q,P^j v_q\rangle\le
 \frac{(C H^2 R^3 X_R)^q}{q!}\le\left(\frac{C T X_R}{q R}\right)^q.
$$
同 (5) 的能量截断，取 $U_q$ 所示常数足够大，使带外贡献至多为下界的一半，得到 (7)。在 $q$ 固定后令 $R$ 增大，这提供了原核上可由有限次插入读到的低能荷态，未给出扇区首值所需的超线性下界。临界温度具体用于 (6) 的状态方程和 (7) 的全格两尺度估计，端点导数及几何选带本身不要求临界性。
