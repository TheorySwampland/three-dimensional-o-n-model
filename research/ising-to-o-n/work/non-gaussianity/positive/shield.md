# 一条较小的普通桥对外侧真点和单远端的影响

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。写 $z=s^1+\mathrm i s^2$、$V(i,j)=\langle z_i\bar z_j\rangle$，$g_l=V(0,l e_1)$，$b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle$，以及
$$
               B_i(a,b)=\tfrac12\langle z_i^2\bar z_a\bar z_b\rangle .
$$
$V_q,B_i^q$ 在平方半径 $q$ 的图上读，所有腿含该图的实际半径。以下给[前缀换远端](renew.md)需要的局部比较。

## 尺度与前缀

假设 W。取 $r\ll s\ll R$，记
$$
       n=1+\log(R/r),\qquad
       t\asymp s/n^4,\qquad t\ge r,\qquad \beta=\sqrt{g_s/g_r}.
$$
在 $r,t,s$ 取[可积二荷牛顿纪录](../plateau/selector.md)，$1<\rho<3/2$。只在 $R$ 取宽二荷纪录。取[一访比](../saturation/dust/metric.md) $c_l$，假设 $t g_t\asymp s g_s,\ c_t/c_s\to1$，于是
$$
                b_t/g_t\sim b_s/g_s\sim\sqrt2 c_s .
$$
允许 $c_s\to0$。此页暂不要求 $c_R/c_s\to1$。内磁窗的约定为
$$
                    [f]_l(i)=f(i/l)/(l^3\sqrt{g_l}).
$$
在 $r$ 级取 $p=[p_0]_r$，$p_0$ 为非负光滑概率密度，紧支在固定直角盒 $D$ 内。取 $U$ 为 $r$ 级非负光滑窗，支在包住该盒的球外，$V(p,U)=1$，允许从固定的非零母窗作此有界的归一。按 $\mu_{pU}$ 读普通桥，在首次实际出 $rD$ 时停下，$u$ 为到达点，尚未读这次停留。令 $\lambda$ 为这份前缀律，$\mathcal H$ 为前缀资料，$q$ 为当前平方半径，$q_*$ 为读完 $p\to U$ 后的平方半径。$U$ 的实际终点不在前缀资料内。

在 $s$ 级取 $F=[f]_s$，$f$ 是固定非负光滑概率密度，紧支于 $1<x_1<2,\ |x'|<1$。真点 $i/s$ 在 $x_1>4$ 的任一固定紧集。远端 $W$ 在 $R$ 级，取支于 $x_1>0$ 半空间内的一枚非零非负光滑紧支母窗，按
$$
                         V(W,0)=\sqrt{g_s}
$$
归一。因而 $V(W,i)\sim\sqrt{g_s}$。记 $p_f=G*f,\ G(x)=1/|x|_2,\ \alpha=1/\sqrt2$。

## 结论

对上述真点一致，有
$$
 \begin{gathered}
    \int\left| V_q(i,W)/\sqrt{g_s}-1\right|\,d\lambda=o(1),\\
    \int B_i^q(W,W)\,d\lambda=B_i(W,W)+o(b_s),\qquad
    \int B_i^q(W,F)\,d\lambda=B_i(W,F)+o(b_s).
 \end{gathered}                                                     \tag{1}
$$
还有以下两种一致性。

* $V_q(i,F)/\sqrt{g_s}\to p_f(i/s)$ 在 $\lambda$ 概率下对全部 $i$ 同时成立。给定非负非零光滑紧支 $\varphi$，取 $F_{t,i}(j)=[\varphi]_t(j-i)$。$V_q(i,F_{t,i})/\sqrt{g_t}$ 同样同时趋于 $(G*\varphi)(0)$。
* $B_i^q(W,F)/b_s$ 在 $\lambda$ 与体积计数的乘积下**一致可积**。即给每个位置一份前缀事件 $H_i$，则
  $$
    \frac1{s^3}\sum_i\lambda(H_i)\to0
            \quad\Longrightarrow\quad
        \frac1{s^3 b_s}\sum_i\int_{H_i} B_i^q(W,F)\,d\lambda\to0 .
                                                                    \tag{2}
  $$
  求和在上述紧区内。这里未在每个点上将混合二荷换成常数。

