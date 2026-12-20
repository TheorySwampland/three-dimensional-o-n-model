# 正交分开两对端点与临界磁二点的对数改进

在三维最近邻零场铁磁 XY 模型，固定 $\beta=\beta_\chi$，取全空间自由态。记
$$
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 g(t)=G(te_1),\quad k(t)=K(te_1),\quad
 X_R=\sum_{|x|_\infty\le R}G(x).
$$
有仅依赖固定模型的 $c,C>0$，使
$$
 \boxed{\quad X_R\le \frac{C R^2}{\log^c(2+R)},\qquad
 G(x)\le \frac{C}{(1+|x|_\infty)\log^c(2+|x|_\infty)}.\quad}           \tag{1}
$$
这把[荷二壳计数](peakcount.md)的无条件 $\exp(-c\log^* R)$ 加强为对数的固定负幂，不要求荷二二点和慢变化。证明的主要新步骤是让两条普通开迹从不同的点出发、到不同的点结束，最后借两个相互垂直的反射对称性把源并回原位。这样在检验两个峰之间的一大段壳时，较小的壳只产生线性于壳编号的费用。

## 只在末尾合并外端

以下 $|\cdot|$ 表示最大范数。整数 $1\le r\le L/8$，置
$$
 a= r e_2,\quad a'=-r e_2,\quad b=L e_1+r e_3,\quad b'=L e_1-r e_3.
$$
写 $H_{uv}(x)=\langle z_u z_v\bar z_x^2\rangle$，$p_{uv}(x)=H_{uv}(x)/G(u-v)$。则在任意固定 $\beta>0$，
$$
 \boxed{\quad
 k(L)\ge g(2r)^2 G(a-b)^2
 \exp\left(-C_\beta\sum_x p_{ab}(x)p_{a'b'}(x)\right).
 \quad}                                                             \tag{2}
$$

确实，先在有限自由图上用[两条开迹 (5)、(6)](twotrail.md)的指定负端权。分别独立抽取 $a\to b$ 和 $a'\to b'$ 的普通开迹，令 $h_x,h'_x$ 为两迹在 $x$ 的配对次数。合并的权至少是独立权乘 $\exp[-(\log 2)\sum h_xh'_x]$。保留这一种终点指派，Jensen 和 $\mathbb E h_x\le C_\beta p_{ab}(x)$ 给出
$$
 \langle z_a z_{a'}\bar z_b\bar z_{b'}\rangle
 \ge G(a-b)G(a'-b')\exp\left(-C_\beta\sum_x p_{ab}(x)p_{a'b'}(x)\right)
$$
的有限图版本。对固定 $L,r$ 取自由盒穷竭，指数内先乘回两分母，将分子的每一项由 Ginibre 增边放大到全空间，再取极限。全空间两个分母相等。

