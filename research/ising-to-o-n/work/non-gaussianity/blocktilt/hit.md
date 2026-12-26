# 在单侧预测中保留整份触面余量

**研究推导，待复核。** 使用[未去迹的场](trace.md)的三维零场最近邻单位球面、固定有限 $N\ge5$、偶周期磁化率端点和该温度的周期热力学极限。假设 W、可积二荷纪录及整张二点核饱和 $K=4\alpha^2G^2$。本页给出[单侧预测](../onset/reflection.md)的改进，和[单色改圈的反向界](pressure.md)合用。

## 结论

用第一坐标零层为分面，$\theta$ 表镜射，$x$ 为严格正侧点。令 $w\ge0$ 非零，光滑紧支在严格负侧，记
$$
 \begin{aligned}
       h&=G(x-\theta x),\qquad g(y)=G(x-y),\\
       J_w&=\int w(y)g(y)^2\,dy,\qquad
       T_w=\iint w(y) w(z)g(y)G(y-z)g(z)\,dy\,dz,\\
       h_*&=\sup_w J_w^2/T_w .
 \end{aligned}                                                        \tag{1}
$$
$h_*$ 是将 $g$ 与 $G$ 的能量作比较时只取负侧非负窗的最优平方商。换成普通窗 $\mu(y)=w(y)g(y)$，就是 $(\int g\mu)^2/(\mu,\mu)_G$。对任意实色 $a$、任意有界非负 $\Psi$，只读负侧的 $H_a$ 资料，有
$$
     \boxed{\qquad \mathbb E[\Psi H_a(x)]
                          \le\frac\alpha2(h-h_*)\mathbb E\Psi .\qquad} \tag{2}
