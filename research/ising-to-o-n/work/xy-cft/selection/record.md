# 只在磁二点的单侧纪录上检验高阶词

**原格表示与条件选择，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$。只用同色自旋沿一条格轴的二点数列，可以预先指定哪些中心需要[磁词的连续检验](../fixed/continuous.md)。该数列读出的斜率在原格已有统一上界。下文未由模型推出所选中心上的高阶配对符号。

## 一条格轴

取[方差单位](../normalization.md) $b(a)$，$Y_t$ 为格距 $e^{-t}$ 时的场律。写
$$
       g(x)=\langle s_0^1 s_{\lfloor x\rfloor e_1}^1\rangle
                     \qquad(x\ge0)
$$
为格轴上的单分量磁二点，$\omega=e^{i\pi/4}$，并令
$$
 \begin{aligned}
        w(u)&=\frac1{\Gamma(3/2)^2}
          \int_0^u \sqrt{v(u-v)}
                     \exp[-\omega v-\bar\omega(u-v)]\,dv,\\
        B(t)&=8\pi e^{3t}\int_0^\infty w(u)\,g(e^t u)\,du .
 \end{aligned}
$$
$w$ 为实数，由 $v\leftrightarrow u-v$ 可知，$|w(u)|\lesssim u^2 e^{-u/\sqrt 2}$。按两个 Gamma 积分相乘，
$$
     \int_0^\infty w(u)e^{-uE}\,du
             =[(E+\omega)(E+\bar\omega)]^{-3/2}
             =|(1+\omega E)^{-3/2}|^2 .
$$
第一式只在 $E\ge0$ 使用，各自的幂取主支。下文不要求 $w$ 非负。

沿任一 $t_i\to\infty$、$Y_{t_i}\to P$，一致于实数 $s$ 的紧区间，有
$$
 \boxed{\qquad
    \frac{B(t_i+s)}{e^{3t_i} b(e^{-t_i})^2}
     \longrightarrow M_P(s)
        =8\pi e^{2s}\int_0^\infty |(1+\omega E)^{-3/2}|^2
                                         m_P(e^{-s}E)\,dE .
       \qquad}                                                     \tag{1}
