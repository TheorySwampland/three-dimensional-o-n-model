# 只读消失矩磁窗可逐盒恢复整份磁场

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$。[非零全格距极限 W](../normalization.md) 给两实色的极限场，在本页合成一份复随机分布 $Z$，复协方差归一成 $|x-y|^{-q}$，$q=2\Delta$。不假定共形。用[二荷指数](../pole/exponent.md)、[三半端点的排除](../endpoint/coincidence.md)及[积分后的同号平方](../integrated.md)，有
$$
             1<q<D_2<3/2,\qquad \alpha=D_2-q>0.
$$
令 $\mathcal O$ 为任一开集。用 $\sigma_{\mathcal O}(Z)$ 记其中全部光滑紧支复窗生成的完备事件域。对任意固定非负整数 $m$，
$$
 \boxed{\quad
    \sigma_{\mathcal O}(Z)
     =\sigma\left(Z(f): f\in C_c^\infty(\mathcal O),\,
             \int x^\beta f(x)\,dx=0\quad (|\beta|\le m)\right).
       \quad}                                                        \tag{1}
$$
右侧也取完备化。甚至可只读 $\mathcal O$ 上任一固定椭圆线性微分算子作用于 $Z$ 后的场，例如 $\Delta_x^k Z$，$k\ge1$。这里的局部恢复使用了**同号平方在原磁场单位下趋于零**。若把复协方差相同的高斯场代入，同一证明的首步即失效。

## 同号与异号的两个尺度

取非负实光滑紧支概率窗 $\varphi$，$\varphi_h(x)=h^{-3}\varphi(x/h)$，下标 $h$ 表卷积，$c=E|Z_1(0)|^2>0$。取定有界区域，所有测试都支在该处。则对 $0<h\le1$，
$$
 \boxed{\qquad
  \left\|\int f Z_h^2\right\|_2\le C h^\alpha\|f\|_\infty,\qquad
  \left\|\int f(h^q|Z_h|^2-c)\right\|_2
                      \le C h^q\|f\|_\infty .
   \qquad}                                                         \tag{2}