$$
$H_a$ 是[单色余项 (7)](trace.md#单独恢复余项的一次迹)，正侧点值在与负侧资料的配对中按概率窗逼近。由反射平方和二点连续性，这是对固定正侧点定义的线性泛函，且可用负侧二阶范数逼近 $\Psi$。特别，(2) 可用 $\Psi=e^{tH_a(v)}$，$t$ 为任意实数，$v$ 光滑紧支在负侧。

## 在有限图留下一根闭路

取五根正交单位色 $a,b,n,c,d$，主动块为 $n,c,d$，其余为被动块。取有限偶周期图，分面 $S$ 同时含零层和周期对面。$\Pi$ 为两面上的全部自旋，$\mu_+$ 为给定 $\Pi$ 后的正侧条件期望。$i$ 为正侧内点，$v_\Pi$ 为 $\Pi$ 可测的单位向量，垂直于 $\mu_+(s_i)$。$F\ge0$ 有界，只使用**负侧被动坐标**。记 $U^\circ/N$ 为在正侧以穿向 $S$ 的边作实场后，两根 $i$ 端在内部直接接通的单色质量。由[实向量协方差 (1)](../../continuity/real-wick.md#被标记的一条路)，
$$
  \mathbb E F\left[(v_\Pi\cdot s_i)^2-(n\cdot s_i)^2\right]
       \le-\mathbb E F\left[(n\cdot s_i)^2-U^\circ/N\right].
                                                                    \tag{3}
$$

给定全图的被动坐标，剩下的三轴是固定逐点半径的零场球面。在这张条件图中按[时间表和独立染色](../coloring/limit.md#给定颜色)取无色真空圈，各圈染成 $n,c,d$ 三色之一。总时间为各点主动平方半径，$T_i^\gamma$ 为第 $\gamma$ 枚圈在 $i$ 的未定标时间。则
$$
     \mathbb E F\left[(n\cdot s_i)^2-U^\circ/N\right]
           =\mathbb E F\sum_{\gamma:\xi_\gamma=n}
                           T_i^\gamma\mathbf1_{\{\gamma\text{ 触及 }S\}} .
                                                                    \tag{4}
$$
这里右端只对主动圈求和。为核对等式，在左端先处理直接项。给定 $\Pi$ 积分正侧时，用内部从 $i$ 到自身的普通路，裸步权和实际时间及改半径配分比，外腿用 $s^n$ 而非 $\sqrt2 s^n$。故直接项有[普通链 (4)](../traceaxis/active.md#普通链的绝对时间)的一半质量，所有路径留在正开侧。把两半重新合上，由于 $F$ 只读负侧，不受已走的路影响，每条路径的配分比成为全图扣掉这条路后读 $F$ 的积分除以原配分。穿向面的边也含扣后的实际半径。这正是将同一条指定路放进主动块、被动坐标在原处读取的[两块卷积 (1)–(2)](../traceaxis/color.md#一份公共的底层测度)。给定被动坐标后，在三轴图上由[开根公式](../plateau/hit.md#从开根回到真空表)，保留不触面者，得到 $n$ 色圈在 $i$ 的时间之和，限于不触面。全根质量同理，或直接用总时间乘 $1/3$。相减即得 (4)。这一证明没有在给定整张面后对触面项逐记录断言非负。

## 用两、三枚标记收费

在三轴上取 $U=nn^\top-cc^\top$、$M=nn^\top+cc^\top-2dd^\top$，其余位置为零。写
$$
       \ell_\gamma=L_{\gamma,R}(w)
                     =\frac1{R^3 b_R}\sum_j w(j/R) T_j^\gamma,\qquad
       R_k=\mathbb E F\sum_{\gamma:\xi_\gamma=n}
                          \frac{T_i^\gamma}{b_R}\ell_\gamma^k,
                     \quad k=1,2 .
$$
用 $D_U(i)=s_i^\top U s_i/b_R$，在窗上另乘 $R^{-3}$ 求和。由主动圈的独立均匀染色，
$$
 \begin{aligned}
     2R_1&=\mathbb E[F D_U(i)D_U(w)],\\
     2R_2&=\mathbb E[F D_U(i)D_U(w)D_M(w)] .
 \end{aligned}                                                       \tag{5}
$$
每一项含不同圈时至少一枚颜色单独出现，取平均为零。同圈颜色系数都是 $2/3$，指定 $n$ 色的系数为 $1/3$。这两式不需要指定圈的到面次序。

只要 $T_i^\gamma\ell_\gamma>0$，就必触及 $S$。故由 (3)–(5) 和 Cauchy，
$$
        \frac1{b_R}\mathbb E F
             \left[(v_\Pi\cdot s_i)^2-(n\cdot s_i)^2\right]
                              \le -R_1^2/R_2 .                       \tag{6}
$$
零除零取零。这里先在有限图给触面的总质量下界，没有对格距极限中哪些圈仍实际触面另作假设。

## 用被动轴抬高磁场

令 $i/R\to x$。取负侧光滑紧支非负非零窗 $f$。用被动坐标实现 $\Psi$，因 $H_a$ 由 $E_{aa^\top-bb^\top}$ 一份差按[局部公式](trace.md#单独恢复余项的一次迹)取得，而 $E_{aa^\top-bb^\top}$ 只须这两根轴的真张量及局部磁平方。先作有限表上的有界连续逼近，再在固定精度下送热力学及格距，最后改善逼近。取
$$
       F=\Psi_R\exp\{s X_b(f)-s^2G(f,f)/2\},
                         \qquad s>0,
$$
其中 $X$ 用磁场单位。固定 $s$ 先取极限，所需截断可用磁指数界和真张量窗的固定高矩放开。

由[饱和的条件矩 (1)](saturate.md#结论)和磁场与余项的独立，在 (5) 得到
$$
               R_1\longrightarrow\alpha^2 J_w\mathbb E\Psi,\qquad
               R_2\longrightarrow2\alpha^3 T_w\mathbb E\Psi .
                                                                    \tag{7}
$$
具体地，给定被动余项后的 $E_U E_U$ 和 $E_U E_U E_M$ 各给一份磁平方的矩。主动磁平方另给同样一份，均与用于测试的 $X_b$ 独立，磁、余项交叉项为零或在均值中消失。特别是唯一可能剩下的两枚 $Q_U$ 乘一枚 $E_M$，给定被动资料后由三轴对称性为零。点 $i$ 先用真面预测替换为平滑窗，这一步只须零场反射平方与负侧乘积的二阶界，见[二荷只在反射后平滑](../plateau/hit.md#二荷只在反射后平滑)。整个 (7) 与 $s$ 无关。

取 $m_R=\sqrt{2/g_R}\,\mu_+(s_i)$，在 (6) 中选
$$
             v_\Pi=\frac{(b\cdot m_R)a-(a\cdot m_R)b}
                             {\sqrt{(b\cdot m_R)^2+(a\cdot m_R)^2}},
$$
零分母时在相应平面任选。左侧正是[借第三个分量选方向](../onset/reflection.md#借第三个分量选方向)的左侧。固定 $s$ 的极限中给定真面的点张量预测分成余预测与 $\alpha(mm^\top-|m|^2 I/N)/2$。磁预测 $m$ 为协方差 $h I$ 的高斯，在上述指数下仅 $b$ 方向增加 $s(G*f)(x)$。按所引的配对公式 (3)，先读被动余项测试及全部磁预测，余预测在一次配对中可以与磁项分开。故令 $s\to\infty$，$v_\Pi v_\Pi^\top\to aa^\top$，左侧极限为
$$
            \mathbb E[\Psi (H_a(x)-H_n(x))]
                               -\tfrac{\alpha}2 h\,\mathbb E\Psi .
$$
这一步先对垂直方向使用了 $v_\Pi\cdot m_R=0$。由[另色条件中心 (8)](trace.md#条件矩和指数)，$H_n$ 的配对为零。将 (7) 代回 (6)，对 $w$ 取上确界即得 (2)。
