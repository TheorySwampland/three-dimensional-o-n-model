# 正交分开与加权轴点给出的无条件荷二指数上界

三维最近邻零场铁磁 XY 模型取 $\beta=\beta_\chi$ 的全空间自由态。写
$$
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 g(l)=G(le_1),\quad k(l)=K(le_1),\quad X_R=\sum_{|x|_\infty\le R}G(x).
$$
定义
$$
 s=3-\limsup_R\frac{\log X_R}{\log R}=1+\alpha,\qquad
 t=\liminf_R\frac{-\log k(R)}{2\log R}.
$$
由[反射尺度下界](../os/reflection.md)有 $0\le\alpha\le 1/2$。本页证明
$$
 \boxed{\qquad
 t<19/10,\qquad
 0\le\alpha\le 21/100\ \Longrightarrow\ t\le 3/2+b(\alpha),
 \qquad}                                                            \tag{1}
$$
其中 $b(\alpha)$ 是下列方程的非负根，
$$
 (4+2\alpha)b^2+(2-10\alpha-3\alpha^2)b-3\alpha/2-6\alpha^2=0 .
$$
在 $\alpha\downarrow0$ 时 $b(\alpha)=3\alpha/4+O(\alpha^2)$。特别地，若 $\limsup\log X_R/\log R=2$，则 $t\le3/2$，这不需要 $X_R$ 的对数指数有极限。此分支上若 $t<3/2$，已有[荷二增长判据](chargecriterion.md)给出非高斯重构子列，若 $t=3/2$ 则由[慢增长时的四阶亏损 (2)](chargegrowth.md)有 $\liminf_R(-\log d_R)/\log R=0$，其中 $d_R$ 是该文的归一化磁窗四阶亏损。这里还未排除等号。

## 选择一个大尺度，允许其内侧有很深的下降

以下 $|x|=|x|_\infty$。取 $0\le\alpha\le21/100$。假设
$$
 q=3/2+\tau<t,\qquad 0<\tau\le 2/5.
$$
则 $\sqrt{k(l)}\le C l^{-q}$（$l\ge1$）。取一列整数 $R\to\infty$，使
$$
 g(R)\ge R^{-s-o(1)},\qquad g(l)\le R^{o(1)}l^{-s}\quad(1\le l\le R).
                                                                    \tag{2}
$$
上界由位置比较 $g(l)\le C X_l/l^3$ 及 $s$ 的定义得到。下界所需的序列存在，否则逐壳求和将有 $X_R\le C R^{3-s-\epsilon}$ 对某个 $\epsilon>0$ 成立。以下 $R^{o(1)}$ 表示可对全部内尺度统一选取的损失，固定次数的乘积、对数因子及常数并入其中。

临界滑动红外和 $X_R\gtrsim R^3g(R)$ 给出
$$
 X_l\ge R^{-\alpha-o(1)} l^2\qquad (1\le l\le R).
$$
这里及下文的轴点与一范数比较用[临界位置估计](../infrared/scale.md)。我们需要两个推论。首先对任意固定 $0<u<1$ 及 $l\asymp R^u$，
$$
 g(l)\ge R^{-3\alpha/2-o(1)} l^{-1+\alpha/2}.                         \tag{3}
$$
确实取 $v=\lceil R^{\alpha/2+o(1)}l^{1-\alpha/2}\rceil$，把趋零指数的正损失选到足以使 $X_v\ge 2X_l$，这由 $X_l\le R^{o(1)}l^{2-\alpha}$ 及刚得的下界可行，且 $v\le R$。从外壳得 $g(l)\ge c X_v/v^3$ 即可。

其次按[加权轴点](weightaxis.md)取
$$
 M_l=\max_{1\le j\le l} j^{2q}g(j),\qquad
 p_l=\max\{j\le l:j^{2q}g(j)=M_l\},\qquad A_l=M_l^{1/(2q-s)} .
$$
则
$$
 \begin{aligned}
 p_l&\ge R^{-o(1)} A_l,\\
 \max_{1\le j\le l}j^{3/2} g(j)&\le R^{o(1)} A_l^{3/2-s},\\
 A_l&\ge R^{-o(1)} l(l/R)^{\alpha/(2-\alpha)} .
 \end{aligned}                                                       \tag{4}
$$
第一行用 (2)，第二行在 $A_l$ 两侧用 $g(j)\le\min(R^{o(1)}j^{-s},M_l j^{-2q})$。同样分段并用 $2q>3$ 得 $X_l\le R^{o(1)}A_l^{3-s}$，与滑动下界比较即得第三行。若 $A_l<1$，由 $M_l\ge g(1)>0$ 只需调整固定常数。

## 一条普通开迹两端的访问

置 $L=\lfloor R/8\rfloor$。取端点 $a,b$ 满足 $|a-b|=L$，对任意 $x$ 置 $d=\min(|x-a|,|x-b|)$，记
$$
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle,\quad P_{ab}(x)=H_{ab}(x)/G(a-b),\qquad
 c_0=\frac{(2q-3/2)\alpha}{2-\alpha}.
$$
下证
$$
 P_{ab}(x)\le
 \begin{cases}
 R^{c_0+o(1)}(1+d)^{-q-c_0},&d<L/4,\\
 R^{o(1)}d^{-q},&d\ge L/4 .
 \end{cases}                                                        \tag{5}