$$
第一式由[双团上界 (3)](../integrated.md#从磁场测出二荷)得
$|E Z_h(x)^2\overline{Z_h(y)}^2|\le C h^{2\alpha}(h+|x-y|)^{-2D_2}$，用 $2D_2<3$ 积分。第二式先取 $f\ge0$。复 Wick 上盖中一项恰抵掉两均值之积，另一项至多 $C(h+|x-y|)^{-2q}$，再用 $2q<3$。分实虚和正负给一般情形。同样有
$$
             \|(Z_\epsilon^2)_h(x)\|_2
                  \le C\epsilon^\alpha h^{-D_2}
                        \qquad(0<\epsilon\le h\le1) .              \tag{3}
$$
将首式证明中的协方差在直径 $O(h)$ 的两份概率窗上积分即可。

## 三次读数给出丢掉的多项式

取一只紧含于 $\mathcal O$ 的开球 $V$。选实光滑窗 $f_\beta$ 紧支在 $V$，满足 $\int f_\beta(x)x^\gamma\,dx=\delta_{\beta\gamma}$，$|\beta|,|\gamma|\le m$。可在任一内球用正权 Gram 矩阵取逆。令
$$
         A(x)=\sum_{|\beta|\le m}x^\beta Z(f_\beta),\qquad
                           Y=Z-A\quad\text{于 }V.
$$
在 $V$ 每次对 $Y$ 取线性测试都是对 $Z$ 取 (1) 右侧允许的测试。对任意 $f\in C_c^\infty(V)$，取 $h,\epsilon$ 充分小，则
$$
 \boxed{\quad
 \left\| -\frac{h^q}{2c}
       \int f(x)\overline{Y_h(x)}(Y_\epsilon^2)_h(x)\,dx
                             -\int f(x)A(x)\,dx\right\|_1
       \le C_f\left[h^\Delta+\epsilon/h+
                                \epsilon^\alpha h^{\Delta-D_2}\right].
       \quad}                                                       \tag{4}
$$
只取 $\epsilon=h^b$、$b>(D_2-\Delta)/\alpha$ 即有正幂误差。对常数 $A=Z(f_0)$ 取 $f=f_0$ 即直接读出原来丢掉的一枚磁窗。

为证 (4)，先展开 $Y_\epsilon^2$。来自 $Z_\epsilon^2$ 的项按 (3) 和 $\|Y_h\|_2\le C h^{-\Delta}$ 支付最后一项。来自 $A_\epsilon^2$ 的项按系数的固定高矩支付 $C h^\Delta$。中间项有
$$
     (A_\epsilon Z_\epsilon)_h(x)
        =A(x)Z_h(x) + O_{L^2}\big((h+\epsilon/h)h^{-\Delta}\big).
$$
确实写开有限个随机系数，先把 $(x^\beta)_\epsilon$ 在半径 $O(h)$ 上换成其中心单项式 $x^\beta$，差为 $O(h)$。再把 $\varphi_h*\varphi_\epsilon$ 换成 $\varphi_h$，差在放大窗单位下为 $O(\epsilon/h)$。每个余项的确定磁测试按协方差和四阶配对界支付，额外随机系数用四阶。再将 $\overline{Y_h}$ 换成 $\overline{Z_h}$，差只付 $C h^\Delta$。余下 $c^{-1}\int f A h^q|Z_h|^2$ 用 (2) 并逐项对 $A$ 的系数用 Cauchy 不等式即得。

积分可用有限 Riemann 和在 $L^1$ 中逼近，由光滑涂抹及固定矩界即知。(4) 因此给出 $A(f)$ 在右侧事件域中的可测性。加回 $Y(f)$ 后，分割单位给 (1)。还可取右侧窗只为 $m+1$ 阶的任意偏导数。事实上两份条件独立重抽的场若这些偏导数都相同，则每个开球上之差为至多 $m$ 次的多项式，由 (1) 在该球即相等。

## 同一开集的光滑差必为零

另有不必预定被丢掉空间的逐样本证法。取一组满测度样本，使 $Z_h^2\to0$ 在开集上沿 $h=2^{-n}$ 按分布收敛。只需先对可数稠密测试使用 (2) 及平方可和性。若需要全测试，可在每只紧支截断后，对固定外盒的 Fourier 基用 (2) 并求和，得任意 $s>3/2$ 的局部 $H^{-s}$ 范数平方期望为 $O(h^{2\alpha})$。就在这同一组样本上，若 $Z'=Z+B$ 且 $B$ 是光滑函数，取两份同号平方的差便有
$$
                             2BZ+B^2=0 .                            \tag{5}
$$
在 $B\ne0$ 的开集上 $Z=-B/2$ 为光滑函数。其通常平方也必须为零，矛盾。故 $B=0$。特别地，若 $P$ 为有光滑系数的椭圆线性微分算子，给定 $P Z$ 的两份条件样本之差在开集上由椭圆正则性为光滑函数，遂给出文首的较强结论。所需条件律可只取可数稠密窗，分布的可测结构由这些坐标生成。

## 光滑报告的选择

再有[小盒替换](../screen/channel.md)的其余前提时，那里每一个磁窗均可选成 $\Delta_x^k\psi$，$\psi$ 光滑紧支在同一开壳中，$k\ge1$ 预先任意固定。的确，这批线性读数生成整份开壳磁记录，有限维磁窗的指数矩使其多项式在真场 $L^4$ 中稠密。用对偶检验即可，若 $L^{4/3}$ 变量消去全部多项式，则其与任意有限组读数的指数配对为整函数且零点处全部导数为零。特征函数唯一性及条件鞅即给所需稠密性。由[有限谱投影的原像选择](../witten/thin.md)，在每个有限 Riesz 谱子空间仍可精确选取有限组原像。其余裁剪不变。若壳记录按闭边界定义，先在壳的固定小幅增厚内完成恢复，此增厚包含闭壳，仍留下一段可应用同一尺度转移的空隙。

这个选择使每个线性输入的中心伸缩速度为平移散度。具体地，设
$$
    X(x,H)=H^{\Delta-3}Z\big((\Delta_x^k\psi)((\,\cdot-x)/H)\big),
         \qquad F(x,H)=H^{\Delta-3}Z\big(\psi((\,\cdot-x)/H)\big).
$$
括号中的 Laplace 算子作用于标准窗变量。则
$$
     H\partial_H X
       =\nabla_x\cdot\left[
          H^{2k}\nabla_x(\Delta_x)^{k-1}
                               (2k+H\partial_H)F\right].            \tag{6}
$$
对非线性报告求得分时，散度展开还会微分似然的梯度。在真表上再作条件化还产生协方差项。(6) 尚未把整份伸缩得分化为具有局部原像的平移散度。