$$
$m_P$ 是[无接触的轴谱密度](../fixed/continuous.md#轴谱的统一控制)，$M_P$ 与[四分之一转角 (4)](../fixed/quarter.md#真二点的上盖)一致。

确实，置 $R=e^{t_i}$，由[分离磁点的解析图](../../ward/flux/chart.md#结论)及[方差单位的双边可比](../normalization.md)，对 $z$ 在正半轴的紧段，
$$
             \frac{g(Rz)}{b(1/R)^2}\longrightarrow
                k_P(z)=\int_0^\infty e^{-zE}m_P(E)\,dE .
$$
[全尺度两核比值 (3)](../aperture/history.md#只用两核的比值)的前件由[全尺度二荷增长](../cofinal/bound.md#从命中纪录到相邻的全部半径)给出，故左侧有上盖 $C(1+z^{-p})$，$1<p<3/2$。在 $Rz<1$ 时用单点上界及 $b(1/R)^2\gtrsim R^{-p}$。将 $z=e^s u$ 代入，用 $|w|$ 上盖取极限，再按轴谱表示交换积分，换能量变元即得 (1)。

由 $M_P(0)$ 在全部聚点上的正下界和有限上界，以及场的紧性，
$$
       B(t)\asymp e^{3t} b(e^{-t})^2>0\qquad(t\text{ 充分大}).
$$
取 $h(t)=\log B(t)$，在左侧用一个固定早期允许值作常数延拓。对任意实 $s,t$ 有
$$
               |h(t+s)-h(t)|\lesssim 1+|s|.
$$
这由 (1) 在 $|s|\le1$ 上给出的统一上界逐段相加即可，早期所用的有界段由 $B$ 连续且为正得到。连续性只须对 $u$ 积分时略去可数个格点跳跃。

## 纪录条件

用[连续非负余项 (5)](../fixed/continuous.md#连续非负余项)的 $D,T,k_*$，连续配对函数改记为 $f$。取
$$
 \begin{gathered}
    K(u)=\int_{|u|}^\infty \frac{v-|u|}{\pi\cosh v}\,dv,\qquad
    k_*=\int K,\qquad \zeta(u)=e^{-u^2}/\sqrt\pi,\qquad
                    W=K*\zeta/k_*,\\
    d(t)=-\int_{\mathbb R} W'(u)[h(t+u)-h(t)]\,du,\\
    d_0(P)=\int \zeta(u)D(S_uP)\,du,\qquad
    f_0(P)=\int \zeta(u)f(S_uP)\,du,\qquad
    T_0(P)=\int \zeta(u)T(S_uP)\,du .
 \end{gathered}
$$
$d$ 为有界光滑函数，所有固定阶导数有共同上界。事实上 $W$ 的各阶导数有指数尾，积分常数项总为零，可改为固定 $h$ 而逐次微分平移核。沿 (1) 的任一列，
$$
 \boxed{\qquad
     d(t_i+s)\longrightarrow d_0(S_sP),\qquad
     k_* d'(t_i+s)\longrightarrow f_0(S_sP)+T_0(S_sP)
       \qquad}                                                     \tag{2}
$$
在实数 $s$ 的紧区间上一致成立。由 (1) 得 $h(t_i+s)-h(t_i)\to L_P(s)-L_P(0)$，$L_P=\log M_P$。用上一节的线性上盖和 $W$ 的导数支配，再分部积分，第一项的极限为
$\int W(u)L_P'(s+u)\,du$，正是 $d_0(S_sP)$。第二项用同一极限的导数和 $k_*D'=f+T$。

取[平静场](passage.md#一对有序的聚点) $E_\infty$。只在其中的下列两类点要求 $f_0(P)\ge0$，
$$
      \sup_{s\ge0} d_0(S_sP)=d_0(P)
             \qquad\text{或}\qquad
      \inf_{s\le0} d_0(S_sP)=d_0(P).                               \tag{3}
$$
这已足以取得[过渡时的有序不动聚点](passage.md#各找一次有限移动)和全部不动场的共形性。事实上两种情形都使 $d_0(S_sP)$ 在零点的导数非正。因 $T_0\ge0$，(2) 给 $T_0(P)=0$。正高斯权使整条轨道 $T=0$，故全阶共形，尤其伸缩不动。其余点在过去和未来各有一次严格移动，恰是所引 (8)。在 (3) 上的非负性还可替换为 $f_0(P)+\theta T_0(P)\ge0$，其中 $\theta<1$ 可依赖场。

## 原格筛选

在给定的两只分离小盒中，对 $f_0$ 按[固定外腿的有界内读数](../fixed/column.md#只读单个外腿)取一列精度为 $1/m$ 的真格配对 $A_m(t)$。令 $\mathcal I_n$ 为以下中心 $(k,t)$，
$$
 \begin{gathered}
     k\ge n,\qquad t\ge T_k+n,\qquad
       \operatorname{osc}_{[t-n,t+n]} M_k\le 1/n,\\
     \sup_{0\le s\le n} [d(t+s)-d(t)]\le 1/n
                  \quad\text{或}\quad
     \sup_{-n\le s\le0} [d(t)-d(t+s)]\le 1/n .
 \end{gathered}
$$
第一行和第二行同时满足，第二行只须其一。单盘势的取法见[过渡的格点配对 (9)](passage.md#固定一列真格配对)。则 (3) 所需的检验等价于
$$
 \boxed{\qquad
        \lim_{m\to\infty}\lim_{n\to\infty}
             \sup_{(k,t)\in\mathcal I_n} [A_m(t)]_-=0 .
       \qquad}                                                     \tag{4}
$$
任一沿 $n\to\infty$ 实现的聚点都在 $E_\infty$ 中，取同一侧的子列后由 (2) 满足 (3)。反向对每一个 (3) 中的场，先固定 $n$，再在其实现列上用 (2) 及平静性，晚期中心均属 $\mathcal I_n$。各表固定时沿场收敛的真实格距读数趋于相应场配对。故内极限与 (3) 中 $[f_0]_-$ 的上确界相差至多 $1/m$，空集取零。这里没有对所有平静中心索要统一符号，决定是否检查的第二行只读同一条格轴上的二点。

若采用 (3) 的逐场 $\theta<1$，由上文仍有 $T_0=0$，从而场已不动，导数必为零，故 $f_0=0$。因此逐场放宽与 (4) 实际等效。

若把第一行只留 $t\ge n$，就在全部聚点上作相同的纪录选择。此时 (4) 加上[不动场的完美集访问条件](../isolation/passage.md#轨道和角势)已足以给出全列唯一和全阶共形。用[有界次移动](passage.md#有界次移动)时可取势恒零。同样的真实配对符号在此较大范围仍待证明。
