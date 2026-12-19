# 两组端口同时取零的代价

在有限铁磁 XY 图上任取两组不交端点，每组各用一个共同角，其余端点角固定为零。两组分别记作 $A,B$，净荷为 $X,Y$。沿用[单标签 Schur 补](schur.md)的零角分布，设
$$
 U=\operatorname{Var}X,\quad V=\operatorname{Var}Y,\quad
 c=-\operatorname{Cov}(X,Y),\qquad
 r=\frac{c}{\sqrt{(1+U)(1+V)}}.
$$
由端荷协方差的 Laplace 形式，$0\le c\le\min(U,V)$。下式中 $r<1$，端口总数和每组的耦合和均无需有界。

**定理。** 有绝对常数 $C$ 使
$$
 \boxed{\quad
 0\le \delta:=\log\frac{\Pr(X=Y=0)}{\Pr(X=0)\Pr(Y=0)}
 \le C\left[\log\frac1{1-r^2}
        +\frac{c}{(1+U)(1+V)}\right] .
 \quad}                                                           \tag{1}
$$
另有全范围的加法近似
$$
 \left|\delta-\frac12\log\frac1{1-r^2}\right|\le C .
                                                                    \tag{2}
$$

第一个界在交互很弱时仍趋零。尤其 $c\le1$ 时上界至多 $C c/[(1+U)(1+V)]$，允许一个或两个端口本身的曲率很大。取零指放开该组的**共同角**，保留组内的相对钉扎。[逐个放开](release.md)处理各个角分别放开时的量。

## 大相关区间

$\delta\ge0$ 已由[逐个放开的双定向公式](release.md#双定向与配对)证明，这一方向不需有限度数界。由端口的实根乘积，$\Pr(X=0)\asymp (1+U)^{-1/2}$；这也可用[多端相位界](phase.md)在一个方向上积分，高斯下界与弦长上界给出相同阶。

放开 $A$ 后 $Y$ 方差为 $V'$。当 $U>0$ 时，[Schur 估计](schur.md)给
$$
 0\le V-c^2/U-V'\le \frac{C}{1+U}\frac{c(U-c)}U\le C.
$$
又 $c^2/U-c^2/(1+U)\le1$，故
$$
 1+V'\asymp 1+V-c^2/(1+U)=(1+V)(1-r^2).
$$
应用单端零荷概率界于 $Y$ 及 $Y\mid X=0$，得到 (2)。$U=0$ 时 $X=0$ 几乎处处。若 $r$ 不小于某个固定正常数，(2) 即给 (1)。

## 弱相关时的混合子式

采用[齐次实稳定逼近](phase.md#应用到端点净荷)，将 $A,B$ 及其余标签分别并成三组。由 Helton–Vinnikov，清分母并归一化的端口概率母函数取第三变量为一后有形式
$$
 F(z,w)=\det(I+(z-1)P+(w-1)Q),\quad
 P,Q\succeq0,\quad P+Q\preceq I .
$$
这是因为非负坐标在双曲锥闭包内。$X,Y$ 为两个整数计数减去各自整数均值 $a,b$，$U=\operatorname{Tr}(P-P^2)$，$V=\operatorname{Tr}(Q-Q^2)$，$c=\operatorname{Tr}PQ$。取 $P,Q$ 的特征值 $p_i,q_j$ 和两个正交特征基间的坐标变换 $W$。

设 $u=z-1,v=w-1$。从
$$
 I+uP+vQ=(I+uP)(I+vQ)-uv P Q
$$
出发，左右分别乘上相应逆矩阵，用主子式展开及 Cauchy–Binet 得
$$
 F(z,w)=
 \sum_{|I|=|J|=k}(-uv)^k w_{IJ}
 \prod_{i\notin I}(1+u p_i)\prod_{j\notin J}(1+v q_j),
 \quad
 w_{IJ}=\prod_{i\in I}p_i\prod_{j\in J}q_j\,|\det W_{I,J}|^2 .
                                                                    \tag{3}
$$
这里对所有非负 $k$ 一并求和。等式作为多项式成立。固定 $k$ 后，$w_{IJ}$ 的和是 $P^{1/2} Q P^{1/2}$ 特征值的第 $k$ 个初等对称式，至多 $c^k/k!$。零阶项给出两边缘之积。

对 $|I|=k\ge1$，记
$$
 H_I=[z^a](1-z)^k\prod_{i\notin I}(1-p_i+p_i z),
 \qquad p_* = \Pr(X=0).
$$
有一致界
$$
 \frac{|H_I|}{p_*}\le
 \begin{cases}
 C/(1+U),&k=1,\\[1mm]
 (C\sqrt k)^k(1+U)^{-k/2},&k\ge2.
 \end{cases}                                                       \tag{4}
$$
第一式用[中心附近的一阶差分](schur.md#一个独立-bernoulli-条件化估计)，有界 $U$ 时直接用 $p_*\gtrsim(1+U)^{-1/2}$。第二式在 $U\ge k$ 时，对残余 Bernoulli 和作 Fourier 反演，其方差至少 $U-k/4\ge3U/4$，故
$$
 |H_I|\le C\int_0^\pi t^k e^{-c_0 U t^2}dt
 \le (C\sqrt k)^k U^{-(k+1)/2}.
$$
$U<k$ 时用 $|H_I|\le2^k$，增大绝对常数即可。另一组同理。

把 (4) 代入 (3)，取 $z^a w^b$ 系数并除以两边缘质量之积，再用 $k!\ge(k/e)^k$，
$$
 e^\delta-1\le
 \frac{C c}{(1+U)(1+V)}+\sum_{k\ge2}(C_1r)^k.
$$
$r\le1/(2C_1)$ 时右侧级数为 $O(r^2)$。所有有限逼近的边缘下界可统一使用实根乘积；事实上零角计数反演对称，除去中心单项式后特征函数为若干 $1-p(1-\cos t)$ 的积，$0\le p\le1/2$。零荷系数及导数均收敛，取极限并与大相关区间合用即得 (1)。

## 多块的精确累加

将两板各自分成若干块，先只在每一块内把角锁成一个共同角。逐块放开，每一对块的混合对数压强用 (1) 控制。这里的 $U,V,c$ 要在先前诸块已经放开其共同角的图上测量。由[双重望远镜化](release.md#一整板的望远镜化)，把这些上界相加控制的是两块组的交互压强，分母中保留的块内联结也必须相同。这一论证没有给出解开所有块内联结的累计代价。
