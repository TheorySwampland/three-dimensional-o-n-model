# 正场双流根闭迹的横向平方公式

取有限无自环铁磁 XY 图，每条边的耦合为 $J_{xy}\ge0$，同向场为 $h_x\ge0$。自旋为 $(X_x,Y_x)=(\cos\theta_x,\sin\theta_x)$，场项取 $h_x X_x$。下文记
$$
 M_x=\langle X_x\rangle,\quad
 L_{jw}=\operatorname{Cov}(X_j,X_w),\quad T_{jw}=\langle Y_jY_w\rangle .
$$
本页给出[零场闭迹补偿](../infrared/sharpness/compensation.md)的正场版本。主要变化是只取没有接到场腿的闭迹。由两个不同的局部荷二插入，访问核直接由 $T_{jw}^2$ 控制，无须给 $M_x$ 假设临界幂律。

## 闭迹测度

给定 $r\in[0,1]^V$，把边强改成 $r_xr_yJ_{xy}$，场改成 $r_xh_x$。定义
$$
 F_q(r;h)=\int \exp\!\left(
  \sum_{xy}r_xr_yJ_{xy}\cos(\theta_x-\theta_y)
  +\sum_x r_xh_x X_x+\mathrm i\sum_x q_x\theta_x\right)\,d\theta,
 \qquad Z(r;h)=F_0(r;h),
$$
其中 $q$ 是整数向量，$d\theta$ 是归一化 Haar 乘积。$F_q\ge0$ 且 $F_q=F_{-q}$。先设各 $h_x>0$。

枚举闭游走 $x_0=j,\ldots,x_n=j$，允许 $n=0$。每一步另选一个独立标号 $\epsilon_i=\pm1$，两个选择均按计数测度。令
$$
 2q=\sum_{i=0}^{n-1}\epsilon_i(\delta_{x_i}-\delta_{x_{i+1}}),\qquad
 k_v=\#\{0\le i\le n:x_i=v\}.
$$
闭合性保证 $q$ 为整数向量。取 $t_v\in[0,1]$，$r_v=\sqrt{t_v}$，$\ell_v=1-t_v$。置
$$
 d\lambda_k(t)=\frac{(1-t)^{k-1}}{(k-1)!}\,dt\quad(k\ge1),\qquad
 \lambda_0=\delta_1.
$$
定义有限测度
$$
 d\nu_{j,h}
   =\prod_{i<n}\frac{J_{x_i x_{i+1}}}{2}
     \prod_v d\lambda_{k_v}(t_v)
     \frac{F_q(r;h)^2}{Z(\mathbf1;h)^2}.
$$
下式不将它再归一化。对任意顶点 $w$，以 $w$ 兼记 $\delta_w$，写
$$
 R_{\pm}=\frac{F_{q\pm w}(r;h)}{F_q(r;h)},\qquad
 A_w=\frac{R_++R_-}{2},\qquad D_w=\frac{R_+-R_-}{2}.
$$
几乎处处 $r_v>0$，分母为正。则
$$
 \boxed{\begin{aligned}
 \int d\nu_{j,h}&=1-M_j^2,\\
 2T_{jw}^2&=\int\!\big[\ell_w(1+A_w^2)+(1+t_w)D_w^2\big]d\nu_{j,h},\\
 T_{jw}^2-L_{jw}^2
 &=\int\!\big[(A_w-r_wM_w)^2+D_w^2+\ell_wM_w^2\big]d\nu_{j,h}.
 \end{aligned}}                                                        \tag{1}
$$
尤其
$$
 \boxed{\qquad
 \int\ell_w\,d\nu_{j,h}\le 2T_{jw}^2 .
 \qquad}                                                              \tag{2}
$$
$w=j$ 也计入。第三行只在完整的 $L,T$ 上取平方，不作矩阵乘法。

## 两个局部插入

取两份独立同场自旋，写 $\theta=\delta+\alpha$，$\theta'=\delta-\alpha$。Haar 乘积在这一满射下的像是 Haar 乘积。权重的指数为
$$
 2\sum_{uv}J_{uv}\cos(\delta_u-\delta_v)\cos(\alpha_u-\alpha_v)
 +2\sum_u h_u\cos\delta_u\cos\alpha_u .
$$
以 $H_j=1-\cos2\alpha_j=2\sin^2\alpha_j$ 为插入。逐边、逐点按指数幂展开。$\alpha$ 层将各余弦差写成两个实分量内积，在每点把同色因子两两配对。半度为 $d$ 时，每种合格配对的积分权为 $1/(2^d d!)$，由圆周的偶矩公式即得。场腿一定是第一色。两条根腿一定是第二色，因此它们之间有一条不经过场腿的第二色开迹，顶点序列正是一条从 $j$ 返回 $j$ 的游走。两条根腿直接配在一起就给出零步项。$\delta$ 层在所选各步把余弦差按两个方向展开，产生上述符号和荷 $2q$。