$$
第二行由[径向反射 (2)](radialcharge.md)及 $g(\lfloor d/4\rfloor)\le R^{-s+o(1)}$、$G(a-b)\ge g(R)$ 得到。$d=0$ 时 $P=1$。余下令 $|a-x|=d$，写 $G_i=G(i-x)$，所以 $G_b/G(a-b)\le R^{o(1)}$。

用[加权轴点的三角链](weightaxis.md#格点输入)，沿任意连接 $a,b$ 的链对 $\sqrt{H_{ij}(x)/(G_iG_j)}$ 求和。乘回公共系数后，
$$
 (d^{3/2}P_{ab}(x))^{1/2}\le\sum_{(i,j)}\sqrt{T(i,j)},\qquad
 T(i,j)=d^{3/2}\frac{G_aG_b}{G(a-b)}\frac{H_{ij}(x)}{G_iG_j}.
$$
从 $l=d$ 起加倍，末步截在 $R$，依次经 $w_l=x+p_l e_1$，最后接 $b$。

* 首段用径向反射，$H_{a,w_d}(x)\le Cg(p_d)p_d^{-q}$，因 $g(\lfloor p_d/4\rfloor)\le Cg(p_d)$ 由极大性成立，有界小半径调整常数。因此
$$
 T(a,w_d)\le R^{o(1)}d^{3/2}p_d^{-q}
 \le R^{o(1)}d^{-\tau}(R/d)^{c_0}.
$$
末步用 (4) 及 $q\le 2q-3/2$。
* 对相邻 $l\le l'\le2l$，有 $p_l\le p_{l'}$。由[同轴反射 (4)](weightaxis.md)保留远腿，
$$
 \frac{H_{w_l,w_{l'}}(x)}{G_{w_l}G_{w_{l'}}}
 \le\frac{C p_l^{-q}}{\sqrt{g(p_l)g(p_{l'})}}
 \le\frac{C l^q}{M_l}.
$$
故由 (4)，
$$
 T(w_l,w_{l'})\le R^{o(1)} l^q A_l^{3/2-2q}
 \le R^{o(1)}l^{-\tau}(R/l)^{c_0}.
$$
* 末段不要求 $p_R=R$。由 (4) 有 $p_R\ge R^{1-o(1)}$，$G_{w_R},G_b\ge g(R)$。径向反射给 $H_{w_R,b}(x)\le R^{-s-q+o(1)}$。故 $T(w_R,b)\le R^{3/2-s+s-q+o(1)}=R^{-\tau+o(1)}$。

对各段求和再平方即得 (5)。引入 $M_l$ 的好处是在换轴点时无需每层 $g(l)$ 都与 $X_l/l^3$ 相比。

## 分开两端消去内壳

若有固定 $u$ 满足
$$
 \frac{c_0}{\tau+c_0}<u<
 \frac{1+2\tau-5\alpha}{2-\alpha},                                  \tag{6}
$$
则有矛盾。右端小于一，取 $r=\lfloor R^u\rfloor$。如[正交合并 (2)](wiretest.md)，取 $a,a'=\pm r e_2,\ b,b'=Le_1\pm r e_3$。由 (5) 有
$$
 \sum_x P_{ab}(x)P_{a'b'}(x)
 \le R^{2c_0+o(1)}r^{3-2q-2c_0}+R^{3-2q+o(1)}=o(1).
$$
具体地，$|x|\le 2L$ 时两行可合用第一行的上界，两个端点集间任意跨组距离至少 $2r$。对于 $3/2<h=q+c_0<3$，两份 $(1+|x|)^{-h}$ 平移核的乘积和至多为跨组距离的 $3-2h$ 次幂乘常数。在各端半距内求单核和，再对余下区域按最近距离求双核和即得。$|x|>2L$ 时直接用第二行。

于是正交合并与 (3) 给出
$$
 C R^{-2q}\ge k(L)\ge
 g(2r)^2G(a-b)^2\exp(-o(1))
 \ge R^{-3\alpha-(2-\alpha)u-2s-o(1)} .
$$
这违反 (6) 的右侧。此处先固定所有端点用自由盒穷竭后的合并不等式，再让 $R$ 沿 (2) 的序列趋于无穷。临界性用于 (4) 所需的滑动红外以及 $1\le s\le3/2$，不把有序相包含在内。

## 指数

(6) 的开区间非空恰好是
$$
 (4+2\alpha)\tau^2+(2-10\alpha-3\alpha^2)\tau-3\alpha/2-6\alpha^2>0.
$$
当 $0\le\alpha\le21/100$，左端在 $\tau=2/5$ 时为 $1.44-5.18\alpha-7.2\alpha^2>0$，故 $b(\alpha)<2/5$。若 $t>3/2+b(\alpha)$，在 $b(\alpha)$ 和 $\min(2/5,t-3/2)$ 之间取 $\tau$ 即得矛盾。其余 $\alpha\ge 21/100$ 时，[加权轴点 (1)](weightaxis.md)已有
$$
 t\le\frac{7-2s+\sqrt{(7-2s)^2-12}}4
 \le\frac{4.58+\sqrt{4.58^2-12}}4<1.9 .
$$
这证明 (1)，没有使用普通或荷二二点的指数存在性。
