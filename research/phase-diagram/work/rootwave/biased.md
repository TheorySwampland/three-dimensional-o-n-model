# 实场与同面化学势同时非零的复邻域

研究推导，待复核。$N\ge2$，$P$ 为 $X,Y$ 平面，$z=X+\mathrm iY$，$u$ 为平面外坐标。先取任意有界度有限图，边取给定方向，耦合 $J_e$ 在正紧区间，偏移 $a_e$ 在实紧区间。作用为
$$
 \sum_{e=ij}J_e\left[\frac{e^{a_e}z_i\bar z_j+e^{-a_e}\bar z_i z_j}{2}
                                      +u_i\cdot u_j\right]
                 + h\sum_i X_i,\qquad 0<h\le1 .
$$
这是复作用，角展开配分严格正。沿用[复边的矩形延拓](../disorder/analytic.md#从三条实边到正场复耦合)，允许在已有偏移上再沿复方向改变偏移本身。此处不把这项扰动当作大小与实场无关的复非对角键。

## 联合复域与柱隙

以 $J_e+w_e,a_e+t_e,H$ 代替 $J_e,a_e,h$，另加场 $\sum_i d_i\cdot s_i$。有常数 $c>0$ 使配分在下列复域内不为零，
$$
  0<\Re H\le1,\qquad
       \max_e(|w_e|+|t_e|)+\max_i |d_i|\le c\Re H .
                                                                    \tag{1}
$$
常数只依赖上述紧集、度数界和 $N$。在任一点 $i$，$v=z,\bar z$ 或 $X\pm\mathrm iU$，$U$ 为任一平面外实单位轴，$\Re\langle v_i\rangle>0$。在实中心起步以任意复方向变动所有边、场的参数，方向各分量模不超过一，以 $s$ 为该直线参数，则
$$
   |\partial_s^k\langle v_i\rangle|_{s=0}
                \le k! C^k h^{-k}\langle v_i\rangle_{s=0}
                     \qquad(k\ge1).                                \tag{2}
$$

固定连通有限横截面上的正自伴时间转移，层内无偏移，时间边偏移 $\mu$，场 $hX$。若 $\lambda_0$ 为首值，$\lambda_1$ 为其余谱的最大值，则
$$
       \boxed{\qquad \lambda_1/\lambda_0\le e^{-c h} .\qquad}         \tag{3}
$$
这个常数也不依赖横宽。它控制同面偏移下的全体激发。对平面外的非零荷，[定向开路的下界](termination.md)还给 $|\mu|+c h^2$ 的单位荷代价。两条估计并不相加。

## 复偏移的延拓

记 $b=\Re H,\ y=\Im H$，取固定大数 $B>2$。令
$$
 \begin{gathered}
    b/4\le\Re v\le B,\qquad |\Im v-y|\le1/2,\qquad
    f(v)=\mathrm i\frac{\sinh(\pi(v-b/4-\mathrm i y))}
                            {\sinh(\pi(B-b/4))},\qquad f(H)=\mathrm i\eta .
 \end{gathered}
$$
则 $\eta\ge c_B b$，在左、上、下三边 $f$ 实，整个矩形上 $|f|\le2$。对每个增量 $w_e,t_e$ 都作替换
$$
       a\longmapsto\Re a+\eta^{-1} f(v)\Im a .
$$
特别地，**先对偏移作此替换，再取两个相反指数**。将全部替换后的增量和原 $d_i$ 乘 $\theta\in[0,1]$，中心场用 $v$。选取 (1) 的常数充分小，则在三条边上系数 $J'_e$ 仍实正、$a'_e$ 实，全部参数仍在扩大后的固定紧集，
$$
              2\sqrt{(J'_e e^{a'_e}/2)(J'_e e^{-a'_e}/2)}=J'_e.
$$
因而[定向两荷源的锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)恰可用，场的两个平面源的实部都大于 $b/16$，平面外虚部充分小。

