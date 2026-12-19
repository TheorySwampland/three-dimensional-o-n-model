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

## 一侧端口的曲率损失

假设 $V\le C_0$，另一侧 $U$ 可任意大。记
$$
 \Delta U=U-\operatorname{Var}(X\mid Y=0).
$$
则
$$
 \boxed{\qquad
 0\le\delta\le C(C_0)
 \left[\frac{\Delta U}{1+U}+\frac{c}{(1+U)^2}\right].
 \qquad}                                                        \tag{5}
$$

若 $V=0$ 结论显然，否则由[端口释放的 Schur 补](schur.md)，$c^2\le V\Delta U$。当 $U$ 有界时，(1) 已给所需估计，因为 $V$ 有界使 $r$ 一致远离一。以下令 $U$ 充分大。

仍在 (3) 的有限逼近计算，记
$$
 \varphi(t)=e^{-\mathrm i a t}F(e^{\mathrm i t},1),\qquad
 q_*=\Pr(Y=0),\qquad
 h_j=\frac{[w^b](1-w)\prod_{k\ne j}(1-q_k+q_k w)}{q_*}.
$$
有 $q_*\gtrsim_{C_0}1$，所以 $|h_j|\le C(C_0)$。对第一组 $|I|=1$ 的系数利用反号对称性保留首项。置
$$
 B_U=\frac1{p_*}\int (1-\cos t)\varphi(t)\,\frac{dt}{2\pi}\le C/U.
$$
利用实部公式
$$
 \operatorname{Re}\frac{1-e^{\mathrm i t}}{1-p_i+p_i e^{\mathrm i t}}
 =\frac{(1-2p_i)(1-\cos t)}
        {1-2p_i(1-p_i)(1-\cos t)}
$$
得一致展开
$$
 \frac{H_{\{i\}}}{p_*}=(1-2p_i) B_U+O(U^{-2}).                    \tag{6}
$$
确实，$|t|\le\pi/2$ 时分母至少为 $1/2$，替换为一的被积误差至多 $C t^4 |\varphi(t)|$。用 $|\varphi(t)|\le e^{-c_0Ut^2}$ 并归一化即得所需阶。余弧上将一个因子直接从乘积删去，残余方差仍至少 $U-1/4$，故只有指数小的误差。这样也处理 $p_i=1/2$ 时可能出现的表观分母零点。

写 $W_{ij}^{(1)}=w_{\{i\},\{j\}}$。由 (3) 先取第二组的零荷，再看第一组的中心化特征函数之差
$$
 \mathbb E[e^{\mathrm i tX}\mid Y=0]-\varphi(t).
$$
其在零处的二阶导数为 $\Delta U$。子式中 $k\ge3$ 不贡献，$k=2$ 项的绝对值之和在求导后至多 $C(C_0)c^2$，因为 $(1-e^{\mathrm i t})^2$ 已用完两个导数，且另一侧系数至多 $4/q_*$。$k=1$ 项用同一个实部分式，得到
$$
 \Delta U=-\sum_{ij}W_{ij}^{(1)}(1-2p_i)h_j+O_{C_0}(c^2).
$$
因此把 (6) 代回 $e^\delta-1$，一阶子式贡献为 $B_U(\Delta U+O_{C_0}(c^2))+O_{C_0}(c/U^2)$。所有 $k\ge2$ 的贡献由 (4) 合计至多 $C(C_0)c^2/U$。先取逼近极限，再用 $c^2\le V\Delta U$，即得 (5)。这里不需要逐个高阶子式的符号。

## 两面随机释放的分片误差

采用[分片接线](../walsh/finite/block.md)及[预留固定点](../walsh/finite/anchor.md)的记号，$d_l$ 是相距 $l$ 的两层全固定时的单位面积交互，$d_l^{(b)}$ 只在每个边长 $b$ 方片内接线，片的共同角都自由，$s_l$ 为单位面积端角曲率。对 $n\ge32$、$l\ge2$、$1\le b\le n$，有

