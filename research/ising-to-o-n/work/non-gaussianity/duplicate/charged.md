# 用实磁场恢复两枚分开的二荷的四腿质量

**研究推导，待复核。** 沿用[近团的四腿跨距界](fourspread.md)的三维零场最近邻模型，$N=3,4$，在偶周期磁化率端点先取原温度的周期热力学极限。这里不用 W，改以外窗本身的四阶亏损为参数。用
$$
    X=s^1,\quad Y=s^2,\quad Z=s^3,\quad z=X+\mathrm i Y,
       \quad \zeta=Y+\mathrm i Z .
$$
两座近盒 $D_1,D_2$ 边长及互距均与 $r$ 可比。实心外盒 $E$ 边长与 $s$ 可比，其中每点到两近盒的距离均与 $s$ 可比。取 $r\le s$ 为充分大的[合格二进半径](../onset/pin.md#结论)，统一指数 $3/2<\rho<3$。写
$$
    g_l=\langle z_0\bar z_{l e_1}\rangle,\quad
    b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\quad
    f=c\mathbf1_E,\quad M=z_f,\quad
    \langle |M|^2\rangle=1,\quad
    \Delta=1-\tfrac12\langle |M|^4\rangle .
$$
于是 $c\asymp s^{-3}g_s^{-1/2}$。也可将 $f$ 换成与此逐点可比的非负窗。

## 结论

存在固定 $\epsilon>0$ 使
$$
  \boxed{\qquad
       \sqrt\Delta\, b_r\le\epsilon b_s
       \quad\Longrightarrow\quad
       \operatorname{av}_{x\in D_1,\,y\in D_2}
              \langle z_x^2 z_y^2\bar M^4\rangle\asymp b_s^2 .
       \qquad}                                                     \tag{1}
$$
更精确地，给定任意 $\eta>0$，可取更小的固定 $\epsilon$，使该双边界在比例 $\ge1-\eta$ 的点对上逐点成立。常数与 $s/r$、$b_s/g_s$ 和 $b_r/g_r$ 无关。因而在 W 下，允许 $b_r/b_s$ 随格距极限趋于无穷，增长到外窗亏损平方根倒数的一个小固定比例。

关键是先让实场随两层的二荷比增强，最后再在同号荷源中撤场。一对虚部的误差可以用带场的**一条**普通桥支付，奇数次时间切口能全部用空轴 $Y,Z$ 读出。

## 带场的一条桥

有限球面铁磁图上写 $\langle\cdot\rangle_t$ 为加 $tX_f$ 后的均值，$t\ge0$。按[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)取一条横向 $f\to f$ 普通桥 $\mu^t_{ff}$，总质量为 $\langle\zeta_f\bar\zeta_f\rangle_t$。密度中的新旧配分都保留实场，平方半径为 $q$ 时，场腿也乘 $\sqrt{q_i}$。这是将场指数展开，把每对场腿间的路径留在配分中得到的。写 $T_x$ 为该条桥在 $x$ 的时间。若 $x\ne y$，则
$$
  \boxed{\quad
   \langle X_x Y_x X_y Y_y\rangle_t
     =\tfrac18 \langle\zeta_x^2\bar\zeta_y^2\rangle_t
                      +\tfrac{t^2}{16}\int T_x T_y\,d\mu^t_{ff}.
    \quad}                                                         \tag{2}
$$
在实配对中 $Y_x$ 必接 $Y_y$。若 $X_x$ 接 $X_y$，就是第一项，因两枚横向同号复腿与另一端有两种接法，各有两次内积二。若 $X_x,X_y$ 分别去场，各取下其末端的场腿，标号选择数正消掉指数展开的阶乘差，留下 $t^2 f_i f_j$。从 $i$ 至 $x$、$x$ 至 $y$、$y$ 至 $j$ 三段按顺序接回，中间两次接回的积分正是两个按次序的时间切口。每段由实际单色改成内积二的复腿，三段合付 $2^{-3}$。两个次序积分由反转相等，故再付一半。直接零步的段同样由时间单纯形计入。

另由[两块振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，
$$
 \begin{aligned}
    \langle\Re z_x^2\Re z_y^2\rangle_t
                  &\ge \langle z_x^2\rangle_t\langle z_y^2\rangle_t ,\\
    0\le \langle\zeta_I\bar\zeta_J\rangle_t
                  &\le \langle\zeta_I\bar\zeta_J\rangle_0
                          \qquad (|I|=|J|) .
 \end{aligned}                                                      \tag{3}
$$
这里表内是有编号的标签积。首式按 $X,Y$ 平面和余块分振幅。给定振幅后，实场可看成连向共同定角点的键，两个二倍角余弦有非负协方差，各自含半径平方的条件均值非负且随整张平面振幅递增。振幅格条件仍成立，因增加定角点后仍是同一角 Ginibre 比较。次式改按 $Y,Z$ 平面和余块分振幅。横向荷表的条件均值不变且随横向振幅递增。余块为一维或二维，其条件配分的带场与无场之比随余块振幅递增，可将实场指数展开，每项用 Griffiths 或余弦字比较。故该比值随横向振幅递减，用无场的格条件即得。

## 带场占时的尺度

对任一近盒 $D=D_1,D_2$，写 $T_D=\sum_{x\in D}T_x$。对每个固定 $k\ge1$，有
$$
    \limsup_{\rm vol}\int T_D^k\,d\mu^t_{ff}
                \lesssim_k (b_s/b_r)(r^3 b_r)^k .                  \tag{4}
$$
右侧与 $t$ 无关。以下先固定 $r,s$ 再取体积极限。对外端 $i,j\in E$，包括 $i=j$，用[两团上界](../onset/pin.md#结论)，在 $D$ 及按固定小比例扩大的局部区域有
$$
   G(i,x)\asymp g_s,\qquad
   C(i+j-2x)\lesssim b_s g_s,\qquad
   C(i+j-x-y)\lesssim b_s g_s/d_r,\qquad d_r\asymp b_r/g_r .
$$
$C$ 是零场荷矩。外端宽度在上界中可取 $s$，这三处都不需要外端之间的下距。

对一枚切口，$\int T_x d\mu^t_{ij}=\langle\zeta_i\zeta_j\bar\zeta_x^2\rangle_t/2$。对互距至少 $l$ 的充分大奇数 $m$ 枚标记，沿一条桥按次序切开，每种次序的上界用横向的两枚同号外端和交替的二荷。所有路径段都能这样着色，未指定的场腿仍在余图。由 (3) 均可放大为零场同表读数。由[远处小盒 (3)–(4)](../onset/visit.md#两枚普通远端与奇数枚切口)，取该处 $A=g_s,\ b=b_r,\ t=r,\ \Lambda=b_s g_s$，每种次序所用的零场上界是
$$
                      C_m b_s g_s [b_r(r/l)^\rho]^{m-1}(r/l)^{2\rho}.
$$
该处在两枚远端的交换中只用上列三个估计，故外端重合无需另改。乘 $f_i f_j$ 对外端求和消去 $g_s$。再用该文[分格](../onset/visit.md#分格与带一访的条件律)，底层只用 $T_x\le1$ 与一访上界。选 $(m-1)(3-\rho)>2\rho$，便得 (4) 的 $m$ 次版本。在一次与 $m$ 次间插值即可。

于是由 (2)、(3)、(4) 及两近盒的间距，
$$
     0\le\operatorname{av}_{x,y}\langle X_x Y_x X_y Y_y\rangle_t
                       \lesssim b_r^2+t^2 b_s b_r .                 \tag{5}
$$
这里对 $T_{D_1} T_{D_2}$ 只用 Cauchy。此步若先把每条到场的腿独立估计，会损失外端的二荷量级。

## 放大与撤场

设 $U$ 是 $l$ 枚同号 $z$ 腿的积。由[同号源根交错](../plateau/score.md#同号导数的损失)，对全部 $t\ge0$ 写 $u=t^2/4$，有
$$
    \frac{u^{l/2}}{(1+u\sqrt\Delta)^l}
                 \frac{\langle U\bar M^l\rangle}{l!}
        \le \langle U\rangle_t\le
    u^{l/2}\frac{\langle U\bar M^l\rangle}{l!}.                    \tag{6}
$$
具体地用 $P(v)=\langle\exp(vM+\bar M)\rangle$，将各正标签依次作独立正源的导数，得 $Q(v)=\langle U\exp(vM+\bar M)\rangle$。物理读数为 $u^{l/2} Q(u)/P(u)$。在实稳定逼近中每次导数商是非负常数加负实轴正留数的简单分式之和。最右极点不会向右移动。因而每个导数商在 $u$ 处与零处之比介于 $(1+u\lambda_{\max})^{-1}$ 与一，其中 $\lambda_{\max}$ 为初始 $P$ 的近似式的最大负根绝对值倒数。其平方至多为 $-(\log P)''(0)$ 的相应近似，即所有根绝对值倒数的平方和。传极限得 (6)，因 $P(0)=P'(0)=1, P''(0)=1-\Delta$。可在有限图使用有限图的实际方差单位，再传到周期极限；场只在固定有限支撑。

由[分离两团下界](../onset/pin.md#结论)，对每个近点 $x$ 有 $\langle z_x^2\bar M^2\rangle\gtrsim b_s$，只保留外盒内相隔固定比例的两枚位置即可。令
$$
              u=L b_r/b_s
$$
其中 $L$ 为充分大固定数。若 $u\sqrt\Delta\le1$，则 (6) 给 $\langle z_x^2\rangle_t\gtrsim u b_s$。再由 (3)，
$$
 \langle z_x^2 z_y^2\rangle_t
        \ge c u^2 b_s^2-4\langle X_xY_x X_yY_y\rangle_t .
$$
(5) 表明右侧第二项的平均为 $O((1+L)b_r^2)$，第一项为 $cL^2 b_r^2$。由 Markov 不等式，先使 $L$ 足够大再取 $\epsilon\le1/L$，在比例至少 $1-\eta$ 的点对上右侧至少为 $c u^2 b_s^2/2$。对四枚正腿用 (6) 上界即得所求零场下界。零场上界在全部点对上由[共同交换](../../xy-cft/endpoint/groups.md#共同交换)抽出 $x$ 处两腿，再用两次两团上界即得。

本页的限制来自单点二荷沿正磁源的响应下界。未证明当 $b_r/b_s$ 超过 $\Delta^{-1/2}$ 任意大倍数时，远窗仍能在近团内产生同阶响应。