在这三条边上还可给指定一枚 $v_i$ 加系数 $r$，$\Re r\ge0$，这里 $v_i$ 取结论中所列的四种读数之一。对 $z,\bar z$ 直接由锥管得到。对 $X\pm\mathrm iU$，两种平面源的实部都增加 $\Re r/2$，平面外虚部的模至多增加 $\Re r$，仍在锥管。由无零多项式逼近，对 $r$ 取对数导数后在零点实部非负，因单变量的零点都在左半平面。该实部在开锥管中严格正。确实沿场变化使用最小值原理，固定这些边取充分大正场时均值趋于一。

在右边，新的边作用虽为复数，但其矩阵模有固定上界。可先按新增边参数和附加场大小至多一确定 $B$，再以 $B$ 确定 (1) 的小常数。[大正场的单点积分及连通边展开](../disorder/analytic.md#大正场的局部估计)仅用有界复矩阵、有限度及单点归一化，故这里同样给非零和四种均值的实部严格正，虚部 $y$ 不受限。由辐角原理从 $\theta=0$ 连续到一得矩形内非零，再对各个均值的实部用最小值原理。取中心 $v=H$ 即得 (1)。$\Re H$ 稍大于一时也有同一论证，只需按固定上界取 $B$。

回到实中心。由[单点控制 (2)](termination.md#任意半径表上的单点界)有 $0<\langle v_i\rangle\le C/h$，其中平面外均值由反号对称为零。对 $\Re\langle v_i\rangle>0$ 用右半平面的 Schwarz 引理，在实中心周围半径 $c_1 h$ 的复域中，
$$
               |\langle v_i\rangle_{\rm 复}|
                              \le 2\langle v_i\rangle_{\rm 实}.
$$
由 Cauchy 得到 (2)。如果各横层相同、只有时间边有恒偏移、时间方向周期，则 $\langle z_i\rangle=\langle\bar z_i\rangle$，因为时间反射再同时令各角反号保持作用。由两种源的异号超模及平面外正边缘，
$\langle z_i\rangle\langle\bar z_i\rangle\le\langle |z_i|^2\rangle\le1$，故此时右边实均值至多一。

## 局部收敛与指数尾

以下只用实中心的耦合和偏移。任意固定次数的单点自旋坐标的乘积和连接函数都在 $\Re H>0$ 全纯，在内紧集上一致有界，不依赖图和所取的点。确实在以小正实数 $h$ 为中心的小复域内已经由 (2) 和单点上界得到沿任意方向的单点均值界，进一步按有限多枚局部场对均值用 Cauchy 即可。要在以 $H$ 为中心的相应复域内使用，可先从 $\Re H$ 沿竖直段用有限次重叠右半平面 Schwarz 界，各均值始终有正实部，然后再把局部场附加量加上。任意固定 $H$ 紧集所需的步数一致有界。去掉连接限制只需作固定阶的矩与累积量互换。

在 $\Re H\ge B$，任意两组相距 $d$ 条边的固定次数单项式，其协方差绝对值至多 $C_k e^{-c_0 d}$，其中 $c_0>0$ 可与次数 $k$ 无关。一个证明是在大正场展开中将每个边因子 $e^{U_e-U_e(e_X,e_X)}$ 换成
$1+\xi(e^{U_e-U_e(e_X,e_X)}-1)$。在 $|\xi|\le2$ 上把 $B$ 取足够大，同一删点归纳和局部场 Cauchy 给协方差一致有界，度数 $k$ 只影响前因子。其关于 $\xi$ 的阶数小于 $d$ 的系数都消失，因不能有一段边集连接两组支撑，故在 $\xi=1$ 处得所述衰减。相同论证还给局部读数只随逐点邻域决定的极限，即半径 $d$ 内相同的两图在该场域读数之差至多 $C_k e^{-c_0d}$。后者的低阶系数只含接触读数的连通分量，用对数配分的局部场导数及矩的分拆即可看出。

固定 $h$，在上一节 $y=0,\ b=h$ 的矩形上使用两常数定理。右边的调和测度至少为 $c_B h$，例如用实部为正的调和函数 $\Im f$ 与该调和测度比较。由此协方差以及局部近似误差均有界
$$
                         C_{k,h}\,e^{-c h d}.                       \tag{4}
$$
此处只需前因子可以依赖 $h$。在同一时间转移的无限柱上取整层多项式读数 $A$，用 $\overline A,A$ 相隔 $d$ 层的协方差。由正自伴性，该量恰为 $(T/\lambda_0)^d$ 关于 $A\psi_0$ 去掉首投影的谱矩，$\psi_0$ 为归一首态。首值单重由[平面角 Fourier 正性](ramp.md#定宽截面的两个方向)得到。$\psi_0$ 几乎处处非零，因为其自旋坐标版本由首方程是非恒零实解析函数，容许取复值。故全部整层多项式乘 $\psi_0$ 稠密。在固定截面上用 (4) 先送 $d\to\infty$，可排除所有大于 $e^{-c h}$ 的其余谱，得 (3)。

## 体压强的导数与一阶跳跃

回到三维最近邻，记 $\mathcal P(\mu,h)$ 为相对于零偏移零场的体增压，$g(\mu)=\mathcal P(\mu,0)$，$M(\mu,h)=\partial_h\mathcal P(\mu,h)$。则 $h>0$ 时绝对体压强关于 $\beta,\mu,h$ 实解析，$\mathcal P$ 在固定 $\beta$ 时关于 $\mu,h$ 实解析，且
$$
           0<M(\mu,h)\le1,\qquad
              |\partial_\mu^k M(\mu,h)|\le k! C^k h^{-k} M(\mu,h).
                                                                    \tag{5}
$$
确实用长方周期盒趋于体极限，[切横边及时间首值](../../../ising-to-o-n/work/continuity/charge-cusp.md#一两个热力学极限)仍适用，因为场是层内有界实乘子。对齐次参数的每点对数，在 (1) 复圆盘实部有一致上界，中心实配分用角展开或 Jensen 取下界。正规族给复紧收敛及导数收敛。场导数的比较直接从 (2) 得到。为见极限严格正，可用非负配对给 $\mathcal P(\mu,h)\ge P(h)$，或对正实 $h$ 的非负解析函数由 (5) 的场方向版本看出，一处为零就处处为零，与大场增长矛盾。

若 $m_\mu=\lim_{h\downarrow0} M(\mu,h)$，则
$$
         \boxed{\quad
            0\le g'_+(\mu)-g'_-(\mu)\le C m_\mu .
          \quad}                                                    \tag{6}
$$
此处 $m_\mu$ 是偏移背景的磁化，$m_0=m_*(\beta)$。极限由实场凸性存在。常数在任意实参数紧集一致。为证此式，对 $0<\delta\ll1$，取 $t\in[\delta,1]$，则
$$
   \sup_{|s|\le c_1\delta}
      |\partial_\mu^2 M(\mu+s,t)|\le C M(\mu,t)/t^2
$$
由 (5) 及小圆盘的相对估计。将
$\mathcal P(\mu,\delta)=\mathcal P(\mu,1)-\int_\delta^1 M(\mu,t)\,dt$
在 $\delta$ 场作二阶中心差，另用 $g(\mu+s)\le\mathcal P(\mu+s,\delta)$ 与
$\mathcal P(\mu,\delta)-g(\mu)\le\delta M(\mu,\delta)$，得到
$$
 \frac{g(\mu+c_1\delta)+g(\mu-c_1\delta)-2g(\mu)}{c_1\delta}
       \le C\left(\delta+\delta\int_\delta^1 M(\mu,t)\frac{dt}{t^2}
                                      +M(\mu,\delta)\right).
$$
送 $\delta\downarrow0$，中间积分项趋于 $m_\mu$，即得 (6)。此式只在 $m_\mu=0$ 时排除一阶跳跃，未在 $N\ge3$ 得到全轴上的可微性。
