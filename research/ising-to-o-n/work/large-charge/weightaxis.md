# 用普通二点的加权最大值连接荷二反射估计

考虑三维零场最近邻铁磁 XY，$\beta=\beta_\chi$。先对各固定位置取自由盒热力学极限，以下量均取此全空间自由态。写 $z_x=e^{i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle,\quad
 g(n)=G(ne_1),\quad k(n)=K(ne_1),\quad
 X_n=\sum_{|x|_\infty\le n}G(x).
$$
定义
$$
 s=3-\limsup\frac{\log X_n}{\log n},\qquad
 u=3-\liminf\frac{\log X_n}{\log n},\qquad
 t=\liminf\frac{-\log k(n)}{2\log n}.
$$
所有指数均在 $n\to\infty$ 下取。由[临界反射下界](../os/reflection.md)，$1\le s\le3/2$，$s\le u\le5/3$。本页证明
$$
 \boxed{\displaystyle
 t\le\min\left\{
 \frac{7-2s+\sqrt{(7-2s)^2-12}}4,\quad
 \frac{3(3-u)}{2(3+s-2u)}
 \right\}.}                                                        \tag{1}
$$
只要普通磁化率的对数指数存在，即 $u=s$，就有 $t\le3/2$。这允许任意次幂修正。由[荷二增长判据](chargecriterion.md)和[四阶亏损界 (2)](chargegrowth.md)，此时 $t<3/2$ 给出非高斯重构子列，$t=3/2$ 时归一常值磁窗的四阶亏损 $d_n$ 满足
$$
 \liminf_{n\to\infty}\frac{-\log d_n}{\log n}=0.
$$
没有指数存在性时，(1) 也可与[径向上界](radialcharge.md)的 $(3-s^2)/(2-s)$ 取小。例如 $s=4/3$ 时，即使不知 $u$，第一项也把 $11/6$ 降至 $(13+\sqrt{61})/12$。

## 格点输入

用[两条单流开迹 (1)](twotrail.md)，有
$$
 \log\frac{2g(R)^2}{k(R)}
 \le C\sum_{x\in\mathbb Z^3}\left(\frac{H_{0,Re_1}(x)}{g(R)}\right)^2 . \tag{2}
$$
这里用的是两条独立的普通单流开迹。对每个 $x$，用[背景矩阵](../switch/background.md)给的三角不等式
$$
 \delta_x(a,b)=\left(\frac{H_{ab}(x)}{G(a-x)G(b-x)}\right)^{1/2}
 \le\delta_x(a,c)+\delta_x(c,b).
$$
具体地，$1-\delta_x(a,b)^2$ 是单位球内向量的 Gram 矩阵，给链上每个位置补一根独立正交分量使之单位化，相邻向量距离便是 $\sqrt2\,\delta_x$。同点多次出现时也按位置补分量。
由[径向反射界 (2)](radialcharge.md)及位置比较，
$$
 H_{ab}(x)\le C g(\lfloor r/4\rfloor)\sqrt{k(\lfloor r/4\rfloor)},\qquad
 r=\min(|a-x|_\infty,|b-x|_\infty),\qquad
 g(|v|_1)\le G(v)\le g(|v|_\infty).                                 \tag{3}
$$
$g,k$ 轴向不增。还需一条保留远端距离的比较。对 $1\le i\le j$，在 $x$ 的第一坐标向前 $i/2$ 处反射，有
$$
 H_{x+ie_1,x+je_1}(x)\le\sqrt{2 k(i)g(i)g(j)} .                       \tag{4}
$$
事实上荷二端的反射范数平方为 $k(i)$，其余两端的反射范数平方由[复配对上界](../sector/matching.md)控制为 $g(i)g(2j-i)+g(j)^2\le 2g(i)g(j)$。点面与键面反射都可用。把远端的 $g(j)$ 换成 $g(i)$ 会丢失下面所需的因子。

## 选点和半径控制

假设存在 $3/2<q<t$，于是 $\sqrt{k(j)}\le C_q j^{-q}$。取 $\sigma<s$ 略小于 $s$，$\nu>u$ 略大于 $u$，使 $0<\sigma<3/2,\ \nu<2$。则 $g(j)\le C_\sigma j^{-\sigma}$，$X_l\ge c_\nu l^{3-\nu}$。置
$$
 M_l=\max_{1\le j\le l}j^{2q}g(j),\qquad
 p_l=\text{最后一个达到最大值的 }j,\qquad
 A_l=(M_l/g(1))^{1/(2q-\sigma)} .
$$
$p_l$ 不减，$A_l\ge1$，$c A_l\le p_l\le l$。对 $1\le j\le l$，
$$
 g(j)\le C\min\{j^{-\sigma}, A_l^{2q-\sigma}j^{-2q}\}.
$$
从而在 $A_l$ 分段求和得到
$$
 X_l\le C A_l^{3-\sigma},\qquad
 \sum_{j=1}^l j g(j)\le C A_l^{2-\sigma},\qquad
 \max_{1\le j\le l}j^{3/2}g(j)\le C A_l^{3/2-\sigma}.                 \tag{5}
$$
第一式用到 $2q>3$，即使 $A_l>l$ 也成立。由 $X_l$ 的下界以及[临界反射式 (2)](../os/reflection.md)
$$
 1\le C l g(l)\sum_{j=1}^l j g(j)
 \le C l^{1-2q} A_l^{2q+2-2\sigma},
$$
分别得到
$$
 l\le C A_l^\gamma,\qquad
 \gamma=\min\left\{\frac{3-\sigma}{3-\nu},\
                         1+\frac{3-2\sigma}{2q-1}\right\}.           \tag{6}
$$
此处的反射下界用到了临界磁化率发散，$s\ge1$ 用到了临界红外界。常数可依赖所选指数和固定模型，与所有半径和点位无关。

## 连接两端

以下证明
$$
 q(2-\gamma)>3/2                                                     \tag{7}
$$
不可能。固定 $s<v<\min(q,3)$，沿 $R^v g(R)$ 的无穷多个上纪录取 $R$。这些纪录趋于无穷，否则位置比较给 $X_R\le C R^{3-v}$，违反 $s<v$。在这些半径 $p_R=R$，且 $g(\lfloor c R\rfloor)\le C_c g(R)$ 对固定 $0<c<1$ 成立。

令 $a,b$ 为 $0,Re_1$，对给定 $x$ 交换次序使 $r=|a-x|_\infty\le |b-x|_\infty$。当 $r\ge R/4$，由 (3) 与纪录性质直接有
$$
 H_{ab}(x)/g(R)\le C r^{-q}.
$$
$r=0$ 的比值为一。以下取 $1\le r<R/4$。记 $G_a=G(a-x),G_b=G(b-x)$，有 $G_b\le Cg(R)$。从 $l=r$ 起连续加倍，末次截在 $R$，每层用同一条射线的点 $w_l=x+p_l e_1$，按 $a,w_r,\ldots,w_R,b$ 的顺序用三角不等式。对链的每一段 $(i,j)$ 记
$$
 T(i,j)= r^{3/2}\frac{G_a G_b}{g(R)}\delta_x(i,j)^2 .
$$
因此
$$
 \left(r^{3/2} H_{ab}(x)/g(R)\right)^{1/2}\le\sum_{(i,j)}\sqrt{T(i,j)} .
$$

第一段由 (3) 及 $g(\lfloor p_r/4\rfloor)\le C g(p_r)$ 得
$$
 T(a,w_r)\le C r^{3/2}p_r^{-q}\le C A_r^{3\gamma/2-q}.
$$
上述 $g$ 的比较由 $p_r$ 的最大性直接得到，$p_r<4$ 时放大常数即可。若后一层为 $l'$，则 $l\le l'\le2l$，由 (4)
$$
 \delta_x(w_l,w_{l'})^2
 \le C\frac{p_l^{-q}}{\sqrt{g(p_l)g(p_{l'})}}
 = C\frac{p_{l'}^q}{\sqrt{M_l M_{l'}}}\le C\frac{l^q}{M_l}.
$$
这里没有要求 $p_{l'}/p_l$ 有界。由 (5)、(6) 和 $r\le l$，
$$
 T(w_l,w_{l'})\le C A_l^{3/2-\sigma} l^q/M_l
                 \le C A_l^{3/2-q(2-\gamma)} .
$$
末段由 (3) 得 $H_{w_R,b}(x)\le C g(R)R^{-q}$，故
$$
 T(w_R,b)\le C r^{3/2}G_a R^{-q}/g(R)
 \le C A_R^{3/2-\sigma} R^q/M_R
 \le C A_R^{3/2-q(2-\gamma)} .
$$

因 $1\le\gamma<2$，(7) 蕴含 $q>3\gamma/2$，这里用 $\gamma(2-\gamma)\le1$。所以各段上界均至多 $C l^{-\epsilon}$，其中 $\epsilon>0$ 固定。开方后二进求和再平方，得到 $H_{ab}(x)/g(R)\le C r^{-3/2-\epsilon}$。距离为 $r$ 的点至多 $C(1+r)^2$ 个，故 (2) 右端沿这些纪录一致有界。这迫使 $k(R)\ge c g(R)^2$，同 $\sqrt{k(R)}\le C R^{-q}$ 和 $R^v g(R)\to\infty$ 矛盾。

## 取指数极限

因 (7) 不成立，令 $\sigma\uparrow s,\ \nu\downarrow u$ 后同时有
$$
 q\left(1-\frac{3-2s}{2q-1}\right)\le\frac32,\qquad
 q\left(2-\frac{3-s}{3-u}\right)\le\frac32.
$$
第一式即 $2q^2-(7-2s)q+3/2\le0$，第二式中 $3+s-2u>0$。令 $q\uparrow t$ 得 (1)。$t\le3/2$ 时 (1) 自动成立。

这个论证给出的是指数上界。即使 $u=s$，仍不能把 $t\le3/2$ 改成严格小于，也没有排除普通磁化率的对数指数振荡。
