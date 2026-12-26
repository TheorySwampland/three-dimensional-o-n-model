# 温度形变的局部误差和高质量谱

**条件推导，待复核。** 三维零场最近邻 XY，$\beta_c=\beta_\chi$，沿自由盒耗尽。取[有界标准柱及热尺度](../thermal/block.md)，$T_R=R^3p_R$，$d_0<2$，采用该页的磁尺度界 $\Delta_*<1$。可取[最小幂包络](../thermal/unit.md#最小幂包络)。第一节不需共形、应力、非退化热差或齐次性。对升温只用[整空间背景](../thermal/background.md)，对两侧温区使用[两侧压强](../thermal/pressure.md)、[有限前缀接线](../thermal/prefix.md)及[两侧局部截断](../thermal/cold.md)。下文把截断的使用条件明确列出。

## 局部误差严格优于一次

固定 $L<\infty$，任意实表
$$
                  |J_e-\beta_c|\le L/T_R .
$$
对 $1\le s\le R$，以格步 $s$ 为单位，读固定 $k$ 枚磁窗与 $m$ 枚流窗。磁窗为 $z_s s^{-3}\sum_x f(x/s)s_x$，$z_s\asymp1/v_s$，$v_s^2=X_s^c/s^3$。流窗在边中点取 $s^{-1}a_i(w_e/s)$，或取线积分。记 $\mathcal R_s^J$ 为[实际相位微分](../thermal/partition.md#结论及接触约定)取原点的这份读数。它包括所有同边项。允许共同平移。各窗在固定紧集，磁窗上确界及流窗 $C^{0,\alpha}$ 范数至多一，$\max(1/2,d_0-1)<\alpha<1$。

设 $\gamma>1/2$ 是局部截断所允许的[小接线幂](../thermal/prefix.md)，可依赖 $L$ 及固定几何倍数。可减小到 $\gamma<1$。对任意
$$
                1<p<\min(2\gamma,3-d_0)
$$
有
$$
        \boxed{\quad
          |\mathcal R_s^J-\mathcal R_s^{\beta_c}|
                                   \le C_{L,p,k,m}(s/R)^p .
          \quad}                                                    \tag{1}
$$
所有比较使用相同的临界磁单位。这里 $\gamma$ 取到能够同时处理下述固定上盖 $L'$ 的值。不改变 $p$ 的上限时，常数仍可依赖窗支撑。若只读升温 $J_e\le\beta_c$，可用[临界接线幂](../thermal/collar.md#结论)。

### 两个局部输入

* 对中心半径 $O(s)$ 的上述读数，若两张真实表在 $Q_l$ 的内部边相同，$l\ge C_*s$，且均介于零和 $\beta_c+L'/T_l$ 之间，则差至多 $C(s/l)^\sigma$，任意 $\sigma<2\gamma$。这里 $Q_l$ 是格点最大范数盒。只在固定倍率以内使用两侧截断，即将有限前缀尺度取为 $l$ 或其固定倍数。热侧直接用[背景截断 (2)](../thermal/background.md#结论)。还使用在局部单位下真实表的同阶有界性。
* 对支在 $Q_{2l}$、逆温为 $\beta_c+b/T_l$ 的紧支表，$b$ 及单个实热参数方向均一致有界。在单位 $l$ 下，任意固定次热参数导数一致有界，付每个磁窗的上确界与每个流窗的 $C^{0,\alpha}$ 范数。由[近热对的矩形求和](../thermal/blend.md#取极限)的归一分子级数及[真分母下界](../thermal/volume.md#归一化和尾部)得到。支撑固定，级数系数在任意有界的复热表上一致可和，实参数导数可先对分子、分母微分再取商。此处只用格距一致估计，无需在每个 $l$ 上取热极限。对于较大的 $d_0$ 应使用[先求和的近对](../thermal/block.md)，未将热对的逐位置界外推到二。

### 按圈插值

先取 $s\ll R$，用以 $s$ 为单位的充分大固定倍数 $l_0=C_*s$。从 $l_0$ 起二进扩大到最后一个 $l_N\le R$。以 $Q_{l_j}$ 截断真实温变，盒外置临界。初项和临界值的差由第二项输入为 $O((s/R)^{3-d_0})$，因为
$$
             T_l/T_R\le C(l/R)^{3-d_0}\qquad(1\le l\le R).
 \tag{2}
$$
最后一项和未截断值的差由第一项输入为 $O((s/R)^\sigma)$。向内取整或按起点而非两端截断只需把共同内部半径减一。

对相邻两盒 $Q_l,Q_{2l}$，令 $J(\tau)$ 保持内盒真实温度，外盒以外取临界，中间新加的热表为
$$
               J_e(\tau)=\beta_c+\tau b_e/T_l,\qquad
                    b_e=T_R(J_e-\beta_c).
$$
取 $0\le\tau\le A$，$A>1+\sup_{l\le R}T_l/T_R$ 固定。比较
$$
           F(\tau)=\mathcal R_s^{J(\tau)}
                             -\mathcal R_s^{J(0)} .
$$
全表以 $l$ 为单位只需固定上盖 $L'$，无需让 $\tau$ 范围随 $l/R$ 缩小。足够大 $l$ 时耦合全非负。由第一项输入，
$$
                    \sup_{[0,A]}|F|\le C(s/l)^\sigma .
$$
由第二项输入，对每个固定正整数 $n$，
$$
              \sup_{[0,A]}|F^{(n)}|\le C_n(l/s)^K,
                           \qquad K=3k+(1+\alpha)m .
$$
关键是 $K$ 与 $n$ 无关。把窗从 $s$ 改写到 $l$，磁幅付 $(l/s)^3 z_s/z_l\le C(l/s)^3$，流幅连 Hölder 付 $(l/s)^{1+\alpha}$。热盒与求导方向在 $l$ 单位下始终有界。

在 $0\le\tau\le A-1$ 用步长 $h=c_n(s/l)^{(K+\sigma)/n}$ 的单边 $n$ 点差商估计 $F'$。Taylor 到 $n-1$ 阶给
$$
      |F'(\tau)|\le C_n\big(h^{-1}(s/l)^\sigma
                         +h^{n-1}(l/s)^K\big)
                   \le C'_n(s/l)^{\sigma-(K+\sigma)/n}.
$$
先取 $p<\sigma<2\gamma$，再取 $n$ 充分大使末项幂 $\sigma'>p$。积分到 $\tau=T_l/T_R$，两盒读数之差至多
$$
                        C (s/l)^{\sigma'}(l/R)^{3-d_0}.
$$
二进求和给 (1)，因为两个指数都严格大于 $p$。$s$ 与 $R$ 可比时用局部有界性。有限个过小 $s$ 可把起步 $l_0$ 增到固定门槛并使用同一紧支导数界，或把读数放进该固定门槛的单位盒中。证明只给一阶温差使用高阶导数，未对整空间温度参数作解析延拓。

## 同尺度的短距极限

先在同一格距列 $R^{-1}$ 上取实际及临界的共同响应聚点，再令 $\ell\downarrow0$。对于 $s=\lfloor\ell R\rfloor$，(1) 给每个固定阶的局部响应与相同缩窗的临界值相差 $O(\ell^p)$。若临界磁场满足[共形磁矩 M](template.md)，则在极限中流窗用
$$
        a^{(\ell)}(x)=\ell^{-1}a(x/\ell),
       \qquad f^{(\ell)}(x)=\ell^{\Delta-3} f(x/\ell)
                     \quad\text{用于磁窗}.
$$
确实每个固定 $\ell$，$v_s^2/v_R^2\to\ell^{-2\Delta}$ 由临界盒和及无接触二点得到；$z_s$ 可选为 $1/v_s$ 的同一常数倍。取整可将连续窗在每个固定 $\ell$ 下按相同实际倍率更新。一般磁列只需保留两边相同的 $s$ 单位。

因此两侧温区在任意相同的一列放大倍率上有相同的局部聚点，包括固定阶的相位接触。实际温度不必在空间上齐次。这里没有预设原临界多流已按伸缩律变换。若还给出[临界投影取等](equality.md)并使用互离流窗，则每枚流都读作同一个临界维数二磁模板。未取等时，[弱三阶 R8](weak.md)也足以在只有一枚互离流时改用临界磁初级 $V$。

## 齐次表的完整二点

以下只取齐次 $\beta_R$，满足 $|\beta_R-\beta_c|\le L/T_R$。以 $K_{\beta_R}$ 表净流协方差，按[背景相位](../current/start.md)在同边保留二阶项。对实际表和临界表，在同一再取列有
$$
 \begin{aligned}
 R\widehat K(p/R)&\longrightarrow F(|p|)\Pi(p),
      &F(u)&=\int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M),\\
 R^4 K_{ij}(\lfloor R x\rfloor)&\longrightarrow D_{ij}(x),
      &D_{ij}(x)&=\int_{[0,\infty)}
            (\partial_i\partial_j-\delta_{ij}\Delta_x)
                        \frac{e^{-M|x|}}{4\pi|x|}\,d\rho(M)\quad(x\ne0).
 \end{aligned}                                                      \tag{3}
$$
这里 $\Pi(p)=I-pp^{\mathsf T}/|p|^2$，$d\rho\ge0$，$F(u)\le C(1+u)$。下标 $c,b$ 分别指临界及实际表。$F_c(u)\le Cu$。升温 $\beta_R\le\beta_c$ 时 $F_b\le F_c$，降温 $\beta_R\ge\beta_c$ 时反向。只允许后一情形有 $\rho_b(\{0\})>0$，不预设其严格性。温差符号可按需再选一次。

说明降温侧的使用。对每个 $1\ll s\le R$，(1) 和临界方差给固定一枚有旋流窗的实际 $s$ 单位方差一致有界。因此
$$
         \sup_{1\le s\le R} s\big(\widehat K_{00,\beta_R}(0,1/s,0)
                                         +2-2\cos(1/s)\big)\le C .
 \tag{4}
$$
用[单个窗口的逆换算](../match/pair.md#一个窗读出尺度)。这里不需实际温度低于临界逆温。具体地，原图 $0\preceq K\preceq\beta_R I$，沿横向的反射正性给[轴向 Stieltjes 式 (7)](../../../ising-to-o-n/work/ward/step.md#单步控制与泡图)。[各向乘子界 (10)–(11)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)只用两横向单调性、面对角、固定非零频率的二阶导数界和该凹性。离零导数可将有正间隙的两组单键作任意高次差分，代价为距离的相应负幂乘 $C\sup_R\beta_R^2$，用正转移及[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md)即可，不需磁混合。若 (4) 失败，在失败的 $s\to\infty$ 上按左式归一，所得轴向乘子在一处趋于一，按同一平滑、紧性和[双镜面转角](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#为何接触二次项不改变转角)有非零旋转协变极限，对所选有旋窗的方差严格正，矛盾。该论证不使用[原温度下磁二点的下界](../match/pair.md#单键估计传入极限)。

现在按[两点紧性与轴向分解](../bound/heating.md#二次型比较给逐温度的紧性)用实际温度的 (4)，即得 (3)。对 $|p|\ge1$ 在全频界中取 $s=\max(1,\lfloor R/|p|\rfloor)$，得 $R\|\widehat K(p/R)\|\le C(1+|p|)$，故无二次接触。实际与临界间的序只用[虚偏移增边的二次比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)。未将该序换成逐质量区间的序。

## 强于一次的误差消去接触差

对任一上节允许的 $p$，以下用 $u>0$ 表频率，$q$ 表微分多重指标。有
$$
 \begin{aligned}
     |\partial^q(D_c-D_b)(x)|&\le C_q |x|^{-4-|q|+p}
                                                     &&(0<|x|\le1),\\
     |F_c(u)-F_b(u)|&\le C u^{1-p} &&(u\ge1).
 \end{aligned}                                                      \tag{5}
$$
完整响应差在位置空间局部可积，没有额外的原点分布。升温时整个矩阵全局可积，积分为零。降温时迹仍全局可积，且
$$
                   \int\operatorname{tr}(D_b-D_c)(x)\,d^3x
                                            =2\rho_b(\{0\}).
 \tag{6}
$$

先在 (1) 选稍大的 $p'>p$。将 $D_c-D_b$ 按 $\ell^4(D_c-D_b)(\ell x)$ 放在固定紧环带，由 (3) 与 $\rho([0,b])\le2F(b)$ 得任意固定阶导数一致有界，其两个互离测试窗的配对按 (1) 为 $O(\ell^{p'})$。取质量一的光滑消矩核，宽 $\delta$，对两端各作一次平均，一端还可带 $q$ 次微分。每窗的 Hölder 费用至多 $C\delta^{-3-\alpha-|q|}$。误差由 Taylor 到任意固定高阶 $n$ 控制在 $C_n\delta^n$。取 $\delta=\ell^a$，先取 $a$ 足够小以吸收窗损，再取 $n$ 大使 $an>p$，即得第一行。

在 $|x|\ge1$，由 (3) 有全部导数的 $C_q |x|^{-3-|q|}$ 上界，升温时可改成 $C_q |x|^{-4-|q|}$。将离点矩阵差按局部可积函数延拓，作二进光滑环带分割。在半径 $t\le1$ 的带对其 Fourier 变换估计为 $C_n t^{p-1}(1+tu)^{-n}$，半径 $t>1$ 则是 $C_n(1+tu)^{-n}$，由相应导数分部积分即可。故 $u\ge1$ 时和为 $O(u^{1-p})$。完整响应差与该延拓之差支在位置原点，其 Fourier 乘子为多项式。由 (3) 至多一次，偶性只余常矩阵。两份完整乘子均横向，沿每条动量射线趋无穷时局部可积延拓的变换趋零，故该常矩阵作用在每个方向上为零。这给 (5) 第二行及接触结论。

两边的离点迹均为
$$
             -\frac1{2\pi |x|}\int M^2 e^{-M|x|}\,d\rho(M).
$$
即使有零质量原子，每份迹在 $|x|\ge1$ 也绝对可积，按径向积分只付 $C\int_{M>0}(1+M)e^{-M}\,d\rho$。取差后全局可积，故其 Fourier 变换在零连续。由 (3) 的横向秩二及 $F_b(0+)=\rho_b(\{0\})$ 得 (6)。升温时矩阵每个分量的零频同样可直接读取。

## 高质量环带

记 $\rho_{a,\ell}=\ell(M\mapsto\ell M)_*\rho_a$，$a=c,b$。由 (3)，$\rho_{a,\ell}([0,A])\le C(\ell+A)$，带 $(1+M^2)^{-1}$ 的尾在 $A\ge1$ 一致为 $O(1/A)$。任取 $\ell\downarrow0$ 的共同模糊聚点，(5) 使其 Stieltjes 乘子在每个固定 $u>0$ 相同，因为缩后乘子为 $\ell F_a(u/\ell)$。唯一性可将 $(1+M^2)^{-1}d\rho$ 按 $t=(1+M^2)^{-1}$ 推前至 $[0,1]$，在 $u^2=1$ 展开 $F(u)/u^2$ 读出全部多项式矩。因此
$$
                       \rho_{b,\ell}-\rho_{c,\ell}
                                     \longrightarrow0
                   \quad\text{在紧支连续测试上}.
$$
这没有要求临界的缩放测度有唯一极限。

若同列临界理论有[磁投影谱下界](spectrum.md) $d\rho_c\ge\pi C\,dM$，则任意 $0\le A<B<\infty$，
$$
   \boxed{\quad
       \liminf_{U\to\infty}\frac{\rho_b((UA,UB))}{U}
                  \ge\pi C(B-A),\qquad
       \liminf_{U\to\infty}F_b(U)/U\ge\frac{\pi^2 C}{2}.
   \quad}                                                          \tag{7}
$$
[磁应力识别](weak.md)可取 $C=\|V_i\|^2$，只用[零 Casimir 投影识别](weight.md)时取 $C=C_J$。若临界谱取等，则 (7) 两式有极限且取等，乘子还有 (5) 的绝对误差。这里限制的是高质量端，未在热态每个固定区间断言同一下界。

## 总谱重的 Abel 补偿

假设升温，写 $D_F=F_c-F_b\ge0$。以下结论不使用 (7)。令
$$
        E(r)=\int e^{-rM}(d\rho_c-d\rho_b),\qquad r>0 .
$$
则
$$
    E(r)=\frac2\pi\int_0^\infty\frac{\sin(ru)}u D_F(u)\,du,
              \qquad E(0+)=0,\qquad
             |E(r)-E(s)|\le C|r-s|^{p-1}\quad(|r-s|\le1).
 \tag{8}
$$
确实先在 $r>0$ 上作光滑紧支测试，其正弦变换在无穷快降，在原点为 $O(u)$，可逐份交换积分。固定质量时
$\int_0^\infty \sin(ru)u/(u^2+M^2)\,du=\pi e^{-rM}/2$
由一维 Yukawa 核 Fourier 变换取导数得到，$M=0$ 用极限。合并两份后 (5) 保证积分在无穷绝对收敛。两正弦之差至多 $\min(2,u|r-s|)$，故在零连续取零且有 (8) 的 Hölder 估计。

对 $0<\alpha<p-1$，还得到
$$
   \boxed{\quad
     \lim_{r\downarrow0}\int M^\alpha e^{-rM}(d\rho_b-d\rho_c)
       =\frac{2\sin(\pi\alpha/2)}{\pi}
             \int_0^\infty u^{\alpha-1} D_F(u)\,du\ \ge0 .
    \quad}                                                         \tag{9}
$$
事实上左边取限前等于
$$
            \frac{\alpha}{\Gamma(1-\alpha)}
                 \int_0^\infty (E(r+t)-E(r))t^{-1-\alpha}\,dt .
$$
固定 $r>0$ 可逐份用 $M^\alpha$ 的 Laplace 差分式。向零取限用 (8)，大 $t$ 由 $\rho_a([0,A])\le C(1+A)$ 给一致界。代入 (8) 后可绝对换序，因 $\int_0^\infty |\sin(ut)|t^{-1-\alpha}dt=C_\alpha u^\alpha$。有号积分的常数是 $\Gamma(1-\alpha)\sin(\pi\alpha/2)/\alpha$，分部积分后给余弦核加正指数阻尼再撤去即可。若两份谱不同，乘子序与唯一性使 (9) 严格正。降温时 (8) 保持原符号，(9) 反向，允许零质量原子。这里 $p<2$，故不取临界端点 $\alpha=1$。

特别地，若升温时 $\mu=\liminf Rm(\beta_R)>0$，[原格偶部谱隙](../bound/heating.md#质量下限和零动量斜率)给 $\rho_b([0,2\mu))=0$。在 (7) 的临界下界下取任意有限 $s\le2\mu$，有
$$
       (\rho_b-\rho_c)_+([s,\infty))
          \ge \rho_c([0,s))\ge \pi C s .
$$
这里正部按局部 Radon 测度的 Jordan 分解取。由 (8) 的总 Abel 差趋零，先对 $[0,s)$ 取限，再在其余区域只保留正部即得。故去掉的低质量谱重必有更高质量部分补回；即使同一频率的乘子处处减小，也不能用逐区间的测度单调性描述升温。没有断言补偿集中在哪个固定端点，也没有识别实际流谱底。
