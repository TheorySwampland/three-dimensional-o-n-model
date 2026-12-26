# 实际首越以后紧接的一次可见跳跃

**原格子列推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[长区间内的高斯备选](flat.md#只有高斯场的长区间)，取一列二进 $R$ 满足
$$
    b(l)\lesssim(R/l)^2 b(R)\quad(1\le l\le R),
       \qquad G(x)\asymp |x|^{-2}\quad(x\ne0) .
$$
这里 $G$ 是磁高斯极限的复二点，以 $G(e_1)=1$ 定标。要求后一比较覆盖全空间，不要求精确齐次。采用[实际普通桥的时间单位及常数 $\alpha$](closure.md#结论)，记 $T$ 为整条桥的定标时间。先取热力学极限及格距极限，再研究小时间。在此条件下，真实首越以前的全部资料给出时，紧接着的可见位置在前方的联合分布有局部解析密度，还能对很短时间内的有向跳跃得到随时间缩小的上界。

## 紧接的位置

在 $\{x_1<0\}$ 内用非负非零紧支光滑窗 $f$ 出发。按实走步列首次抵达零面，在入步时停下，记为事件 $H$，此前时间为 $S$。在任意固定紧可度量空间 $\Omega$ 中记录一份 $\omega_R$，可随 $R$ 改变其构造，但只用此时已读资料。取全部非负非零光滑紧支终窗 $g$ 下的共同聚点，记报告为 $\omega$，未归一极限测度为 $\mathbb M_{fg}$，可见轨迹为 $X_s$。在 $H$ 上，
$$
                     0<S<T,\qquad B=X_{S-},\quad Y=X_S .
$$
这个 $B$ 与实际首越位置可以不同。$S,B$ 可以放进报告，具体取此前全部时空占据，再用左侧时间平均恢复 $B$。要求未读取终点。以下任一固定坐标面均可作零面。

有正有限测度 $\Lambda(d\omega,dy)$，与 $g$ 无关，使
$$
 \boxed{\quad
    \mathbb M_{fg}\{H,\ \omega\in d\omega,\ Y\in dy,\ T-S\in du\}
         =\Lambda(d\omega,dy)\,(P_u g)(y)\,du/\alpha .
       \quad}                                                       \tag{1}
$$
$P$ 为下文的可见转移半群。尤其不限制余时间时，最后两项换成 $(Gg)(y)$。这里只取 $Y=X_S$，没有等到可见轨迹首次进入正侧。允许 $Y$ 仍在负侧。

在 $D=\{y_1>0\}$ 中，$\Lambda(d\omega,dy)=r_y(d\omega)\,dy$，$y\mapsto r_y$ 关于总变差范数实解析。对 $d=\min(1,y_1)$ 和多重指标 $\gamma$，
$$
       \boxed{\qquad
                \|\partial^\gamma r_y\|_{\rm TV}
                  \le C_f^{1+|\gamma|}|\gamma|! \, d^{-2-|\gamma|}.
              \qquad}                                              \tag{2}
$$
若把 $S,B$ 放进报告，对于固定 $c>0$、$0<t<1$，另有
$$
        \boxed{\quad r_y\{S\le t,\ B_1\le-c\}\le C_{f,c} t
                            \qquad(y\in D).\quad}                   \tag{3}
$$
例如不能在该区域的任何固定有界开片中，按报告选取一条直线使 $Y$ 以正概率落在线上。下一节核对时间律，末节给出对带宽有用的版本。

## 时钟在指数二的代入

先列出在此列沿用普通桥结果的依据，以免引入普通二点指数严格小于二的假设。

1. [磁链及全阶时间矩](closure.md)已在指数二成立，分离点上所需 $K$ 允许有纯二荷余量，$K(r)\le4\alpha^2G(r)^2$ 则由[加腿](closure.md#一次加腿消去附加方向)前一正一负的稳定式直接给出。确实两枚独立磁源记为 $p,q$ 时多项式是 $\alpha^2p^2q^2+4\alpha^2G(r)pq+K(r)$，令 $p=q$，关于 $p^2$ 的两个根都只能在非正实轴。按[停时小集 (3)](localarm.md#两端固定或允许外端任意弱)，任意停时以后按时钟取点的低体积误差消失。对体窗先删去端距小于 $\delta$ 的部分，用无接触及全程高矩，再在剩下部分对固定端作 Jensen。这就是[活动端源 (5)](../../non-gaussianity/process/source.md#一起控制前缀选取的例外位置)及其两枚标记版本需要的条件。该文中原图和余图的带荷矩比较允许纪录指数小于三。于是[有序二访](../../non-gaussianity/process/pair.md)、[全部有序标记](../../non-gaussianity/process/order.md)、[给定历史的时间律](../../non-gaussianity/process/after.md)均适用。
2. [起点无快离](../../non-gaussianity/clock/start.md)的[小窗证明](../../non-gaussianity/clock/exit.md#小球时间的统一低尾)只要 $G(s)\lesssim(\delta/s)^2G(\delta)$，$0<s\le\delta$。确实 $G(\delta/2)\lesssim G(\delta)$ 仍可取到足够的低质量谱，球内 $G$ 的行积分仍是 $O(\delta^3G(\delta))$。其余只用[停时小集](localarm.md)、[三点和二标记](closure.md)及[外加磁探针](../../non-gaussianity/branch/erasure.md)。故首越实际步列与端点正距离时，极限的首越前时间非零。反读时真实终点有密度，零面零测，故首越后时间也非零。这里在两端各用一次，不主张每次中段穿过面都支付正时间。
3. 由[全空间时钟](../../non-gaussianity/passage/whole.md)，写 $\widehat G(k)=\phi(|k|^2)$，
$$
       \Phi(l)=\alpha\phi(l^{-2})\asymp l,\quad
       \psi(v)=1/(\alpha\phi(v)),\quad
       P_u=\exp[-u\psi(-\Delta)] .
$$
   第一项的比较可对每个 Yukawa 质量把半径 $l$ 内的球积分与 Fourier 值比较。质量谱及逆核只用平移正性、反射和无接触。球内时钟换回全空间用[六面截断](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)。因此 $\mathbb M_{fg}$ 下可见时空轨迹的律为
$$
        \alpha^{-1}f(a)\,da\ P_a(dX)\ g(X_T)\,dT ,
$$
   其中 $P_a$ 是从 $a$ 出发、半群为 $P$ 的换时布朗运动。真实路径的时间空间图也可按[实走点集](../../non-gaussianity/passage/fiber.md#每个时刻的点集)取共同极限，记时刻 $s$ 的紧纤维为 $L_s$，含 $X_{s-},X_s$。在跳时使用[一次求和](../../non-gaussianity/passage/shape.md#一次求和)的核 $\mathcal P_{xy}(dL)$，给定可见整路只依赖跳跃的两端 $x,y$。其证明用[移动端点](../../non-gaussianity/passage/insert.md#移动一枚端点)及两时钟间的出界指示，不要求平方泡发散。这里 $\Phi(l)\gtrsim l^{3/2}$ 于 $l\le1$，所以[短时间估计](../../non-gaussianity/passage/short.md)和[双端同步](../../non-gaussianity/passage/instant.md)均可取其中的 $p=3/2$ 分支。

在[首越后换窗](../../non-gaussianity/passage/instant.md#真实首次出界的下一可见位置)的证明中保留报告的任一有界连续权。具体在 $S$ 后 $0<v<\epsilon$ 放一枚位置测试，保留后段折扣 $e^{-\lambda(T-S-v)}$。移终点后这枚标记之后的窗成为 $(\lambda+\psi(-\Delta))^{-1}g$。改用另一固定窗 $g_0$ 且不打折扣时该窗成为 $\alpha Gg_0$，故在紧支位置测试中乘两窗之比可以互换这两个积分。除以 $\epsilon$，由右连续和 $S<T$ 送 $\epsilon\to0$。对 $\lambda$ 用 Laplace 唯一性即得 (1)，其中 $\Lambda$ 由 $\mathbb M_{f g_0}$ 的相应位置边缘除以 $Gg_0$ 得出。比较可先在有界球内作，再截断总时间及位置取极限。共同选择时取可数稠密窗即可，固定紧集上全部筛选的质量都受无筛选桥端点密度控制。

## 不预先清掉负侧的位置

设 $F(d\omega,z)\,dz$ 为终窗未放入时的报告、终点联合测度。由 (1) 及去掉首越事件，
$$
          F(d\omega,z)=\int G(y-z)\Lambda(d\omega,dy),
                   \qquad 0\le F(\Omega,z)\le(Gf)(z).                \tag{4}
$$
这是全空间的等式，几乎处处理解。特别 $\Lambda$ 有限。对大 $l$，将 $z$ 在 $2l<|z|<3l$ 平均，左边至少 $c l^{-2}\Lambda\{|y|<l\}$，上界至多 $C_f l^{-2}$。

对支在正侧的测试，按[两侧真实前缀拼接](../../non-gaussianity/slow/march.md#前缀和内积)或[入口的反射证明](../../non-gaussianity/overlap/inside.md#开侧的势)，有
$$
           |F(A,h)|\le
                \|A\|_\infty\sqrt{G(f,\theta f)G(h,\theta h)} .
$$
这里 $A$ 为连续的报告权，$h$ 为实光滑终窗，$\theta$ 为零面反射。真实前缀的两份已用时间在反射面的两个开侧，拼接可从两端各自找回。对截断后前缀先在对称自由盒作反射，截断外的桥质量由六面界控制。这只用 $A$ 有界。写 $G(z-\theta z')$ 为法向实指数、切向 Fourier 的内积核。其特征向量随 $z$ 在半径 $c d$ 的复邻域内全纯，范数至多 $\sqrt{G(d e_1)}\lesssim d^{-1}$，因为正能量至少为横动量的模。由 Riesz 表示，$F(A,z)$ 在该邻域内全纯，界为 $C_f\|A\|_\infty/d$。Taylor 系数是 $C(\Omega)$ 的有界线性泛函，按总变差收敛得到测度值全纯版本。

令 $\mathcal L=\psi(-\Delta)$，其 Lévy 密度为 $J$。 由[逆核正谱 (1)](../../non-gaussianity/passage/whole.md)，无死亡项和布朗项，且
$$
          J(u)=\int\frac{v e^{-\sqrt v |u|}}{4\pi |u|}\,d\sigma(v)
                \lesssim |u|^{-4}.
$$
确实 $\sigma((0,v])\le 2\psi(v)\lesssim\sqrt v$，可按 $\sqrt v|u|$ 分档求和。$u\ne0$ 时将模长作复平方根，在 $c|u|$ 邻域仍有同一界。按 (4) 有 $\Lambda=\alpha \mathcal L F$ 作为分布。具体在紧支光滑测试上，$\mathcal L$ 的输出在无穷远为 $O((1+|z|)^{-4})$，与 $G$ 卷积得到原测试除以 $\alpha$，再用 $\Lambda$ 有限即可。

在 $z_0\in D$ 附近局部计算
$$
      \mathcal L F(z)=\operatorname{pv}\int (F(z)-F(y))J(z-y)\,dy .
$$
取上面的 $d$ 于 $z_0$，令 $\eta$ 为在 $|u|\le c_1 d$ 等于一、在 $|u|\ge2c_1d$ 等于零、梯度 $O(1/d)$ 的光滑截断。作变元 $y=z_0+u+\eta(u)(z-z_0)$，$c_1$ 足够小。实 $z$ 在更小的 $c_2d$ 邻域时为微分同胚，有界 Jacobian 是 $z$ 的仿射函数。在最内球补去奇的一次项，差的总变差至多 $C_f d^{-3}|u|^2$，积分至多 $C_f d^{-2}$。余下的核以 $C|u|^{-4}$ 控制，$F$ 移动时用复邻域的 $C_f/d$，在外部未移动时仅用 (4) 的实轴界。故变元后的式子在 $c_2d$ 复邻域仍全纯且总变差至多 $C_f d^{-2}$，Cauchy 即得 (2)。

对 (3)，取 $g_0$ 后用可见轨迹律。满足限制的首越时刻必有一次跳跃。将其放宽到所有 $s\le t$、$X_{s-}$ 在 $\{x_1\le-c\}$、$X_s\in dy$ 的跳跃，按补偿公式积分未来终窗及终止时间，得到
$$
      (Gg_0)(y)\,dy \int_0^t ds
               \int_{x_1\le-c}(P_s f)(x)J(y-x)\,dx .
$$
$J(y-x)\le C_c$，$\|P_s f\|_1\le\|f\|_1$。除以 $Gg_0$，再用 (2) 的连续性即得结论。

## 前缀自选的窄集

设 $Q\subset D$ 是距零面至少 $d$、边长 $c_3d$ 的立方体，$0<d\le1$，$c_3>0$ 固定充分小。令 $I=\{S\le t,\ B_1\le-c\}$。若给定报告在 $Q$ 中任取 Borel 集 $V(\omega)$，联合可测且 $|V(\omega)|\le v|Q|$，则
$$
  \boxed{\quad
      \mathbb M_{fg}\{H,\ I,\ T\le t,\ Y\in V(\omega)\}
          \le C t^2 |Q|\, v\, [1+\log(1/(dt))]^3 .
        \quad}                                                     \tag{5}
$$
右侧仅要求 $g$ 有一致的上确界，零面在固定有界范围移动且与 $f$ 保持正距时常数一致。

若每个第一坐标截面上的面积也至多为该截面面积的 $v$ 倍，(5) 中的幂次三可降为二。

取 $k=3$，有截面条件时固定第一坐标并取 $k=2$。在相应 $k$ 维立方体的同心两倍盒中用 (2) 的 Taylor 级数将 $\mathbf1_I r_y$ 按总次数截到 $n$ 阶。从 $n+1$ 起每个系数的总变差乘它在两倍盒中的单项式上界，合计至多 $C d^{-2} 2^{-n}$。取 $n\le C'(1+\log(1/(dt)))$ 使之至多 $t$。测度值多项式 $P_n$ 在两倍盒中的总变差由 (3) 至多 $C t$。

把两倍盒仿射换元为 $[-1,1]^k$，再逐坐标置 $v_i=\cos\theta_i$。把 $P_n$ 乘 $\prod_i\sin^2\theta_i$，用各坐标截到 $n+2$ 的 Fourier 核准确重现，核绝对值至多 $(2n+5)^k$。在原来的小盒内除去这个正弦乘积仅付常数，积分上的正弦平方吸收余弦换元的 Jacobian。因此小盒中 $P_n$ 可由两倍盒中 $P_n$ 的体积平均用 $C(n+1)^k$ 有界的核再生。先把输出位置限制到报告选出的集合，再对输入测度取总变差，输出体积只付 $v$ 倍。误差级数也可逐项按同一体积估计。$k=2$ 时最后再积分第一坐标。于是 $\Lambda$ 限在这些位置及 $I$ 上的质量至多 $C t v |Q|(n+1)^k$。最后 (1) 中 $0<u\le t$ 的积分至多 $t\|g\|_\infty/\alpha$，得到结论。

## 条件信息

还可让 $\mathcal E$ 是 (5) 所估的事件中取 $V=Q$ 时的任一可测子事件，设
$p=\mathbb M_{fg}(\mathcal E)/(t^2|Q|)>0$。按 $\mathcal E$ 归一为概率，记其分布为 $P$，$U_Q$ 为盒内均匀概率。则
$$
     D(P_{\omega,Y}\Vert P_\omega\otimes U_Q)
           \le \log(C/p)+3\log[1+\log(1/(dt))].
$$
若先给出第一坐标，仅计算 $Y'$ 关于 $\omega,Y_1$ 的条件律相对于截面均匀概率的平均相对熵，右侧的三可降至二。确实上节的重现及余项逐项估计在取输出位置积分以前已经给出如下界。把 $k=3$ 时的报告、$k=2$ 时的报告及第一坐标合称为 $W$，用 $U$ 表剩余 $k$ 坐标 $Z$ 的均匀参考律。则存在正测度 $\sigma(dW)$ 满足
$$
       P_{W,Z}\le\sigma\otimes U,\qquad
        \sigma(1)\le C p^{-1}[1+\log(1/(dt))]^k .
$$
在两倍盒内先对输入测度取总变差再积分，除以 $\mathbb M_{fg}(\mathcal E)$ 即给出它，限制到任意子事件只会减小左边。取 $\sigma$ 关于 $P_W$ 的绝对连续部分，条件密度的对数至多是 $\log(d\sigma_{\rm ac}/dP_W)$，再用 Jensen 即可。这是首越以前的经典资料对下一可见位置的信息上界。
