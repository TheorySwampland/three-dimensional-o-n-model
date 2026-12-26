# 一阶有严格正下界时的高次负增长

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 假设 [W](../normalization.md)。本页恢复物理坐标，记
$$
        H=P_u,\qquad p=P_v,\qquad Q=P_{y^2}=p(Y^2+R^2),\qquad
        R=\widehat R,\qquad V=\operatorname{Dom}\sqrt H\cap
                                        \operatorname{Dom}\sqrt Q .
$$
$L$ 是[抛物线精确速度 (5)](../action/speed.md#抛物线)的一次项，$H[e^{-isQ}v]=H[v]+sL[v]+s^2 Q[v]$。内积第二槽线性。对正整数 $m$ 记
$$
       \mathcal R_m(v)=\Re\{-i L(H^m v,v)\},\qquad
       r_m=\inf_v\frac{\mathcal R_m(v)}{\langle v,H^m v\rangle},
                                                                    \tag{1}
$$
下确界只用 $p$ 支在正紧段、$Q$ 支撑有界的 $v\in\operatorname{Dom}H^{m+1}$ 单位向量。因 $H=0$ 只余真空，分母严格正。允许 $r_m=-\infty$。$m=1$ 即[一阶平移曲率](../weakform/curvature.md#一个开盒中的检验)。

## 结论

每个 $r_m$ 可只在**任意一个**有非零谱投影的固定光面小盒内取高能极限。若磁极限非共形，必有下列至少一项。

* $r_1\le0$。
* 存在 $c>0$，对每个充分大的 $m$，都有 $r_m\le-e^{cm}$。

换言之，若
$$
     \boxed{\qquad r_1>0,\qquad
           \liminf_{m\to\infty}\frac1m\log(1+(-r_m)_+)=0 ,
              \qquad}                                               \tag{2}
$$
便有全阶磁共形。两项可以在不同小盒上检验，高次时每个 $m$ 都可重新选盒。第二项是额外条件，只要求沿无穷列的下界，没有给高次曲率任何预设的正号。尚未从 W 得出这两项。

如果只知某一个 $r_m\ge d=\Delta-1/2$，则已由[单阶判据](power.md#结论)及下面的横向分离得到共形。因而 (2) 的用途是保留任意小的严格正的一阶界，并用高次的一侧增长条件取代该特定阶的正号。

## 在任一开盒读取

固定[光面坐标](../copy/window.md) $z=(p,\sqrt Q,P_{f_1},\ldots,P_{f_l})$，有界开盒 $O$ 对 $p$ 正留白且 $\mathbf1_O(z)\ne0$。令 $r_{m,O}(E)$ 为 (1) 中另要求支在 $O$ 且 $E<H[v]<2E$ 的下确界。那么
$$
                       \lim_{E\to\infty} r_{m,O}(E)=r_m .           \tag{3}
$$
说明从[一阶复制](../weakform/curvature.md#光向移远及推进)到任意固定次的改动。首先，对 (1) 的测试，
$$
       \mathcal R_m(v)=\Re\left(
            \langle QH^m v,Hv\rangle
                           -\langle H^{m+1}v,Qv\rangle\right).
$$
因为 $H$ 的各次作用在 $Q$ 变量上不扩大支撑，由有限传播的余弦二阶差取幂即可。用 $F(\epsilon\sqrt H)\chi(z)$ 平滑，$F$ 为 Fourier 变换紧支的偶 Schwartz 函数，$F(0)=1$，$\chi$ 支在开盒内且在所取紧内盒附近为一。$H^j F(\epsilon\sqrt H)$ 在 $0\le j\le m+1$ 均有相同的有限传播，故需要 $Q$ 的地方可采用共同有界连续截断。这样在[光向复制](../copy/pair.md)中各项都由有界算子词读取，可把同一下界用于紧内盒内的张量和，最后撤去 $\epsilon$ 用 $H^{m+1}$ 图收敛。

取单位测试 $\omega$ 支在 $O$ 内更小一紧盒，并有全部 $H$ 矩，存在性由上述平滑给出。任取 (1) 中的 $v$，把它沿楔推进为 $v_a$，使 $H$ 乘 $a$，$Q,p,P_f$ 同时乘 $a^{-1}$，$L$ 不变。于是 $\zeta=\omega\otimes v_a$ 对大 $a$ 支在总读数的一个固定紧内盒。张量和 $H_\Sigma,Q_\Sigma$ 对应 $L_\Sigma=L^{(1)}+L^{(2)}$，由速度二次式或配对展开即见。二项式展开给
$$
     \mathcal R_{m,\Sigma}(\zeta)=a^m\mathcal R_m(v)+O(a^{m-1}),
   \qquad
     \langle\zeta,H_\Sigma^m\zeta\rangle
          =a^m\langle v,H^m v\rangle+O(a^{m-1}).
$$
第一式最高阶中 $L[\omega]\langle v,H^m v\rangle$ 为实数，故不贡献。取 $a=3E/(2H[v])$，与一阶时一样给出 (3)，并得所有充分大的能量档非空。

若 $r_m\ge d$，要把它用于[径向的 (1)](power.md#结论)，只须取 $p$ 正紧支波包、$Y$ 的实光滑紧支单位波包 $g_A(Y)=A^{-1/2}g(Y/A)$，和有界半径支撑的 $\operatorname{Dom}(\mathsf M^2)^{m+1}$ 单位向量。展开 $pH=-\partial_Y^2/4+\mathsf M^2/4$ 及 $L=L_Y+L_*$，$L_Y=i(Y\partial_Y+1/2)$。凡有横向动能正次幂的项按 $O(A^{-2})$ 消失，因 $L_Y$ 在此缩放下不变。横向一次项的零次动能读数乘径向实矩，亦无贡献。余项的共同 $p^{-m}$ 均值约去即可。

## 分离两段能量

以下先只假设 (2) 的第二项。选 $m\to\infty$ 使 $c_m=(-r_m)_+<\infty$ 且 $\log(1+c_m)=o(m)$。在 $v,H^m v\in V$ 且 $p$ 有正紧支撑的域上，Hermitian 形式
$$
       T_m(v,w)=\frac{-i}2\big(L(H^m v,w)-L(v,H^m w)\big)
                                      +c_m\langle v,H^m w\rangle
                                                                    \tag{4}
$$
为非负。确实先在 (1) 的域内由对角式成立。再同时对 $v,H^m v$ 作余弦平滑并截 $Q$，与[高次幂的图逼近](power.md#半径传播与低次幂)完全相同，用到 $\sqrt Q$ 的传播宽度不超过 $|t|/2$。

取 $v=F(H)v_0,\ w=G(H)w_0$，其中 $v_0,w_0\in V$ 有正紧 $p$ 支撑，$F,G$ 光滑紧支，$F$ 支在 $[A,B]$，$G$ 在正轴上支在 $[0,a]$，$0<a<A$。则
$$
             \boxed{\qquad L(v,w)=0.\qquad}                         \tag{5}
$$
为证，取 $a<a'<A'<A$，由 $\sqrt Q$ 与余弦的一次交换子界，
$$
       \|H^{-m}v\|_V\le C(m+1)^4(A')^{-m},\qquad
       \|H^m w\|_V\le C(m+1)^4(a')^m.
$$
例如将 $x^{-2m}F(x^2)$ 与 $x^{2m}G(x^2)$ 的 Fourier 绝对零阶和一阶矩用至多四阶导数的积分上盖。因支撑固定、前一份避开零，得到所写界。$H^{-m}v$ 只指相应能段内的函数演算。把 (4) 用于 $H^{-m}v$ 与 $w$，两端对角读数之积至多
$$
          C(1+c_m)^2(m+1)^8(a'/A')^m\longrightarrow0 .
$$
故混合读数趋零。混合式最后一项因两段互离为零，$L(H^{-m}v,H^m w)$ 也趋零，剩下 (5)。

## 同时作真实时间平移

对 $v,w$ 仍取上述光滑截能测试，现不要求两段分离。函数
$$
                    t\longmapsto L(e^{itH}v,e^{itH}w)
$$
按 (5) 在 Fourier 端只支于零。具体地，将两份能量窗按大小小于 $\epsilon$ 的区间光滑分割。每一片的 $V$ 值时间向量的 Fourier 支撑就在相应的能段中。可对时间先用 Schwartz 测试积分，回到 Hilbert 空间后用谱定理，再用 $V$ 到 Hilbert 空间的嵌入单射即得。故每一对的频率支撑在两段之差内。这里两份谱支撑紧，标量配对的 Fourier 卷积可直接用紧支分布张量积定义。互离的区间对按 (5) 消失，只余 $[-2\epsilon,2\epsilon]$。令 $\epsilon\downarrow0$ 得结论。

另一方面由[抛物线速度的一次上盖](../weakform/curvature.md#把下界用在整条平移轨道上)，
$$
      \|\sqrt Q e^{itH}v\|\le\|\sqrt Q v\|+|t|\|\sqrt H v\|.
$$
所用证明只依赖精确速度与有限传播，以一阶导数的模积分即可，不用该文另设的曲率下界。对角上 $|L[\xi]|\le2\sqrt{H[\xi]Q[\xi]}$，极化得当前函数至多一次增长。因此它是实参数的一次多项式，二阶导数为零。所取测试随 $t$ 在 $V$ 中可逐阶求导，因能量窗光滑紧支。于零处有
$$
        L(H^2 v,w)-2 L(Hv,Hw)+L(v,H^2 w)=0 .                          \tag{6}
$$
在各槽再乘 $H$ 的任意非负整数次幂，得到同样的恒等式。因而固定 $m$ 时，序列 $L(H^j v,H^{m-j}v)$ 对 $j=0,\ldots,m$ 仿射。取 $m=2k+1$，由其端点差和中间两项之差得
$$
                  \mathcal R_{2k+1}(v)=
                         (2k+1)\mathcal R_1(H^k v).                  \tag{7}
$$
一旦 $r_1>0$，取 $k$ 使 $(2k+1) r_1\ge d$，于是 (7) 给 $\mathcal R_{2k+1}(v)\ge d\langle v,H^{2k+1}v\rangle$。可用 $F(H/n)v$ 撤去光滑截能，其中 $F$ 紧支在零附近为一。$F(H/n)$ 在 $V$ 中强趋于恒等，由 $\sqrt Q$ 与余弦的一次交换子界即可，故不等式延至 (1) 的原测试。由[单阶判据](power.md#结论)得到全阶共形。于是 (2) 成立。若非共形而第一项有严格正下界，则第二项的下极限严格大于零，恰给所称指数负增长。
