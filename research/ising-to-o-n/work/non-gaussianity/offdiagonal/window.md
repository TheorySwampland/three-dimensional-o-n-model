# 分离的二次标记允许普通磁窗经过

**研究推导，待复核。** 取[宽二荷纪录](../tensor/apply.md#结论)的三维球面模型，$N\ge3$ 固定，$3/2<\rho<3$，$B(R)\lesssim b_R$，记
$$
       B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\qquad
       D(d)=\sqrt{g(\lfloor d/4\rfloor)} .
$$
记号 $X_R$ 表磁化率盒和。所有位置在固定倍数盒内，$R$ 大，先取热力学极限，或在充分大的偶周期图上使用极限上界。磁腿用实际权 $f_x$，满足
$$
             0\le f_x\le C/(R^3\sqrt{g_R}).
$$
固定数目 $j$ 的标记位于不同点 $x_i$，$d_i$ 为到最近其它标记距离，截到 $[1,R]$。二次标记在一个平面取 $z^2,\bar z^2$，$z$ 为两个实际实分量组成的复坐标。以下先不假设 W。

## 结论

每一枚普通磁腿都是非负窗 $f$ 上的 $z_f$ 或 $\bar z_f$，各窗可不同，零场带号关联记为 $C(P)$。则对固定普通腿数 $l$，
$$
        \boxed{\qquad 0\le C(P)
                    \le C_{j,l}\prod_{i=1}^j B(d_i).\qquad}          \tag{1}
$$
各 $d_i\ge\eta R$ 时，若将一枚普通腿限制在边长 $\epsilon R$ 的任一格盒，$\epsilon R\ge1$，右端还可乘 $C_\eta\epsilon^{3-\rho}$。这里用到每个普通窗的逐点上界。

换用[实色多桥](../polar/batch.md)中的 $X,Y,Z$ 三个带 $\sqrt2$ 的实色及 $D_x=(Y_x^2-Z_x^2)/2$。对任意固定 $t\ge0$，在原始物理图有
$$
   0\le
      \left\langle e^{tX_f}X_f^{2a}Y_g^{2b}
                              \prod_i D_{x_i}\right\rangle
          \lesssim_{a,b,j,t}\prod_i B(d_i),\qquad 0\le g\le C f.     \tag{2}
$$
$X_f^{2a}$ 也可由对 $s=t^2/2$ 的有限次导数替代，导数作用在指数的期望上。对于各自支撑互离的标记窗，**无需**它们与普通磁窗互离。假设 W 后，按相应格点单位求和，(2) 的极限由[磁链公式](../tensor/apply.md#结论)及纯张量的分离极限给出，允许在固定 $t$ 上逐磁阶取极限。没有声称两枚二次标记相碰时可积。

## 把窗当作单腿

[标签交换](../../large-charge/labelexchange.md)可以逐枚输入非负普通窗。一种做法是每枚普通窗引入一个单独单位球面点，向 $j$ 的边强为 $\delta f_j$，只在新点放一枚普通腿并乘 $N/\delta$。对新点积分，令 $\delta\downarrow0$ 就给原窗。交换时同一枚标签在两表间总共出现一次，冻结相同标签时各表保留一份，缩放因子始终一致。因此可先在有限图交换，再传到所用极限。

现为普通窗标签定权一。在[辅助偶极递推](../twoplane/envelope.md#分离多点)中，除了不同空间中心的普通配对，需检查
$$
 \begin{aligned}
         F_{xf}&\lesssim\sqrt{g_R},\qquad F_{fh}\lesssim1,\\
         H_{fh}(x)&\lesssim b_R,\qquad
         H_{yf}(x)\lesssim\sqrt{g_R}\,B(s),
                       \qquad s=|x-y|_\infty\vee1\le C R .
 \end{aligned}                                                       \tag{3}
$$
这里 $H_{uv}(x)=C(2x-u-v)$。前三项由行和、[普通增长](../twoplane/regular.md#结论)和[一访盒上界 (2)](../twoplane/average.md#结论)。最后一项不能仅靠把较近的磁腿当作孤立普通腿处理。

平移 $x=0$。$s$ 取大整数，用[最先倍增的轴距 (5)](../twoplane/envelope.md#分离多点)选 $r\ll s$，记 $A=g(r)$，$B(r)\sqrt{g(s)/A}\lesssim B(s)$。在 $r\le |z|_\infty\le 11r/10$ 的轴点邻域取至少 $c r^3$ 个 $G(z)\gtrsim A$ 的点，见[远端平均](../twoplane/average.md#从近端换到一座可平均的盒)。由[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，$H_{yz}(0)\lesssim B(r)\sqrt{g(s)A}$。按三角式从 $y$ 换到 $z$，对这些 $z$ 平均，
$$
   \sum_{|u|\le C'R} H_{yu}(0)
       \lesssim \frac{g(s)}{A}
                   \operatorname{av}_z\sum_{|u|\le C'R} H_{zu}(0)
                    + X_R B(r)\sqrt{g(s)/A}.
$$
在 $|u|\le64r$，用盒上界对 $z,u$ 一起求和再除以 $r^3$，至多 $C X_r B(r)$。在更远的二进壳上用[远端平均 (1)](../twoplane/average.md#结论)，总计至多 $C B(r)\sum_{l\le C''R} l^3 g(\lfloor l/4\rfloor)$，这里 $l$ 二进。由[轴值和比较](../../large-charge/tensorhardy.md#轴值和与盒内和)或普通增长，后者至多 $C X_R B(r)$。合并并用 $g(s)\le A$ 即得 (3)。有界 $s$ 直接抽普通配对。

现在沿[逐腿权原证明](../../large-charge/tensorhardy.md#从标签交换到逐腿权)对双荷递推。窗可以在每一步留为普通孤腿，普通配对用 (3) 第一行。只剩一枚双荷时，若其辅助距离为 $r_i$，$A_i=g(r_i)$、$V_i=b_{r_i/64}$，原证明给有辅助腿的双荷权 $V_i$，无辅助腿的双荷要另赚 $D(d_i)/\sqrt{A_i}$。核对含窗的三点时应在原证明的**初步估计**中使用 $V_i$，再由交换给出额外因子。

* 两个伙伴均为窗时可用 $C b_R\lesssim V_i$。
* 一个伙伴为窗，另一个为本中心的辅助腿，(3) 末式给 $C\sqrt{g_R}B(r_i)$。若为其它中心的腿，距离 $s$ 至少为两中心间距的一半，用 $C\sqrt{g_R} B(s)$ 即可。为使这里用的平滑量和原权完全一致，可以在全过程中将 $V_i$ **放大到 $C B(r_i)$**。在其它中心的情形，$\sqrt{g_R}$ 至多为该伙伴的孤腿权乘常数，在本中心时至多为 $C\sqrt{A_i}$。短中心情况只需普通配对。

放大后仍有 $B(r_i)D(d_i)/\sqrt{A_i}\lesssim B(d_i)$。其余递推包括双辅助腿反射、冻结同名标签和消分母均不变。由此得到 (1)。

## 排除一枚磁腿碰到二次标记

固定 $\eta>0$，各中心距至少 $\eta R$。按上述方法给中心选的每个 $r_i$ 也至少是 $c_\eta R$，因为[纪录上的固定倍率比较 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)及[最先倍增的选择](../twoplane/envelope.md#分离多点)给一致的试探次数上界。事实上若经过 $a$ 档，则 $g(r_i)\ge C_*^a g(r_0)$，而 $g(r_i)\lesssim(R/r_i)^\rho g_R$，$C_*>16^{2\rho}$。

令 $f'$ 为限制到边长 $\epsilon R$ 的窗。由 (3) 的行和证明，$F_{xf'}\lesssim \epsilon^{3-\rho}\sqrt{g_R}$，且 $F_{f'h}\lesssim\epsilon^3$。对 $H_{f'h}(x)$，设一枚普通端 $u$ 位于限制盒，$s=|x-u|\vee1$。前节 (3) 末式对另一窗求和后给 $C\sqrt{g_R}B(s)$，再用 $B(s)\lesssim b_R(R/s)^\rho$ 即得 $C\epsilon^{3-\rho}b_R$。对 $H_{yf'}(x)$，$y$ 为所需辅助或另一中心点时 $|y-x|\ge c_\eta R$，由[固定远端 (3)](../twoplane/regular.md#结论)给 $H_{yu}(x)\lesssim_\eta g_R B(s)$ 于 $s\le R$，其余 $s$ 由分离估计控制。故也可乘 $C_\eta\epsilon^{3-\rho}$。在递推两表间只有一份限制标签，它最终恰在一个普通配对或三点中使用，故只需一次这一小量。这就证明了 (1) 的加强。

## 实场与格距极限

在实配对展开中，$D$ 在 $Y$ 臂上取一，在 $Z$ 上取负一，在 $X$ 上取零。含 $D$ 的闭圈只在偶数枚时有贡献，系数二。因而 (2) 的各磁阶均非负，且把 $X$ 全换成 $Y$ 只会增大每个读数。对换过后的定阶式，将 $Y$ 和 $D$ 展开在同一平面的正负荷上，系数非负，使用 (1)。

说明指数级数的尾部。固定正负二荷表，共有 $q=2j$ 枚普通标签，另有非负窗 $F$ 的 $Y$ 源，记 $M(h)$ 为该表乘 $e^{hY_F}$ 的非归一期望，$M_0(h)=\langle e^{hY_F}\rangle$。由[逐次加一条腿 (2)](../tensor/flag.md#按固定标签逐次加一条腿)，
$$
      M(2h)\le 2^q\,\frac{M_0(2h)}{M_0(h)}\,M(h)\qquad(h>0).
$$
取 $h=1$，借实轴次高斯界，倍数只依赖 $q,F$ 的方差上界。因系数非负，取充分大但固定的磁阶 $l$，$M(1)$ 的 $l$ 以上部分不超过 $M(1)/2$。因此 $M(1)$ 由有限磁阶的 (1) 控制。放大源固定倍数后再用此结论，便可吸收 $X_f^{2a},Y_g^{2b}$、固定次导数的多项式系数以及统一趋零的指数尾。对所有正负表求和即得 (2)。

最后在 $d_i\ge\eta R$ 的区域取极限。先固定磁阶，格点磁腿进入某枚二次标记的 $\delta R$ 邻域时，用 (1) 的限制窗版本，先送格距再令 $\delta\downarrow0$。剩下普通腿彼此的碰撞可直接用[分离多点 (1)](../twoplane/envelope.md#分离多点)。二次标记已有固定隔离，普通腿的最近距离按 $R$ 归一只付 $r^{-\rho/2}$，$\rho/2<3/2$。这些权的乘积有一致的略高于一次的可积性。具体将每个最近点权用所有其它普通端的对应权之和及常数控制，展开后每点至多一条出边。树叶逐次求和，剩下的环先去一点，用 Cauchy 和指数两倍小于三，再沿链求和。同格位置按 $r\ge1/R$ 截断也满足同一界。由此可用分离极限，再放开各截断及磁阶。整个论证也适用于固定半开格盒上的分离标记窗，边界按有界密度逼近。