对 $\cos(\theta_a+\theta_{a'}-\theta_b-\theta_{b'})$ 与 $\cos(\theta_a-\theta_{a'})$ 用 Ginibre 余弦不等式。积化和差的两项由第二坐标反射相等，所以
$$
 \langle z_a^2\bar z_b\bar z_{b'}\rangle
 \ge g(2r)\langle z_a z_{a'}\bar z_b\bar z_{b'}\rangle .
$$
再乘 $\cos(\theta_b-\theta_{b'})$，第三坐标反射给
$K(a-b)\ge g(2r)\langle z_a^2\bar z_b\bar z_{b'}\rangle$。由[位置比较](pointmirror.md)有 $K(a-b)\le k(L)$，得 (2)。两个横向方向使每次反射都固定另一组的全部点。

## 不能有太长的荷二小壳区间

从这里起使用临界性。沿用[荷二壳计数](peakcount.md)的量
$$
 S_i=2(1-\cos(2^{-i})) F(2^{-i})\asymp 2^{-2i}X_{2^i},\quad
 D_i=\log_2(S_0/S_i),\quad w_i=2^{3i}k(2^i).
$$
$F$ 是其固定的高温可和侧轴谱极限，$S_i$ 正且不增。固定整数 $N\ge1$，置 $D=1+D_{N+1}$。下证，对任意固定 $\delta>0$ 存在 $A_\delta$，对整数 $A_\delta D\le n\le N$ 必有
$$
 \boxed{\qquad
 \max_{\lfloor n/40\rfloor\le i\le n} w_i > 2^{-\delta n}.
 \qquad}                                                            \tag{3}
$$

反设这些壳均至多 $2^{-\delta n}$。以下 $A_\delta$ 可按需要增大。置
$$
 m=\lfloor n/4\rfloor,\quad s=\lfloor n/16\rfloor,\quad
 L=2^m,\quad r=2^s,\quad t=\lfloor s/2\rfloor .
$$
由红外上界、位置比较与 $S_i$ 的下界，对 $1\le l\le 8L$，
$$
 c 2^{-CD}/l\le g(l)\le C/l .                                       \tag{4}
$$
事实上取 $u=\lceil C'2^D l\rceil\le 2^N$，则 $X_u\ge c2^{-D}u^2\ge2X_l$，从外壳得到 $g(l)\ge c2^{-D}/u$。全尺度的普通上界 $g(l)\le C/l$ 来自临界红外估计。于是 $G(a-b)\ge g(L+2r)\ge c2^{-CD}/L$，(2) 给
$$
 C\sum_x p_{ab}(x)p_{a'b'}(x)
 \ge (m-2s)\log 2-CD-C\ge c n,                                      \tag{5}
$$
这里用 $k(L)=2^{-3m}w_m\le 2^{-3m}$。

说明左端反而趋零。对任一对 $(u,v)=(a,b),(a',b')$，写
$d(x)=\min(|x-u|,|x-v|)$。首先
$$
 p_{uv}(x)\le C2^{CD}/(1+d(x)),                                     \tag{6}
$$
因为 $H_{uv}(x)\le G(u-x)G(v-x)$ 且两距离中的大者至少 $L/2$。其次，在 $2^i\le d(x)<2^{i+1}$，$t\le i\le n$，有
$$
 p_{uv}(x)\le C2^{CD}2^{-3i/2} 2^{-\delta n/2}.                      \tag{7}
$$

为核对 (7)，置 $B_h=2^{3h}k(\lfloor 2^h/4\rfloor)=64 w_{h-2}$。对 $t\le h\le n$ 有 $B_h\le 64\cdot 2^{-\delta n}$，因 $t-2\ge\lfloor n/40\rfloor$。两端 $u',v'$ 到 $x$ 的距离若都在 $[2^h,4\cdot2^h]$，[径向反射 (2)](radialcharge.md)给
$$
 H_{u'v'}(x)\le C 2^{-5h/2}\sqrt{B_h}.
$$
当 $i\ge m$ 可直接取 $h=i$，除以 $G(u-v)\ge c2^{-CD}/L$ 即得 (7)。当 $i<m$，从近端出发，经 $x+2^h e_1$，$h=i,\ldots,m-1$，再至远端。最后一步两距离都在 $[L/2,2L]$。用[背景矩阵的三角不等式](weightaxis.md)对
$$
 \left(H_{u'v'}(x)/(G(u'-x)G(v'-x))\right)^{1/2}
$$
沿链求和。每一步两端距离均在某个 $[2^h,4\cdot 2^h]$ 内，各 $h$ 至多用三次。由 (4) 及一范数位置下界，每步至多为 $C2^{CD}2^{-h/4}B_h^{1/4}$。求几何和再平方，乘上 $G(u-x)G(v-x)/G(u-v)\le C2^{CD}2^{-i}$，得 (7)。

在两个最小距离均至少 $2^t$ 的区域，用 $2pq\le p^2+q^2$ 及 (7) 逐壳求和。若某一距离超过 $2^n$，该项的平方和由 $p_{uv}\le C2^{CD}L/d(x)^2$ 控制。总和至多
$$
 C2^{CD}\big(n2^{-\delta n}+L^2 2^{-n}\big).
$$
在距第一对某端小于 $2^t$ 的区域，距第二对的最小距离在 $[r,3r]$，第二条用 (7)，第一条用 (6)。贡献至多
$$
 C 2^{CD} 2^{-3s/2} 2^{2t}\le C 2^{CD}2^{-s/2}.
$$
另一对附近同样。增大 $A_\delta$ 后总和与 (5) 矛盾，证明 (3)。这一处若令两对端点重合，就会出现先前全部小尺度的平方和。

## 峰之间的壳编号至多放大固定倍数

称 $i\in[0,N]$ 为峰，若对 $0\le l\le N$，
$$
 w_l\le 2^{(i-l)_+/8+(l-i)_+/4}w_i .
$$
用[荷二壳计数的计数段与 (3)](peakcount.md)作为研究稿输入。峰的个数 $M\le CD$，且
$$
 w_i\le C2^{i/16+CD},\qquad w_i\le C2^i .
$$
后一式由 $k\le g^2$。每个 $j\in[0,N]$ 可指派给一个峰 $i$，满足
$$
 w_j\le 2^{-(j-i)_+/8-(i-j)_+/4} w_i .
$$
事实上最大化右侧即可，正部函数的次可加性保证最大点为峰。

记依次的峰为 $p_1,\ldots,p_M$，并添 $p_0=0,p_{M+1}=N+1$。对任何相邻两项 $p,q$，有
$$
 q\le C(p+D).                                                       \tag{8}
$$
否则令 $n=\lfloor q/2\rfloor$ 远大于 $p+D$。对 $\lfloor n/40\rfloor\le j\le n$，指派峰 $i\le p$ 时有
$$
 w_j\le C2^{9p/8-j/8}\le 2^{-n/1000}.
$$
若 $i\ge q\ge2n$，则
$$
 w_j\le C2^{-3i/16+j/4+CD}\le 2^{-n/1000}.
$$
这与 (3) 取 $\delta=1/1000$ 矛盾，得 (8)。

由 (8) 迭代，$N+1\le C^{M+1} D$，从而 $\log(2+N)\le CD$。又 $D_{N+1}\le D_N+C$，因为 $X_{2^{N+1}}\ge X_{2^N}$。所以 $S_N\le C(2+N)^{-c}$，在相邻二进半径间用 $X_R$ 单调性和 $G(x)\le C X_{|x|}/|x|^3$ 即得 (1)。

所有自由态比较先固定格点与距离再取热力学极限。临界性用于 (4)、轴谱比较和峰计数输入，特别用到高温侧可和逼近与零剩余磁化下的红外上界。这些输入并不延伸到有自发磁化的相。(3) 在谱总降幅相对小时迫使每个足够长的壳段内有荷二质量。它仍容许 $k(l)\asymp l^{-3}$，尚不足以给出[荷二增长判据](chargecriterion.md)中的正增长指数、非高斯子列或固定端刚度上界。