删去这条有序迹。在每边选择所用的有编号副本，恰消掉相应的幂级数阶乘。若某点剩下 $d$ 对半边，原配对分母的阶乘部分用
$$
 \frac{1}{(d+k_v)!}=\frac1{d!}\int t_v^d\,d\lambda_{k_v}(t_v)
$$
处理。每个剩余的 $\alpha$ 半边遂得到 $r_v$。根腿的因子二、每步的 $2J$、$\delta$ 方向的 $1/2$ 和所删 $n+1$ 对半边的 $2^{-(n+1)}$ 合为 $\prod J/2$，即定义中逐步的乘积。给定删去的部分，余下配对无需附加回避条件。还原到 $\theta,\theta'$ 后，余图两份各有荷 $q$，故归一化剩余权正是 $F_q(r;h)^2/Z(\mathbf1;h)^2$。于是 $\int d\nu_{j,h}=\langle H_j\rangle=1-M_j^2$。这一拆解只给 $\alpha$ 层的半边分配半径，保留 $\delta$ 层的方向至最后。

加上以下三种插入，逐一重做相同的记重。
$$
\begin{aligned}
 \langle H_j\cos\alpha_w\cos\delta_w\rangle
 &=\int r_w A_w\,d\nu_{j,h},\\
 \langle H_j\cos2\delta_w\rangle
 &=\int (A_w^2+D_w^2)\,d\nu_{j,h},\\
 \langle H_j\cos2\alpha_w\rangle
 &=\int [t_w(A_w^2-D_w^2)-\ell_w]\,d\nu_{j,h}.
\end{aligned}                                                            \tag{3}
$$
第一行新增的 $\alpha$ 腿为第一色，所以落在余图。$\cos\alpha_w\cos\delta_w=(X_w+X'_w)/2$。第二行的 $\delta$ 插入不乘任何半径，在物理两份上给出两荷同时加一或同时减一。第三行用 $\cos2\alpha_w=2\cos^2\alpha_w-1$，其两条新增第一色腿都在余图，故插入变成 $2t_w\cos^2\alpha_w-1=t_w\cos2\alpha_w-\ell_w$。这里 $\cos2\alpha_w$ 给两份相反荷，因此出现 $R_+R_-$。上述有限图展开在每项去掉振荡因子后仍可由原指数绝对级数和有限插入控制。也可对游走先固定长度，长为 $n$ 的局部时间积分至多 $|V|^{n+1}/(n+1)!$，所有未归一化的荷积分均有界，故可去截断。

在原变量中第二行减第三行等于
$$
 \langle (1-X_jX'_j-Y_jY'_j)(-2Y_wY'_w)\rangle=2T_{jw}^2 .
$$
由 (3) 即得 (1) 第二行。另一方面，(3) 第一、第二行的左侧分别为
$$
 M_w(1-M_j^2)-M_j L_{jw},\qquad
 M_w^2-(M_jM_w+L_{jw})^2+T_{jw}^2 .
$$
第二式减第一式的 $2M_w$ 倍再加 $M_w^2(1-M_j^2)$，即得 (1) 第三行。取非负场极限时可在 (3) 右侧先把所有分母与测度中的 $F_q^2$ 消去。在某个正边连通分量上场恒零时，$q$ 在该分量内仍中性，所以 $F_q>0$ 几乎处处。于是 (1)–(2) 也适用于任意非负场。零场时 $A_w=D_w=0$，$2T_{jw}^2$ 正是点积二点平方的一半。

## 两个场强之间的损耗

取 $0\le h\le k$ 逐点成立，令
$$
 P(r)=\log\frac{Z(r;k)}{Z(r;h)},\qquad
 D(r)=P(\mathbf1)-P(r).
$$
这里的 $k$ 是场向量。由 Ginibre，$P$ 随各 $r_v$ 不减，且 $F_q(r;k)/Z(r;k)\ge F_q(r;h)/Z(r;h)$。后一个比较可以把场接到同一鬼点，再补足总荷。故
$$
 d\nu_{j,k}\ge e^{-2D(r)} d\nu_{j,h}.
$$
结合 (1) 第一行得到
$$
 \boxed{\quad
 M_j(k)^2-M_j(h)^2
 \le\int\! (1-e^{-2D(r)})\,d\nu_{j,h}
 \le 2\int D(r)\,d\nu_{j,h}.
 \quad}                                                              \tag{4}
$$
固定一个非负场方向 $f$，还可直接对标量场强 $s>0$ 求导。以 $M_w=M_w(sf)$、$A_w=A_w(sf)$ 记相应读数，由 (3) 第一行相加，
$$
 M_j\frac{dM_j}{ds}
 =\int\!\sum_w f_w(M_w-r_w A_w)\,d\nu_{j,sf}.
$$
余弦正关联给 $A_w\ge M_w(r;sf)$，右侧至多是将 $A_w$ 换成削弱图的零荷均值后的积分。单个带荷差 $M_w-r_w A_w$ 不要求逐样本为正。

[温区判据](criterion.md)使用 (2) 和 (4)，只在未削弱图的正场核上对 $w$ 求和。
