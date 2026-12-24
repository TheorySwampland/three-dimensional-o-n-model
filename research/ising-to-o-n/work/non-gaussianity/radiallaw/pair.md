# 两盒各自放大相反方向的荷和同点远二荷

**研究推导，待复核。** 采用[同号远腿](remote.md)的三维最近邻单位球面模型，固定有限 $N\ge3$，先取热力学极限。内半径 $r$ 为可积二荷纪录，$1<\rho<3/2$。外半径 $s$ 为宽二荷纪录，$3/2<\rho'<3$，$s/r$ 充分大。内盒 $I=Q_r$。外点 $w$ 满足 $a s\le |w|_\infty\le A s$，$0<a<A<\infty$ 固定。写
$$
       \epsilon=\frac{g(s)}{g(r)},\qquad
       J_*=b_s\epsilon=\frac{b_s}{g(s)}
                                 \left(\frac{g(s)}{\sqrt{g(r)}}\right)^2 .
$$
不需要 W。

## 结论

取 $0\le h_i\le1/(r^3 b_r)$，支于 $I$，$M=\sum_i h_i\Re z_i^2$。对任意固定端数至多 $n$ 的内表 $P$，用[一盒计价](charge.md#连续估计所用的矩)的 $W(P)$。存在与 $n$ 无关的 $c>0$ 使
$$
        \boxed{\quad
          0\le\langle \bar z_w^2 Z_P e^{tM}\rangle
                      \le C_n J_* W(P)\qquad (0\le t\le c).
                            \quad}                                  \tag{1}
$$
所有符号可同时共轭。相对[每根远腿分别计费](remote.md#结论)，同点时节省因子 $b_s/g(s)$。若实际外二荷有 $\langle z_0^2\bar z_w^2\rangle\asymp b_s^2$，且 $b_s/g(s)\asymp b_r/g(r)$，那么
$$
                    J_*\asymp \langle z_0^2\bar z_w^2\rangle/b_r .
$$
在轴向外点，前一比较由外端纪录自动成立。真比值可能更小时，本页未将 $J_*$ 继续压小。

## 两个镜像盒

取一个离 $I$ 的距离与 $s$ 同阶的坐标镜面，镜像盒记为 $I'$。两个盒内独立赋非负权 $h_i\le1/(r^3 b_r)$。以下 $z_i^+=z_i,z_i^-=\bar z_i$。对 $i\in I$ 取 $a_i=\epsilon^{-1/2}$，对 $i\in I'$ 取 $a_i=\epsilon^{1/2}$，令
$$
        Y_i^\pm=a_i^{\pm1} z_i^\pm,\qquad
        H=\frac12\sum_{i\in I\cup I'} h_i
                                  ((Y_i^+)^2+(Y_i^-)^2).
$$
用 $Y$ 标签表示两盒内任意表 $P$ 的乘积 $Y_P$。在各盒内独立按截断半径 $r$ 计算 $W(P)$ 再相乘，等于所有端合并按同一截断计价。则
$$
         \boxed{\qquad
            \langle e^{tH}\rangle\le2,\qquad
         0\le \langle Y_P e^{tH}\rangle\le C_n W(P)
                              \quad(0\le t\le c).\qquad}             \tag{2}
$$
此处 $H$ 可为复数，所写均值为实非负。

先说明[任意标号交换 (3)](charge.md#任意标号同时换表)对这些归一矩仍成立。全部角度展开仍有非负系数。对平面荷源配分，插入 $e^{u z_i^2}$ 是在相应右半平面变量 $p_i$ 上作 $\exp(u\partial_{p_i}^2)$，$u\ge0$。该算子保持右半平面稳定或给零。确实 $1+u\partial^2=(1+\mathrm i\sqrt u\partial)(1-\mathrm i\sqrt u\partial)$ 的两个因子各自保持稳定，因固定其它变量时非恒定多项式的对数导数在右半平面实部为正。对指数微分先取 $(1+(u/k)\partial^2)^k$，固定 $k$ 用[稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，再于真实球面积分送 $k\to\infty$。各次逼近都可由紧集一致极限传递。$\bar z_i^2$ 同理。所有标签另乘正数不改右半平面，交换证明余下部分逐字适用。

## 只检验三种有双荷的初值

只需要控制以下归一矩，从而可在过盒时少估几种六腿。

* 空表和任意两枚普通标签。
* 一枚孤立双荷。
* 一枚双荷、同盒内一枚反号标签，另有任意一枚普通标签。
* 两枚双荷，各自带同盒内一枚反号标签。若两中心跨盒，各枚辅助腿距自身双荷至少一、至多 $r$。

第一种初值在同盒内由零场界立得。跨盒两腿的普通二点至多 $C g(s)$，放大至多 $\epsilon^{-1}$，所以仍由 $D(r)^2$ 控制。第二种初值为零。其余在一盒内的情形也由零场界立得。跨盒时每盒净荷绝对值恰为一，只在两号相反时有非零初值。

对第三种，记内双荷点为 $x$，自家反腿为 $v$，距离 $l$ 截在 $[1,r]$，另一个盒的普通标签位置为 $y$。去掉 $a$ 的因子后初值为 $H_{vy}(x)=\langle z_x^2\bar z_v\bar z_y\rangle$ 或其共轭。[宽纪录的近远三点 (3)](../twoplane/regular.md#结论)给
$$
          H_{vy}(x)\le C g(s) B(l) .
$$
确实宽指数 $\rho'$ 的包络至多为 (2) 采用的 $\rho$ 包络。同点时用普通四腿配对。乘上 $\epsilon^{-1}$ 后上界至多 $C B(l) D(l) D(r)$。

对最后一种，两个盒中心分别为 $x,y$，反号辅助点分别为 $v,u$，距离分别为 $l,m$。写
$$
       J=\langle z_x^2\bar z_y^2 z_u\bar z_v\rangle,\qquad
       A=\langle z_x\bar z_y z_u\bar z_v\rangle .
$$
用[带背景六点三角 (2)](../../large-charge/labelexchange.md#三角不等式)，
$$
          G(x,y) J\le 2K(x,y)A+2H_{yv}(x)H_{xu}(y),
$$
其中 $G(x,y)=\langle z_x\bar z_y\rangle$，$K(x,y)=\langle z_x^2\bar z_y^2\rangle$。因为两盒正好沿坐标轴分离，由[宽纪录处的轴值比较](../twoplane/envelope.md#二荷纪录处的普通轴值)和[轴点邻域的差分](../../large-charge/endpointspread.md)，$G(x,y)\asymp g(s)$。又有 $K(x,y)\lesssim b_s^2$，普通配对给 $A\lesssim D(l)^2D(m)^2$。于是
$$
    \epsilon^{-1} J
        \lesssim g(r)\left[
             \left(\frac{b_s}{g(s)}\right)^2 D(l)^2 D(m)^2
                                      + B(l)B(m)\right] .
$$
由[单向比例 (1)](../twoplane/regular.md#结论)，对 $1\le j\le r$ 有
$g(j)b_s/g(s)\lesssim B(j)$。
在 $j\le l$ 乘 $(j/l)^{2\rho}$，因 $(j/l)^\rho B(j)\le B(l)$，得到
$$
         D(l)^2 b_s/g(s)\lesssim B(l).
$$
$m$ 处同理。两项故都至多是 $C B(l) B(m)D(l)D(m)$。这给最后一种初值。

## 连续估计仍闭合

在这些基表上假设原权上界两倍以及 $\langle e^{tH}\rangle\le2$。由[辅助偶极选择](charge.md#辅助偶极的选择)，各盒内朝盒内选辅助点，辅助偶极本身两枚 $a$ 因子正好相消。跨盒普通配对也已由前节首项估计，故原来的完整偶极分母不变。

核对[归纳过程](charge.md#从三端退到两端)。普通标签表用首项。不带辅助腿的孤立双荷用第二项。一枚带辅助腿的双荷抽走两个伙伴时，其中一个始终为自家反号辅助腿，故只用第三项。两个双荷的输出也必各有一枚同盒内的反号辅助腿，且长中心的辅助距不超过 $r$，故只用第四项。短普通端之间的配对改为用首项，避免对复权假设绝对值有界。故在所假设的区间内任意固定阶都有相应的权上界。

对所有基表的归一矩及对数配分求导，新增一枚 $Y$ 双荷，权仍按同一 $B$ 计。按两盒各用一次[新增双荷求和 (8)](charge.md#对实剂量积分)，首次到达法给出固定的实剂量区间。再用固定阶估计即得 (2)。

## 取一侧的二荷投影

令 $U=Z_P e^{tM}$，$U_2$ 为它在 $I$ 上总荷二的部分。反射 $\theta$ 含复共轭。将 $I'$ 上的权也取镜像。在 $\langle U_2\theta U_2\rangle$ 的每项，$I$ 的净荷为二，$I'$ 的为负二。把 $z$ 换成 $Y$ 使每项放大 $\epsilon^{-2}$。系数非负，故 (2) 给
$$
                  \|U_2\|_{\rm refl}^2\le C_n\epsilon^2 W(P)^2 .
$$
取垂直于 $w$ 最大坐标方向的镜面，在该坐标 $w_j/2$ 处反射。于是 $w$ 和 $I$ 分居两侧，且 $\|\bar z_w^2\|_{\rm refl}\lesssim b_s$，因外点与自身镜像相距 $|w_j|$。总荷配平和反射 Cauchy–Schwarz 即得 (1)。

特别地，对[直接远桥带一标记的指数 (2)](remote.md#直接远桥上有标记的指数)，取 $w'=w$，分母 $E_w^2$ 可换为 $J_*$。只需在该式的证明中改用 (1) 的空表情形。另有对任意整数 $p$ 的版本
$\|U_p\|_{\rm refl}\le C_n \epsilon^{|p|/2}W(P)$，只需按 $p$ 的符号选择两盒的放大方向。
