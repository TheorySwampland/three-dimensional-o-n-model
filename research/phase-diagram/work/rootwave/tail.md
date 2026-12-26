# 固定序号以外直到面积以下的角根尺度

研究推导，待复核。沿用[半盒角根](angles.md)的周期立方盒、$0<r\le r_*$、$V r\to R>0$，$L$ 沿二次幂，$V=L^3$。写
$$
     v_{a,L}=\frac1{\sqrt{2\lambda_{a,L}}}=L u_{a,L},
           \qquad d=m_*(\beta)R .
$$
于是余弦根为 $2v_{a,L}^2-1$。以下 $\beta$ 固定，或 $\beta_L\to\beta>0$。

## 三个区间

有序时，对任意 $a=a(L)\to\infty$，
$$
 \boxed{\begin{array}{c|c}
       \text{序号}&\text{角根的位置}\\ \hline
        a\ll L& v_{a,L}\sim\pi a/d\\
        a/L\to s\in(0,\infty)&
              v_{a,L}\sim L\,U_\rho(s)\\
        L\ll a\ll L^2&
              v_{a,L}\sim\pi^2 a^2/(64\rho d L).
 \end{array}}                                                       \tag{1}
$$
$U_\rho(s)$ 由[同阶密度 (2)](angles.md#结论)积分到质量 $s$ 得到，另依赖 $d$。零磁化时，三个区间内将 $v_{a,L}$ 分别除以 $a,L,a^2/L$，均趋于无穷。固定序号有序时则 $v_{a,L}\to j_a/d$，这由[半盒极限 (5)](parity.md#真实最近邻变温)把 $j$ 改成 $d$ 即得。这里 $j_a$ 为单球面特征函数第 $a$ 个正根。零磁化时固定序号也趋于无穷，因为两个半盒均值趋于零。若在有序点取物理首根，$d=j_1$。零磁化时这里用的是 $Vr$ 有界的场幅，不能将其替换成首根。

## 较小尺度的互补单荷

记半盒两种单荷源的实际强度为 $h$，其对数配分比为 $D_L(h)$，见[表面项](shore.md)。若 $hV\to\infty$ 而 $hL^2\to0$，则沿全部偶边长
$$
                         D_L(h)/(h V)\to m_*(\beta).                 \tag{2}
$$
为此令 $\sigma$ 为半盒符号。先在实数 $t$ 上考察
$$
     f_L(t)=\frac1{hV}\log
           \left\langle e^{h\sum_i(X_i+t\sigma_i Y_i)}\right\rangle_0 .
$$
有 $f_L(0)\to m$，由[小场压强 (3)](rank.md#有序时的所有前段)。实场 $hX$ 下对 $Y$ 的零和表有[周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)，故
$$
                      0\le f_L(t)-f_L(0)\le C t^2 hL^2.
$$
由[实铁磁锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，对数在 $|\operatorname{Im}t|<1$ 内全纯，紧集上实部一致有界。故在该条带内仍局部一致趋于 $m$。取 $t=\mathrm i(1-\epsilon)$，两半的主荷强度为 $(1-\epsilon/2)h$，另有反荷 $\epsilon h/2$。用[单表代价 (6)](liouville.md#沿横场方向延拓)和非负系数，将它们换成单荷时对 $f_L$ 至多付 $C\sqrt\epsilon$。送 $\epsilon\downarrow0$ 即得 (2)。

## 角压强的两个尺度

写
$$
  G_L(y)=\log\frac{F_r(-1-2y^2)}{F_r(-1)}
                      =\sum_a\log(1+y^2/v_{a,L}^2).
$$
则任意 $y\to\infty$ 满足以下两式中相应的一式，
$$
 \boxed{\begin{aligned}
       G_L(y)/y&\to d                  &&(y\ll L),\\
       G_L(y)/\sqrt{Ly}&\to 8\sqrt{2\rho d}
                                        &&(L\ll y\ll V).
       \end{aligned}}                                                   \tag{3}
$$
第二式在 $\rho=d=0$ 时仍按零解释。先考虑主荷为 $h=(Vr)(y+\sqrt{1+y^2})/(2V)$，无反荷。此时 $hV\sim R y$，(3) 分别由 (2) 与[两缝表面项 (1)](shore.md#结论)给出。再用[处理小负源的证明](angles.md#两枚小的负荷源)，具体如下。

主荷 $h$ 保持不动，两半分别补入 $-z/(V^2 h)$ 的异号反荷，记与无反荷时的配分比为 $T_L(h,z)$。显然在 $z=0$ 为一，用单表代价给出
$$
                      |T_L(h,z)|\le e^{C\sqrt{|z|}+C|z|/(Vh)} .
$$
实际 $z=(Vr)^2/4$，故只取绝对值即得上界。对下界在任一下极限子列内，先固定 $0<d'<R$，改取主荷 $h'=d'y/V$，使 $T_L(h',\cdot)$ 取子列收敛到不恒零的整函数。在 $d'<R'<R$ 选取极限在 $z=(R')^2/4$ 非零的点。对应的幅度 $r'=R'/V$ 严格小于 $r$ 且角参数 $y'\sim (d'/R') y<y$。由[逐角根次序](inertia.md#各个角根及总荷的比较)，此配分除以 $F_{r'}(-1)$ 给原比的下界。两个归一分母都趋于一，故送 $d'\uparrow R$ 即得下界。

## 数根

对 $Y\to\infty$，分别取 $Y\ll L$ 或 $L\ll Y\ll V$，置 $H=Y$ 或 $\sqrt{LY}$。由 (3)，对任意 $t>0$，
$$
       \frac1H\sum_a\log(1+Y^2t^2/v_{a,L}^2)
               \to \begin{cases}
                    d t,\\
                    8\sqrt{2\rho d t}.
                 \end{cases}
$$
与[密度反演](angles.md#密度的反演)一样，两端截断后得到 $H^{-1}\sum_a\delta_{v_{a,L}/Y}$ 在 $[0,\infty)$ 的局部弱极限。对数核微分给出的 Stieltjes 变换将密度分别确定为
$$
                          \frac d\pi,\qquad
                          \frac{4\sqrt{\rho d}}{\pi\sqrt u}.
$$
第二式也可直接用 $\int_0^\infty x^{-1/2}(1+x^2)^{-1}dx=\pi/\sqrt2$ 检验。取 $Y=a$ 或 $a^2/L$，按极限质量一处的两侧夹逼即得 (1) 的首末两行。中间一行由[同阶角谱](angles.md)给出。该方法还没有处理 $a$ 与面积 $L^2$ 同阶时的角根，那一段所对应的互补单荷强度已不趋零。
