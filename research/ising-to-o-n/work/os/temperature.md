# 温度微分与全部内壳的二点梯度

这是对[两点温度响应的行列式下界](../infrared/sharpness/charge.md)的一种不同用法。在相距 $R$ 的两个端点之间，同时保留靠近第一个端点的**所有**二进尺度。对轴向二点函数的加权和，所得微分不等式有二次增长。

## 结论

三维最近邻单位圆铁磁模型取零场自由态。记

$$
 G_\beta(x)=\langle s_0\cdot s_x\rangle_\beta,\qquad
 g_\beta(r)=G_\beta(r e_1),\qquad
 X_r(\beta)=\sum_{|x|_\infty\le r}G_\beta(x).
$$

$\beta_m$ 是齐向正边界自发磁化阈值。由下文证明，对每个 $0\le\beta<\beta_m$ 有

$$
 \boxed{\displaystyle
 \sum_{x\in\mathbb Z^3}\frac{G_\beta(x)}{(1+|x|_\infty)^2}
 \asymp 1+\sum_{k\ge1}2^k g_\beta(2^k)
 \asymp \sum_{k\ge0}\frac{X_{2^k}(\beta)}{2^{2k}}
 \le C\left(1+\frac{1}{\beta_m-\beta}\right).
 }
 \tag{1}
$$

滑动红外界进一步给出

$$
 \frac{X_n(\beta)}{n^2}
 \le \frac{C}{1+\log n}\left(1+\frac{1}{\beta_m-\beta}\right),
 \qquad
 \frac{X_n(\beta)}{n^2}=o_\beta((\log n)^{-1}),
 \qquad
 G_\beta(x)=o_\beta\!\left(\frac1{|x|\log |x|}\right).
 \tag{2}
$$

因此若自由磁化率发散阈值 $\beta_\chi$ 严格小于 $\beta_m$，在 $[\beta_\chi,\beta_m)$ 每一点都没有正的[红外振幅](vector/infrared.md)，包括 $\beta_\chi$ 本身。反过来，$\beta_\chi$ 处只要 $\limsup_n X_n/n^2>0$，便能判定两阈值相等。式 (1) **未**给出 $\sum_x G_\beta(x)<\infty$，也不能直接代入 $\beta=\beta_m$。

## 沿内锥的单边代价

固定 $R=2^k$，$y=R e_1$。下文暂省温度下标。对 $e=uv$ 定义

$$
 H_e=\operatorname{Cov}(s_0\cdot s_y,s_u\cdot s_v),\qquad
 A=G(u),\quad B=G(v),\quad C_0=G(y-u),\quad D=G(y-v).
$$

[行列式不等式](../infrared/sharpness/charge.md) (1) 和[同号荷上界](../switch/identity.md) (3) 给

$$
 2H_e(AD+BC_0)\ge (AD-BC_0)^2.
 \tag{3}
$$

两式都在有限图成立，故在自由极限成立。$H_e\ge0$ 亦由 Ginibre 直接得出。若 $A\ge B$ 且 $D\ge C_0$，用 $(p-q)^2/(p+q)\ge(\sqrt p-\sqrt q)^2$ 可得

$$
 H_e\ge\tfrac12(\sqrt{AD}-\sqrt{BC_0})^2
 \ge\tfrac12 D(\sqrt A-\sqrt B)^2 .
 \tag{4}
$$

零分母时右端也为零。这个下界对很不相等的两种距离仍然有效。

给定二进 $r\ge1$ 且 $4r\le R$，取 $|z|_\infty\le\lfloor r/2\rfloor$ 的横坐标 $z\in\mathbb Z^2$。在 $u=(t,z)$、$v=(t+1,z)$、$r\le t<4r$ 的边上，[同侧反射比较](../infrared/scale.md) 给 $A\ge B$，$D\ge C_0$。因 $|y-v|_1\le R$，还有 $D\ge g(R)$。首、末端分别有

$$
 G((r,z))\ge g(2r),\qquad G((4r,z))\le g(4r).
$$

沿直线对 (4) 求和、用 Cauchy–Schwarz，再数至少 $r^2$ 条横向直线，得到

$$
 \sum_{e\text{ 在此壳}} H_e
 \ge \frac{g(R)}6 r\left(\sqrt{g(2r)}-\sqrt{g(4r)}\right)^2 .
 \tag{5}
$$

各壳的边最多被算两次。下文 $\mathcal E_k$ 取这些壳的并，不带重数。这一步只在同一个无限自由态上使用位置单调性。