$$
 \boxed{\quad
 0\le d_l-d_l^{(b)}
 \le C_\beta \frac{\log^2(2n)}{b}\,s_l
    +\frac{C_\beta}{n^2}\,[1+\log(1+n^2s_l)].
 \quad}                                                          \tag{7}
$$

相对于单侧随机排序，这里使用 (5) 后再给另一面独立排序。下面保留尾部端点及极限的具体含义。

按[两组端点比较](../walsh/finite/block.md#两组端点)，只须在一面 $A$ 接线后估计放开各片公共角在另一面 $B$ 全钉和完全自由两种条件下的对数代价差，再将两面交换一次。此时 $B$ 的端点仍逐个普通格点处理。设横向周期边长 $Lb$，$M=(Lb)^2$，令 $d=\lceil n/b\rceil$，取 $L$ 为 $d$ 的偶数倍。给 $A$ 面保留间距 $d$ 个粗格的固定点 $q=L^2/d^2\asymp M/n^2$ 个。只需处理 $b\ge C_\beta\log^2(2n)$ 的情形，否则直接用 $0\le d_l^{(b)}\le d_l\le 2\log(2)s_l$。在所需范围内，每个尚未释放的非预留点 $i$ 的 $U_i$ 即使在 $B$ 自由时也至少为 $c_\beta b/\log(2n)$，见[二维粗面上的固定点](../walsh/finite/anchor.md#粗面上的固定点)。用
$$
 \gamma=C_\beta\log(2n)/b
$$
统一放大 $(1+U_i)^{-1}$。

对 $A$ 的非预留点均匀随机排序，释放至非预留点最多余 $q$ 个。对 $B$ 的全部普通点另独立随机排序，暂只释放到余 $q$ 个。设某一步尚存的粗端点集为 $E$，其中可释放者 $r$ 个；另一面尚存 $s$ 个普通点，集合为 $F$。每一对释放的混合对数代价用 (5) 估计。其 $V_j$ 有统一界，因为改变普通点角的二阶曲率不超过该点邻边强度之和。设 $T$ 为两整层全固定的总端角曲率。

* 对第一项，固定 $A$ 的次序及当前待释放的 $i$，求和 $B$ 的释放步骤。$\Delta U$ 恰是 $U_i$ 的逐次下降，故总和至多 $U_i(E,B)-U_i(E,\varnothing)$。对所有 $i\in E$ 求和至多 $T$，因为[对角改变量](release.md#一整板的望远镜化)不超过全部条目的改变量，而剩余两组的总曲率由重新钉扎 $A$ 放大至 $T$。下一点均匀给出 $T/r$。故第一项的期望总和至多 $C\gamma T\log(2n)$。
* 对第二项，给定 $E,F$，两边的下一点独立均匀，故 $c_{ij}$ 的条件期望至多 $T/(rs)$，因为 $\sum_{i\in E,j\in F}c_{ij}$ 是剩余两组的总曲率。两个调和和均为 $O(\log(2n))$，所以第二项的期望总和至多 $C\gamma^2T\log^2(2n)$。

所留的 $q$ 个普通点与先前全部粗点的混合代价至多 $C_\beta q$。事实上把两重和先对粗点望远镜化，每个普通点的单次释放对数代价在 $[0,2d_*J_*]$ 中，这里 $d_*,J_*$ 为普通点的度与边强上界。最后最多 $2q$ 个粗点相对于整面 $B$ 的代价由[多端行列式估计](../walsh/finite/block.md#两组端点)控制在 $Cq+q\log(1+T/q)$。这里 $B$ 始终是同一物理图中的点，完全自由只表示其角不再固定，不删去普通边。

合并、除以 $M$，并沿用[分片接线的横向极限](../walsh/finite/block.md#大纪录平板)和[预留点论证](../walsh/finite/anchor.md)将周期边界换为自由横截面，即得 (7)。在 $b\ge C_\beta\log^2(2n)$ 上第二项 $\gamma^2\log^2(2n)$ 已被第一项 $\gamma\log(2n)$ 吸收。因而若取 $b$ 为略大于 $\log^2 n$ 的片长，强扭转时两组局部接线仍保留主要中性压强的上界问题。尚未控制 $d_l^{(b)}$ 本身。
