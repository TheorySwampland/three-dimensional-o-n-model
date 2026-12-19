# 半整数样本附近的短区间

沿用[半步采样](sampling.md#在半步处采样)。不假设对数配分已去掉任何对数因子。在各边同阶的三维自由柱，横截面大小 $A=O(L^2)$，取半长 $L$，由[端部上界](../center.md)及凸性，
$$
 |f_L(x+\mathrm i y)|\le C_0 e^{M_L|x|},\qquad |x|\le L/2,\qquad
 M_L=C\log^2(2L).                                                     \tag{1}
$$
以下允许每个两层测试分别取常数。若存在 $0<\delta_L\le 1/8$ 满足
$$
 M_L(1+\log(1/\delta_L))=o(L),                                       \tag{2}
$$
且有
$$
 |f_L(a+\mathrm i y)|\le C_0,\qquad
 a\in\mathbb Z+1/2,\quad |a|\le L/4,\quad |y|\le\delta_L,             \tag{3}
$$
那么 $f_L$ 的任一局部一致极限为常数，且这些函数在每个固定紧集上最终一致有界。因而若 (3) 对[一步插入](layer.md#一步插入)中的两层测试成立，普通精确中心的任一局部聚点在柱方向平移不变。这里的新增条件仅在于 $0<|y|\le\delta_L$。例如，可取 $\delta_L=\exp(-L/\log^3(2L))$。

## 带短线段的半圆

以下给出定量估计。写 $m=\lfloor L/4\rfloor,R=2m,\delta=\delta_L$，
$$
 u(z)=\log^+(|f_L(z)|/C_0).
$$
在右半圆 $\Re z>0,|z|<R$ 中，$u$ 次调和，在直径及每条短线段 $I_a=a+\mathrm i[-\delta,\delta]$ 上为零，其中 $a=1/2,3/2,\ldots,m-1/2$。用右半圆 Green 函数
$$
 G(z,w)=\log\left|\frac{z+\bar w}{z-w}\right|
       -\log\left|\frac{R^2+zw}{R^2-z\bar w}\right|,
 \qquad
 V(z)=\sum_a a\int_{-\delta}^{\delta}G(z,a+\mathrm i t)\frac{dt}{2\delta}.
$$
$G$ 是圆盘 Green 函数减去极点关于虚轴反射后的 Green 函数，故非负，在半圆边界为零。$V$ 连续且在线段之外调和。取
$$
 d_m=2m-\frac2{R^2}\sum_a a^2\asymp m.
$$
有下列同一主项的上下界，其中 $x=\Re z$，
$$
 V(z)\le x\,[d_m+C(1+\log(1/\delta))]\qquad
              (z\in\textstyle\bigcup_a I_a),                           \tag{4}
$$
$$
 V(z)\ge x d_m-C_K\qquad(|z|\le K,\ x\ge0,\ m\ge 4K+4).                 \tag{5}
$$

先证 (4)。若 $z=x+\mathrm i y\in I_x$，第一项关于 $a\ne x$ 的贡献至多 $a\log((x+a)/|x-a|)$。函数
$$
 g_x(s)=s\log\frac{x+s}{|x-s|},\qquad
 g_x''(s)=\frac{4x^3}{(x^2-s^2)^2}
$$
在奇点的两侧凸。因此除掉 $a=x$ 的格子后，每个中点值都至多为该单位格内的积分。而 $a=x$ 时的贡献至多 $x(\log(3x/\delta)+1)$，因为分子至多 $3x$，$\log(1/|y-t|)$ 的均匀平均在 $y=0$ 处最大。奇点格上的积分至少为 $x\log(2x)$，由 $x+s\ge x$ 和 $|x-s|\le1/2$ 得到。故第一部分至多
$$
 \int_0^m g_x(s)\,ds+x(2+\log(1/\delta))\le
 2mx+x(2+\log(1/\delta)).
$$
末步用积分值 $mx+\tfrac12(m^2-x^2)\log((m+x)/(m-x))$ 及
$\operatorname{arctanh}(v)\le v/(1-v^2)$。

第二个对数在 $y=t=0$ 处至少是 $2xa/R^2$，其关于 $y,t$ 的一阶导数此处为零，二阶导数在 $|y|,|t|\le\delta$ 上为 $O(R^{-2})$，因为 $x,a\le R/2$。故加权求和后的误差为 $O(1)$，能被 (4) 的误差吸收。

对 (5)，只保留 $a>2K+2$ 的非负 Green 函数。对数展开给出
$$
 aG(z,a+\mathrm i t)=2x-2x a^2/R^2+O_K(a^{-2}+R^{-2}).
$$
确实，第一项取 $z/(a+\mathrm i t)$ 和 $z/(a-\mathrm i t)$ 的展开，二次项系数之差为 $O(a^{-3})$。第二项同理展开 $z(a+\mathrm i t)/R^2$ 和 $z(a-\mathrm i t)/R^2$。误差求和有界，得 (5)。

令 $D=d_m+C(1+\log(1/\delta))$，$C$ 取成 (4) 中的常数。在线段及半圆边界，$u(z)\le M_L(x-V(z)/D)$。右边在去掉线段后调和，故由最大值原理，在右半圆内也有此界。于是对任一固定 $K$，
$$
 \sup_{|z|\le K}u(z)\le C_K\frac{M_L(1+\log(1/\delta_L))}L .
$$
左半圆直接用 $f_L(-z)$。由 (2) 右边趋于零，正规族极限是整个平面上有界的整函数，必为常数。按[两层恢复](layer.md#从两层恢复任意厚度)完成平移结论。

## 再用半步采样

实际上对 (1) 的 $M_L=C\log^2(2L)$，(2) 可放宽至
$$
 M_L\log(1/\delta_L)\le \tfrac15 L\log L.                               \tag{6}
$$
取 $r=\lfloor L^{1/3}\rfloor$，$K=3r M_L$。在 (5) 可取 $C_K=C(1+K)^2$。确实，删去的 $O(K+1)$ 项主项每项 $O(K+1)$，其余项的展开误差之和至多
$$
 C(1+K)^3\sum_{2K+2<a<m}(a^{-2}+R^{-2})\le C'(1+K)^2 .
$$
在 (4) 的方括号内，按原证明可取 $d_m+C+\log(1/\delta)$，对数系数恰为一。因此当 $|z|\le K$，用 $d_m/L\to 11/24$ 及 $M_L(1+K)^2/L\to0$ 得
$$
 u(z)\le |x|\tfrac12\log L+o(1).
$$
令 $\widehat f_L(z)=f_L(z)e^{z^2/r}$。则 $|x|\le r$ 时
$$
 |\widehat f_L(x+\mathrm i y)|\le 2C_0\exp\big((1+\tfrac12\log L)|x|\big).
$$
当 $|z|\le K$ 用前式，当 $|z|>K$ 则 $y^2/r\ge M_L r$，直接用 (1)。半整数样本中另有 $e^{a^2/r}\le e^{|a|}$。

在[采样证明](sampling.md#数据给出的实轴极限)中令 $r_L=r$，$B_L=1+\tfrac12\log L$，则 $e^{B_L/2}/r_L\to0$。级数取极限时，采样的附加因子至多 $e^{|a|}$，由阶乘分母仍可逐项收敛。每个固定 $a$ 的附加因子趋于一，所以极限级数 (4) 及其指数型上界完全不变。其余步骤不变，仍得全部半整数读数在每个中心局部极限中相同。

## 有限阶的版本

例如取 $p_L=\lceil 20 M_L^2/\log L\rceil$。若每个正负半整数 $|a|\le L/4$ 上
$$
 \left|f_L^{(j)}(a)/j!\right|\le C_1 e^{j b_L},\qquad
 b_L=\frac{L\log L}{20M_L},\qquad 1\le j<p_L,                          \tag{7}
$$
则 (3)、(6) 同时成立。取
$$
 \log(1/\delta_L)=b_L+\log 8+2 M_L L/p_L .
$$
由定义可见 (6) 成立，Taylor 多项式由几何级数控制，剩余项按半径一的 Cauchy 估计至多 $2C_0 e^{M_L L/2}\delta_L^{p_L}$。因此只需 $O(\log^3(2L))$ 阶，允许第 $j$ 阶的增长因子为 $\exp(cjL/\log(2L))$，其中 $c>0$ 足够小。这里只需要各指定矩阵元上的导数界。

## 真实转移的局部读数

令 $T=U C_B U$，$C_B$ 为截面各点核的张量积，$U$ 为层内半权乘子。写 $C_B^{1/2}U=W T^{1/2}$，$W$ 是酉算子，因为左右因子单射且像稠密。设
$$
 \widetilde T=C_B^{1/2}U^2 C_B^{1/2}=WTW^*,\quad
 \alpha_y(M)=\widetilde T^{\mathrm i y} M\widetilde T^{-\mathrm i y}.
$$
以 $M'=W^* M W$ 作[半步采样](sampling.md#在半步处采样)，记 $f_L^M$。直接计算得
$$
 f_L^M(a+\mathrm i y)=f_L^{\alpha_y(M)}(a).
$$
若 $M$ 只作用在 $S\subset B$，在半整数 $a$ 处有真实逐点界
$$
 |f_L^M(a)|\le e^{2\beta|S|}\|M\| .                                    \tag{8}
$$
事实上 $v_x=C_S^{1/2}\delta_x$ 是范数 $e^{\beta|S|/2}$ 的核向量，可先从连续正定核的特征展开定义，再将 $\langle v_x,Mv_y\rangle$ 除以 $C_S(x,y)\ge e^{-\beta|S|}$，便是实际相邻两层的插入。对其余点核保持原状。故 (3) 可由实时间演化的局部分解推出，例如若
$$
 \alpha_y(M)=\sum_S M_S(y),\qquad
 \sum_S e^{2\beta|S|}\|M_S(y)\|\le C_M
$$
在所需时间区间一致成立。也可只对 (7) 的有限阶导数作此类控制。

作为比较，若 $\log\widetilde T$ 是每项支撑不超过 $s$ 点、每点涉及项的范数和至多 $J$ 的有界局部相互作用之和，则 $j$ 次对易只有每次与已有支撑相交的项参与，支撑总大小至多 $|S_0|+js$，所有项范数和至多
$$
 \|M\|(2J)^j\prod_{k=0}^{j-1}(|S_0|+ks).
$$
这里 $M$ 支在 $S_0$。此时 (8) 给 (7)。真正的球面转移的对数含无界高角频，且不能直接由单步分解断言其为有限程相互作用。本文尚未对该转移证明 (3) 或 (7)。