## 先把当前读数换到末图

对非负窗的任一中性平面表记 $P(q)$ 为其在当前图上的矩。按[前缀的两种染色 (5)](../traceaxis/color.md#上下界与最大误差)，
$$
      P(q)\ \ge\ \mathbb E[P(q_*)\mid\mathcal H] .
$$
确实将旧臂全给平面外的块，平面长度从前缀到末图不再改变。将旧臂全给平面块给出另一向的上界。若 $Z$ 为表中全部标签之积，则
$$
 \begin{aligned}
      \int P(q)\,d\lambda
          &\le\tfrac12\langle (z_p\bar z_U+z_U\bar z_p) Z\rangle,\\
      \mathbb E P(q_*)&=\langle X_p X_U Z\rangle ,
                    \qquad X=\sqrt2 s^3 .
 \end{aligned}                                                       \tag{3}
$$
第一式在给定平面长度后用 XY 的 Ginibre。对两张表分别取其实部，条件均值的积不大于实部乘积的条件均值，后者展开即为右边。第二式用垂直实色，旧臂只能将 $p,U$ 相接。因 $N=3,4$，第一块为二轴，第二块为一或二轴，振幅 FKG 及两端的单调性均适用。

将下列读数任选其一，含表中写出的定标。则
$$
 \begin{aligned}
   P(q)&=\frac{V_q(i,W)}{\sqrt{g_s}}
       \quad\text{或}\quad
     \frac{B_i^q(E,J)}{b_s},\qquad E,J\in\{W,F\},\\
   \int|P(q)-\mathbb E[P(q_*)\mid\mathcal H]|\,d\lambda
                  &=o(1),\qquad
               \int P(q)\,d\lambda=P(\mathbf1)+o(1).              \tag{4}
 \end{aligned}
$$
下面说明带 $W$ 时的常数不依赖 $R/s$。以 $B_i(E,J)$ 为例。未除以定标时，(3) 右边第一行的每种方向都由 $p,U$ 直接相连的项及交叉项组成。直接项就是第二行。交叉项中 $p$ 接到 $E$ 的部分恰为
$$
       \tfrac12\langle X_p X_E z_i^2\bar z_U\bar z_J\rangle
                         \le V(p,E) B_i(U,J).
$$
这是将 $p,E$ 同放在平面外的实轴上，保持指定配对权。给定平面振幅后两块独立，实轴二点的条件均值递减，平面荷表的条件均值递增，故由 FKG 有所写不等式。同样处理其它交叉项。由[固定远端三点](../twoplane/regular.md#结论)及[同号远腿 (2)](../arrival/remote.md#任意固定数目的同号远腿)，
$$
     V(p,E)+V(U,E)\lesssim\beta,\qquad
     B_i(p,E)+B_i(U,E)\lesssim\beta b_s,\qquad B_i(E,J)\lesssim b_s .
$$
这里 $p,U$ 到 $i$ 有 $s$ 级间隙，质量各为 $O(1/\sqrt{g_r})$。于是交叉项只付 $O(\beta^2 b_s)$。另一方面，[根式交换 (1)](../reconnect/exchange.md#结论)给
$$
 \begin{split}
    \left|\sqrt{\langle z_p\bar z_U z_i^2\bar z_E\bar z_J\rangle/2}
                        -\sqrt{V(p,U)B_i(E,J)}\right|
       \le\sqrt{V(p,E)B_i(U,J)}+\sqrt{V(p,J)B_i(U,E)} .
 \end{split}
$$
两向分别在全表与空表间、$p,U$ 小表与其余标签表间交换 $p$。故 (3) 中两行和 $P(\mathbf1)$ 相差均为 $O(\beta)$。对 $V(i,W)$ 用同样的两表比较，交叉项至多 $V(p,W)V(i,U)$ 或交换 $p,U$，为 $O(\beta^2\sqrt{g_s})$。结合条件下界即得 (4)。

同样可以取 $E=W,\ J=F'_{t,i_0}$，其中 $F'_{t,i_0}$ 用固定非负光滑母窗、$|i-i_0|\le C t$。这时 (4) 中的 $b_s$ 换成 $b_t\sqrt{g_s/g_t}$。确实有
$$
 \begin{aligned}
  V(p,F'_{t,i_0})&\lesssim\beta\sqrt{g_s/g_t},\\
  B_i(p,F'_{t,i_0})&\lesssim b_t g_s/\sqrt{g_r g_t},\\
  B_i(p,W)&\lesssim\beta b_s,\qquad
            B_i(F'_{t,i_0},W)\lesssim b_t\sqrt{g_s/g_t}.
 \end{aligned}
$$
第二、四项是在 $t$ 级取[一根远腿和磁窗](../arrival/remote.md#任意固定数目的同号远腿)，较远腿分别在 $s$ 和 $R$ 级。$p$ 换成 $U$ 同样成立。两份交叉乘积除以新单位仍为 $O(\beta^2)$，用了 $b_s/g_s\asymp b_t/g_t$。

## 两种尺度的普通磁窗

取 $L=s$ 或 $t$，以及 $J$ 为该尺度上任一平移至 $O(s)$ 范围的非负非零光滑窗，支撑和 $r$ 级盒有正比例 $s$ 的间隙。写 $a_L=\sqrt{g_s/g_L}$。有
$$
   \int \left|\frac{V_{q_*}(W,J)-V(W,J)}{a_L}\right|
                                               d\mu_{pU}=o(1).
                                                                    \tag{5}
$$
取 $l=p+U+\tau J,\ \tau=1,2$。$V(l,l)$ 有固定上下界，沿任意子列可先取 $V(l,l)$ 收敛。普通桥的四阶亏损在方差单位趋零。事实上自身各组磁四点均为 Wick 极限，混合项可由[四腿的两组交叉比较](../../continuity/cut.md#两个交叉配对)得到。具体地，对两组内部各有一对的项，将每组各取一枚为正、另一枚为负。全表与两份内配之积的平方根差至多两份跨配二点积的平方根，由四腿交换。交叉配对各自的质量也至多相应二点积，由两块 FKG。对三枚和一枚的项至少有一份跨配，直接趋零。跨配二点至多 $C g_s/\sqrt{g_Lg_r}=o(1)$。并且 $V(l,W)\asymp a_L$，因 $L\ge r$。

将 $l$ 按自身方差归一，应用[无场的任意弱探针 (2)](../plateau/current.md#无场时的任意弱探针)于同窗桥 $l\to l$ 上的 $V_{q_*}(W,l)$，再将旧桥的端窗按逐项支配换回 $p,U$。两份 $\tau$ 的结论相减得 (5)。

还将用到下式。对任一固定 $C$、任意 $x_0$ 在上述紧区，取 $D_L=x_0+Q_{CL}$，$m_L=L^3 b_L$。则
$$
 \int d\mu_{pU}\int (T_{D_L}/m_L)^2\,d\mu^{q_*}_{WJ}
                                       \lesssim a_L                 \tag{6}
$$
当 $J$ 的支撑在 $x_0+Q_{C'L}$ 内。确实把两枚时间标记按实际次序分别接入一正一负二荷，见[交替染色 (3)](../reconnect/occupation.md#至多一枚外窗时的时间及横色界)。取 $P_L=m_L^{-1}\sum_{i\in D_L} z_i^2$，则内侧时间平方受
$C\langle z_J\bar z_W |P_L|^2\rangle_{q_*}$ 上控。将旧臂给垂直实色，仍用 (3) 第二行的 FKG，上界只用原图同一平面表。按[同号远腿 (1)](../arrival/remote.md#任意固定数目的同号远腿)在 $L$ 级求和就是 (6)。这证明包含同点两次停留，因为实际时间的有序单纯形体积已计入。故对任意 $\lambda$ 概率趋零的前缀事件 $H$，
$$
  \int_H d\mu_{pU}\,\frac1{L^3 b_L a_L}
                \sum_{i\in D_L} B_i^{q_*}(W,J)=o(1).
                                                                    \tag{7}
$$
事实上内和给一次时间，Cauchy 的两个因子用 (5) 和 (6)。以上均对所允许的平移一致。

## 在有一段间隙时平移真点

在 (4) 中令 $P$ 为 $V(i,W)/\sqrt{g_s}$ 或 $B_i(W,F)/b_s$，其真点下标暂写作 $P_i$。对任意 $|y-i|\le Ct$，
$$
                    \int |P_i(q)-P_y(q)|\,d\lambda=o(1).           \tag{8}
$$
为此按 (4) 先换到末图条件均值，任取 $|H|\le1$ 的前缀读数。读末图时将旧路放第三实色，故
$$
          \int H P_i(q_*)\,d\mu_{pU}=\langle U_H^X X_U Z_i\rangle ,
$$
其中 $Z_i$ 给 $P_i$ 的平面标签及定标，$U_H^X$ 是[局部带荷读数 (4)](../reconnect/prefix.md#前缀是一枚局部带荷读数)。$U_H^X X_U$ 在距原点固定充分大倍 $r$ 的六面有常数反射范数。实际反射平方只需将已读前缀同镜像拼回，再去掉筛选，形成端点为 $p,U$ 或其镜像的两条普通桥，见[未闭合反射界 (4)](../driven/prefix.md#未闭合端的反射范数)。

把 $Z_i$ 整体在格上移动 $h$，$|h|\le c s$，常数 $c>0$ 取足够小。以上内积有实格点上的常数界。确实 $H$ 可在路径表示中去掉，余图标签表非负，再用 (3) 第二行和 FKG。只移动 $i$ 与移动整组标签的差为 $O(|h|/s)$，由 $F,W$ 权的光滑性按较大非负窗上控，仍用同一估计。

在两组读数之间留宽度 $c s$ 的坐标空带，沿任一坐标的整体平移有半径 $c' s$ 的复圆盘延拓，其上内积至多为 $C(R/s)^{C'}$。这里使用[条带的谱乘子 (7)](../replica/strip.md#空带上的复圆盘)。内侧的反射范数已证，外侧只需真点及其相隔正比例 $s$ 的镜像、$F,W$ 及镜像光滑窗。远端窗高度为 $O(\sqrt{g_s}/(R^3 g_R))\lesssim 1/(s^3\sqrt{g_s})$，由[普通增长 (1)](../twoplane/regular.md#结论)且宽纪录指数小于三。因此[同平面表的常数](../arrival/smooth.md#同平面表的常数)在 $s$ 级、盒倍数 $O(R/s)$ 下给所需固定幂。

现沿直线截 Taylor 至 $C_1 n$ 阶。将 $C_1$ 取充分大后，半径减半的实区间上余项 $o(1)$。该多项式的最大绝对值为 $M$ 时，导数至多为 $C M n^3/s$，用 Chebyshev 展开逐项估计。由 $s/n^4\gtrsim r\to\infty$，以最近整数点控制 $M$ 即得 $M\lesssim1$。因此移动 $O(t)$ 只付 $o(1)$。逐轴使用这个结论并取 $H$ 的上确界，证得 (8)。

在 (8) 的磁腿情形，把 $y$ 在 $i$ 附近按 $t$ 级光滑概率平均。对末图的该平均应用 (5)，注意 $V(W,F_{t,i})\sim a_t\int\varphi$，由 (4) 传回当前图。即得 (1) 第一行。

## 两份普通窗和当前图

记
$$
      \delta=\sqrt{r/s},\qquad a_t=\sqrt{g_s/g_t}\asymp\sqrt{t/s},
      \qquad I_i^l=\delta_i/\sqrt{g_l}\quad(l=s,t),
$$
其中右边 $\delta_i$ 为格点原子。按[未闭端的记号](../replica/continuation.md#有未闭端和没有未闭端的同一张余图)，置
$$
       \Lambda(P)=\frac{\langle z_u P\rangle_q}{V_q(u,U)},\qquad
                     \widetilde C(Z)=\Lambda(\bar z_U Z).
$$
对任一 $|H|\le1$ 的前缀读数有
$$
                 \int H\Lambda(P)\,d\lambda=\langle U_H P\rangle ,
$$
此处 $U_H$ 用平面正腿。$U$ 的支撑在停止盒以外，故其权不涉及扣量。$\Lambda$ 分母在实际前缀上为正。以下 $O_{\mathbb P}$ 均指 $\lambda$ 下，并对紧区内全部真点同时取上确界。

对 $l=s,t$，分别取 $J_{s,i}=F,\ J_{t,i}=F_{t,i}$，有
$$
 \begin{aligned}
  \Lambda(\bar z_E),\ \Lambda(\bar z_E|z_U|^2)
                  &=O_{\mathbb P}(\delta)
                          &&(E=I_i^l,J_{l,i}),\\
   \widetilde C(z_{I_i^l}\bar z_{J_{l,i}})
                 -V(I_i^l,J_{l,i})&=O_{\mathbb P}(\delta),\\
   \Lambda(\bar z_i^2 z_{J_{l,i}})&=O_{\mathbb P}(\delta b_l),\\
   \widetilde C(\bar z_i^2 z_F z_{F_{t,i}})&=O_{\mathbb P}(b_t a_t).
 \end{aligned}                                                       \tag{9}
$$
这里 $\bar z_i$ 是未除磁单位的真点标签。说明同时性。对前两行和第三行中 $l=t$ 的项，把 $U_H$ 和 $U$ 腿合成近原点的一个读数。第二行用 $U_H\bar z_U$ 减去均值，其余用非零荷。它们在距原点固定大倍 $r$ 的六面上反射范数有界，由上节的拼回论证，允许多出一个普通窗。故在距离正比 $s$ 的面上范数至多 $C\delta$，由[近面到远面 (1)](../../continuity/prediction.md#结论)。另一侧的真点及其窗在 $l$ 级近面反射范数至多常数，第三行则至多 $C b_l$，用[普通磁窗与一枚真点](../offdiagonal/window.md#结论)和普通配对即可。各组可向空带平移。对 $l=s$ 的前两行中 $F$ 固定、$i$ 移动时，整组先平移，再将 $F$ 反移，母窗的任意固定阶差分满足同样上界乘相应的 $s$ 负幂。第三行 $l=s$ 同样。

末行将 $\bar z_i^2 z_{F_{t,i}}$ 作为一组。它在距 $i$ 充分大倍 $t$ 的六面范数至多 $C b_t$，均值为零。因 $i/s$ 的第一坐标大于四、$F$ 支在第一坐标一至二之间，用该组到 $F$ 之间的一张面，留固定比例 $s$ 间隙。由同一远反射界，该组范数至多 $C b_t\sqrt{t/s}$。另一侧 $U_H\bar z_U z_F$ 的反射平方只需将未闭端拼回，舍去历史筛选后用固定数目普通窗的磁矩上界，$F$ 与 $p,U$ 在不同尺度仍各有有界方差。

每一行的界同样适用于至多三阶的单位格差，另乘 $s^{-1}$ 的相应次幂，因为跨空带的谱乘子有[各阶差分估计](../arrival/point.md#分成可以整组平移的块)。在每个格点和差分处分别选取 $H$ 的符号即为该差分的一次范数界。对紧区用有限个稍大格盒覆盖，在每座盒内从一角出发沿三个方向分别望远镜求和。所得上确界至多为关于坐标子集 $I\subset\{1,2,3\}$ 的混合一阶差分绝对值在对应 $|I|$ 维面上的和，空集为起角处的值。各面有 $O(s^{|I|})$ 项，故期望仍满足相同的界。这证明 (9)。

在当前图 $V_q(U,U)=O_{\mathbb P}(1)$，由 (3) 及普通四点界。于是[换终窗 (9)](crossing.md#保留一枚未完端)给
$$
            V_q(E,U)\lesssim
         \Lambda(\bar z_E |z_U|^2)+V_q(U,U)\Lambda(\bar z_E)
                           =O_{\mathbb P}(\delta)
                       \quad(E=I_i^l,J_{l,i}).
$$
对 (9) 第二行用四标签三角式，
$$
   \left|\sqrt{V_q(I_i^l,J_{l,i})}
            -\sqrt{\widetilde C(z_{I_i^l}\bar z_{J_{l,i}})}\right|
       \le \sqrt{V_q(I_i^l,U)\Lambda(\bar z_{J_{l,i}})} .
$$
原图的相应值由牛顿核收敛和向内可积界得到，故两种普通窗同时收敛。对末行用[保留双荷的交换式 (5)](../replica/continuation.md#有未闭端和没有未闭端的同一张余图)，得
$$
 \begin{aligned}
   B_i^q(F,F_{t,i})&\lesssim
       \widetilde C(\bar z_i^2 z_F z_{F_{t,i}})
      + V_q(F,U)\Lambda(\bar z_i^2 z_{F_{t,i}})
      + V_q(F_{t,i},U)\Lambda(\bar z_i^2 z_F)\\
     &=O_{\mathbb P}(b_t a_t).
 \end{aligned}                                                       \tag{10}
$$
因为 $b_s\lesssim b_t$、$\delta^2\lesssim a_t$。

## 单远腿的混合二荷一致可积

设 (2) 左侧成立。由 (1) 的混合二荷均值上界，可先去掉 $o(s^3)$ 个位置，使其余位置的 $\lambda(H_i)$ 一致趋零。在右侧按 (8) 可将真点在 $i+Q_t$ 内平均。为了用 (10)，先取确定的好事件，使其补集概率至多 $\epsilon$，其上对全部 $y$ 有
$$
       V_q(y,F_{t,y})\gtrsim\sqrt{g_t},\qquad
       V_q(y,F)\lesssim\sqrt{g_s},\qquad
       B_y^q(F,F_{t,y})\le C_\epsilon b_t a_t .
$$
在这个事件上，在 $y$ 处用[三角式 (3)](../traceaxis/active.md#换端时的两项)，有
$$
     \frac{B_y^q(W,F)}{b_s}\ \lesssim\
        C_\epsilon\frac{V_q(y,W)}{\sqrt{g_s}}
                           +\frac{B_y^q(W,F'_{t,i})}{b_t a_t},
                                  \qquad y\in i+Q_t .
$$
这里用 $b_t a_t^2\asymp b_s$，$F'_{t,i}$ 用一枚更大的固定光滑母窗同时覆盖全部 $F_{t,y}$。第一项按 (1) 在 $H_i$ 上积分为 $o_\epsilon(1)$，第二项用 (4) 的小窗版本回到末图，在 $y$ 上平均后用 (7) 的 $L=t$ 情形，仍为 $o(1)$。

最后将坏事件上的全部 $H_i$ 放开。每枚 $y$ 至多被 $O(t^3)$ 个小盒覆盖，故坏事件的贡献至多为
$$
          \frac{C}{s^3 b_s}\sum_y
                  \int_{\rm 坏} B_y^q(W,F)\,d\lambda
$$
其中 $y$ 在稍放大的固定紧区。由 (4) 回到末图，应用 (7) 的 $L=s$ 情形，先送格距再送 $\epsilon\downarrow0$ 即得零。等价地，在 (7) 的 Cauchy 中用 (5) 得到 $O(\sqrt\epsilon)+o(1)$。由此证明 (2)。