## 二进导数的强制性

令

$$
 b_j(\beta)=\sqrt{2^j g_\beta(2^j)},\qquad
 B_k(\beta)=\sum_{j=1}^k b_j(\beta)^2,\qquad c=2^{-1/2}.
$$

由 (5)，

$$
 \sum_{e\in\mathcal E_k} H_e
 \ge \frac{g(2^k)}{24}\sum_{j=1}^{k-1}(b_j-c b_{j+1})^2
 \ge\frac{g(2^k)}{24}\big((1-c)^2 B_k-(1-c)b_k^2\big).
 \tag{6}
$$

第二步用 $2 b_j b_{j+1}\le b_j^2+b_{j+1}^2$ 后相加，首项还有非负余量。即使 $k=1$、左侧为空和，最后的下界仍成立。[磁化阈值下侧的滑动红外估计](../infrared/sharpness/extension.md) 给 $b_k^2\le C$，在 $\beta\le\beta_m$ 一致。

这里不要求温度可微，更不需要将无限和与温度微分交换。取 $0\le\beta<\gamma\le\beta_m$，先在足够大的自由盒中对 $G_{\Lambda,\beta}(0,y)$ 微分并积分。有限图导数为所有无向边的协方差之和。丢掉 $\mathcal E_k$ 外的非负项，对留下的有限项用支配收敛取热力学极限，得

$$
 g_\gamma(2^k)-g_\beta(2^k)
 \ge \int_\beta^\gamma\sum_{e\in\mathcal E_k} H_e(s)\,ds.
$$

由 (6) 对 $k\le K$ 乘 $2^k$ 相加。利用 $\sum_{k\le K}b_k^2 B_k=(B_K^2+\sum_{k\le K} b_k^4)/2$，存在不依赖 $K$ 的 $c_1,c_2>0$ 使

$$
 B_K(\gamma)-B_K(\beta)
 \ge \int_\beta^\gamma
 \left(c_1 B_K(s)^2-c_2 B_K(s)\right) ds .
 \tag{7}
$$

$B_K$ 单调非减。若 $B_K(\beta)\ge 2c_2/c_1$，则在该温度之后几乎处处 $B_K'\ge c_1 B_K^2/2$，这是 (7) 和 Lebesgue 微分定理的直接后果。单调函数 $-1/B_K$ 的总增量至少是其几乎处处导数的积分，故

$$
 \frac1{B_K(\beta)}\ge \frac1{B_K(\beta)}-\frac1{B_K(\gamma)}
 \ge \tfrac12 c_1(\gamma-\beta).
$$

令 $\gamma\uparrow\beta_m$，另一种情形直接用 $2c_2/c_1$。所得界与 $K$ 无关，可令 $K\to\infty$。

## 转为关联和

由 $g(|x|_1)\le G(x)\le g(|x|_\infty)$ 和轴向单调性，半径在 $[2^k,2^{k+1})$ 的加权壳贡献介于 $c' 2^k g(2^{k+3})$ 与 $C'2^k g(2^k)$ 之间。原点的贡献为一，故得到 (1) 第一个比较。第二个比较是交换正项求和后使用

$$
 \sum_{k\ge0:\ 2^k\ge |x|_\infty} 2^{-2k}\asymp(1+|x|_\infty)^{-2}.
$$

置 $L_k=X_{2^k}/2^{2k}$。滑动红外界保证 $L_k\le C L_j$ 对 $j\le k$。因此 $kL_k\le C'\sum_{k/2\le j\le k}L_j$，既有 (1) 右端的一致控制，也在每个固定 $\beta<\beta_m$ 趋于零。任意相邻两个二进尺度之间按单调性补齐，点态用 $G(x)\le C X_n/n^3$（$|x|_\infty=n$），即得 (2)。

## 维数与局限

在维数 $d>2$，只要同样的有限边行列式界、位置单调性及 $g(r)\lesssim r^{2-d}$ 在一个温度区间成立，就能把 (5) 的 $r$ 换成 $r^{d-2}$，(6) 中取 $b_j^2=2^{(d-2)j}g(2^j)$、$c=2^{-(d-2)/2}$。所得权仍是 $(1+|x|)^{-2}$。该推论只涉及上述比较成立的模型，未假定所有 $O(N)$ 的行列式下界。要从 (1) 在三维推进到磁化率有限，还需要把行列式分母中合并两条单位荷的真实衰减与内壳贡献联系起来，或者找到额外的幂次增益。
