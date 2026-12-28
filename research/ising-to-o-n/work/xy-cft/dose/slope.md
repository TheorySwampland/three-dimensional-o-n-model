# 正质量紧段的原格斜率

**原格研究推导，待复核。** 固定给出一份临界磁聚点 $Q$ 的列，$m_R(t)=R m_{\rm ax}(\beta_c-t/T_R)$。仅在[同一列的质量系数](mass.md#结论) $M_Q>0$ 的情形，任意 $J\Subset(0,\infty)$ 上有
$$
                 \boxed{\qquad
                   (m_R)'_\pm(t)\longrightarrow
                         (M_Q/y)t^{1/y-1}
                    \quad\text{一致}.
                          \qquad}                                  \tag{1}
$$
这里 $y=3-e(Q)$。特别 $\tau_R=t_R/T_R$、$t_R\to t>0$ 时，
$$
            \frac{-\tau_R m_{\rm ax}'(\beta_c-\tau_R)}
                       {m_{\rm ax}(\beta_c-\tau_R)}
                           \to\frac1y ,
$$
任取单侧，变量换向时左右互换。未在此处断言任意原温度列给同一指数。

## 体积估计

[大环面 T48](../../../../particle-vortex-duality/work/crossover/large.md)的估计有如下全轴版本。取充分大二幂 $n$，$D(f)=D^\circ_{nR,R}(f,0)$ 用[团直径 (1)](period.md#只按团直径截断)，对 $\|f\|_\infty,\|h\|_\infty\le L$ 有
$$
 \begin{aligned}
    |D(f)|&\le e^{C_L n^3}\quad (f\text{ 复}),\\
    |\partial_h\log D(f)|&\le C_L n^3\quad (f\text{ 实}),\\
    \log |D(f+zh)/D(f)|&\le C_L n^3 |z|\log(2/|z|)
                 \quad(f\text{ 实},\ 0<|z|\le1/2).
 \end{aligned}                                                      \tag{2}
$$

核对依赖。首式只用[小团和第 $K$ 邻居的森林](table.md#森林界的逐项输入)在环距上的版本，计费按胞内占数 $d_x$ 用
$W_x=1+\sum_z 2^{-|x-z|_\infty}d_z$。按原文的[逐胞根分摊](../../../../particle-vortex-duality/work/crossover/large.md#任意有界复表)，总阶 $N$ 的给定占数贡献至多 $(CL)^N(1+N/n^3)^{-(1-a/3)N/K}$，只用 $a(1+1/K)<3$。占数表数至多 $2^{N+n^3}$，故首式成立。第二式对每胞同号方向，先将距离大于 $2R$ 的背景换到常值 $L$ 或 $-L$。Ginibre 给真实导数上、下界，(1) 号直径截断的真空导数完全相同。取足够大的固定二幂倍 $\ell/R$，在[八胞比较 (2)](repeat.md#结论)适用的一胞中按实分母和 Cauchy 得一致界。逐胞求和给第二式。最后按原文[半盘调和测度](../../../../particle-vortex-duality/work/crossover/large.md#小复参数)得末式，复 $h$ 时先沿真实方向作一次增量。此步不需要实轴以外的无零性。

## 窗的间隔

按[可见质量定标](mass.md#结论)，在稍大的正紧段上有 $0<c_0\le m_R(t)\le C_0$。取周期横截面边长 $nR$，$a_n(t)$ 为零荷及一荷的转移首值对数差乘 $R$。由[有源双盖](../../../../particle-vortex-duality/work/mass/cover.md)与[真空迹估计 (4)](../../../../particle-vortex-duality/work/thermal/bend.md#一个薄层的算符范数)，
$$
          |a_n(t)-m_R(t)|\le C e^{-cn},\qquad
            1\le\operatorname{Tr}(T_b/\lambda_0)^{nR}
                                      \le 1+C e^{-cn}.
$$
后一式仅用双盖和正质量的柱曲率，不使用同文的低热维数复温证明。$T_b$ 是一步对称转移，$\lambda_0$ 其首值。

使用[T48 的两窗组合](../../../../particle-vortex-duality/work/crossover/slope.md#两窗的组合)。在 $R$ 步的中间一半作任一时间剖面 $|u_i|\le1$ 的温差 $-zu_i/T_R$，扣去临界均值项及准确的团直径差。把此段复制成时间方向反射共轭交替的 $n$ 份，所有减项精确相加，由 (2) 在 $|z|\le n^{-3}$ 给未开根的对数上盖 $C\log(2n)$。于是单段转移除去 $\lambda_0^R$ 后有一致算子上界。零荷及一荷首态在零点的段矩阵元分别为一和 $e^{-a_n(t)}$，均有一致正下界，故各自对数的二次导数至多付 $C n^6$。

令 $l=\lfloor R/8\rfloor$。同一度量下，两段指示窗的二阶差取长度 $2l$ 和 $l$，按各自长度平均后的两倍长窗减短窗。此时在时间距不大于 $l$ 处协方差权恰为一。零荷与一荷相减，近处真空项严格消去。
余下长距离项只须上盖零荷。按[T48 的时间协方差 (6)–(8)](../../../../particle-vortex-duality/work/crossover/slope.md#时间协方差)，用长度 $\lfloor l/8\rfloor$、起点相距 $\lfloor l/2\rfloor$ 的两窗。最近键中点相距超过 $R/32$，故所扣的混合二次项为零。每对距离至多 $l$，由固定截面正转移得到第 $l$ 项至多 $C n^6/l^2$。其后按真空迹的间隙求和，乘 $R$ 仍至多 $C n^6$。从而 $a_n''(t)\le C n^6$，没有使用一荷内部共同谱隙。

取 $n\asymp B\log(e/h)$，$B$ 充分大，得
$$
           m_R(t+h)+m_R(t-h)-2m_R(t)
                                      \le C_J h^2\log^6(e/h).
$$
对每一固定格距，$m_R$ 在该段也由周期近似的局部一致性连续。按[单侧割线 (5)–(7)](../../../../particle-vortex-duality/work/thermal/lipschitz.md#单侧导数)的二进求和，改用对数六次幂，误差仍是 $O(h\log^6(e/h))$。这给出两单侧导数存在，并夹在向右、向左的割线斜率之间，至多损上述误差。固定 $h$ 后用 (1) 所引的移动质量收敛，再送 $h$ 至零即得结论。
