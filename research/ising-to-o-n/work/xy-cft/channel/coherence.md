# 两侧热扰动的整盒稳定长度与二荷场的锐阈值

**条件定理，研究推导待复核。** 三维零场自由 XY 的 $\beta_\chi$，原态 $\mu$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。写 $G,K$ 为普通及二荷的复二点，$X_R,Y_R$ 为它们在 $Q_R$ 的和。对充分小的 $\tau\ne0$ 置
$$
         n=n(|\tau|)
             =\min\{m\ge1:\ \tau^2 m^3Y_m\ge1\}.
$$
在原作用上逐点增加 $\tau F_x$，其中 $F_x=\tau_x^{\rm shift}F$，模板 $F$ 实、有界、固定半径，在内部共同半周反号下不变。允许正负两侧。取一份平移不变的扰动态 $\nu_\tau$，为该有限范围作用的 Gibbs 态。以下对 Borel 模板也成立，只要所用的态存在。

## 完整角表

令 $\gamma\in(1/2,3/4)$ 为[比熵比较](specific.md)的常数。对 $1\le R\le n$，
$$
  \boxed{\qquad
      \|(\nu_\tau)_{Q_R}-\mu_{Q_R}\|_1
                             \le C_F (R/n)^\gamma .
         \qquad}                                                    \tag{1}
$$
若 $\nu_\tau$ 保持共同反号，右边换成 $C_F(R/n)^{2\gamma}$，一般态在半周商记录也有后一式。若 $R\le c_F n$，普通磁窗和局部半周偶窗取[两种方差单位](specific.md#磁窗和局部偶窗)，二次矩之差至多 $C_F (R/n)^{2\gamma}$。当扰动是所有近邻边同时增减逆温度时，故在 $R=o(n)$ 保留整盒真角、任意固定个磁窗的联合弱极限，且在零场自由极限保留这些磁窗的全部固定矩和复紧集指数矩。

对单轴二荷扰动 $F_x=Z_x=\cos 2\theta_x$，取扰动后自由盒穷竭的任一弱极限。下文证明 $R/n\to\infty$ 时两份整盒律渐近互相奇异。于是 (1) 的长度作为一般半周偶扰动的统一尺度不能增大。

为证，记 $B_m$ 为边长 $m$ 的格立方，以 $\widehat F_x=F_x-E_\mu F_x$ 居中。给定外角时，$\nu_\tau$ 的盒内条件密度与
$$
         \exp\big\{\tau\sum_{x\in B_m}\widehat F_x\big\}
$$
乘 $\mu$ 的盒内密度只相差归一化和边界因子。精确地，右边只留整个模板支撑在 $B_m$ 内的中心。因为不相同的穿壁项总数 $O_F(m^2)$ 且各项一致有界，对任意两张外角比较再积分，得到
$$
          \frac{d(\nu_\tau)_{B_m}}{d\mu_{B_m}}
                 \le e^{C_F m^2}
                \frac{\exp\{\tau\sum_x\widehat F_x\}}
                            {E_\mu\exp\{\tau\sum_x\widehat F_x\}} .
$$
分母至少一。用 Jensen 给相对熵上盖为密度平方积分的对数。由[统一半周偶增压 (4)](nematic.md)，
$$
          \limsup_m m^{-3}
            D_{\rm KL}((\nu_\tau)_{B_m}\Vert\mu_{B_m})
                    \le C_F \tau^2Y_n\le C_F' n^{-3}.
$$
这里场乘固定倍数仍可沿用同一 $n$，因为在该文按边长 $n$ 的分割中每盒费用仍是常数。现在对[比熵与整盒比较 (1)–(4)](specific.md)直接代入，得到上述各项。

## 温度、磁化与质量

以 $p(\beta)$ 为每点的零场对数配分，$e_0$ 为原自由态每点的三个正向键点积之和的期望。以下只在这一节取扰动为逆温度改变量 $\tau$。于是
$$
   \boxed{\begin{aligned}
       0&\le p(\beta_\chi+\tau)-p(\beta_\chi)-\tau e_0\le C n^{-3},\\
       |\partial_\pm p(\beta_\chi+\tau)-e_0|
                     &\le C\sqrt{Y_n/n^3},\\
       |\nu_\tau(s_0)| &\le C\sqrt{X_n/n^3},\\
       \chi(\beta_\chi-|\tau|)&\ge c X_n .
   \end{aligned}}                                                    \tag{2}
$$
$\chi$ 采用全格自由态点积二点的和。磁化界允许取沿实场趋于零的平移不变极限，不须预制定序阈值。压强由[全部局部偶扰动](nematic.md)取热力学极限，导数由 $\tau,0,2\tau$ 的割线得到。磁化界将每点期望写成半径 $\lfloor c_F n\rfloor$ 的均值，用前述磁窗二次矩及固定倍率比较。对下侧磁化率，原态在该盒上的均匀磁窗二次矩有统一正下界，因为二点非负且固定倍率放大 $X$ 至多付常数。把 $c_F$ 再取足够小，变动图二次矩仍有正下界，得到末式。

再假设非零全格距磁极限。写 $D=D_2$，原场维数 $\Delta$。则
$$
    n=|\tau|^{-1/(3-D)+o(1)},\quad
    |\nu_\tau(s_0)|\le|\tau|^{\Delta/(3-D)+o(1)},\quad
    \chi(\beta_\chi-|\tau|)
                        \ge|\tau|^{-(3-2\Delta)/(3-D)+o(1)}.
$$
由[二荷及普通盒和的正规变化](../integrated.md)即得。

同一全格距假设下，定义下侧的轴向质量
$$
         m_b=\lim_{l\to\infty}-l^{-1}\log G_b(l e_1),
                        \qquad b=\beta_\chi-|\tau|,
$$
由[轴向反射](../../os/reflection.md)的对数凸性存在。则 $m_b\le C/n$。确实在 $Q_R$ 中取相距 $c R$ 的两只半径 $c'R$ 磁窗，$R=\lfloor c_F n\rfloor$。原态下按磁单位的配对由正的全格距二点有固定下界。用前述二次矩比较及极化，再减小 $c_F$，下侧图仍有下界。于是某一对相距至少 $cR$ 的点的二点不小于 $c_1 X_R/R^3$。由[轴向上盖与坐标单调性](../../infrared/scale.md)，取 $l=\lfloor c R\rfloor$，有
$$
        c_2 X_R/R^3\le G_b(l e_1)
                  \le e^{-m_b(l-\lfloor l/2\rfloor)}
                         G_b(\lfloor l/2\rfloor e_1)
                  \le C e^{-m_b l/2} X_R/R^3 .
$$
中间用轴向对数凸性，末步用铁磁增边回原态。消去盒单位即证。

## 二荷和的相对上界

不用全格距假设，仍有
$$
               \frac{Y_R}{Y_r}\le C(R/r)^{3-4\gamma}
                                 \qquad(1\le r\le R).
                                                                    \tag{3}
$$
以边长 $r$ 的格立方铺满边长 $\asymp R$ 的大立方。每块的 $\sum Z_x$ 在全格及同心半径 $8r$ 的自由盒上的二阶范数至多 $C\sqrt{r^3Y_r}$，由 Ginibre。按[内部字符的两端预测单位](character.md)，相距 $k$ 个盒长的两块配对至多 $C r^3Y_r(1+k)^{-4\gamma}$，近距离用原二阶矩。
大盒二次矩至少 $c R^3Y_R$，求和得到 (3)。结合[二荷体压强 (3)](nematic.md)及 $s^2 n(s)^3 Y_{n(s)}\asymp1$ 给
$$
            P_2(t s)\le C t^{6/(6-4\gamma)}P_2(s)
                           \qquad(0<t\le1,\ 0<s\le s_0).
                                                                    \tag{4}
$$
确实取 $R=n(ts), r=n(s)$，有 $t^{-2}\le C(R/r)^{6-4\gamma}$，再取体积倒数。所得幂严格超过一。

## 真正达到稳定长度的扰动

取 $s=|\tau|$，通过整体转角可令扰动为 $s\cos2\theta$。由 Ginibre 增边，各角余弦矩沿自由盒穷竭有极限，正弦矩为零，故极限 $\nu_s$ 唯一且平移不变。令 $L\ge2 n(s)$，$U=\sum_{x\in B_L} Z_x$，则存在只依赖模型的 $c>0$ 使
$$
     \mu\{s U\ge c (L/n)^3\}
        +\nu_s\{s U<c(L/n)^3\}
                          \le C e^{-c'(L/n)^3}.                    \tag{5}
$$
为证，在 $B_L$ 内铺不交的 $B_n$。各盒在原态的 $s$ 场增压至少固定正数，由[二荷压强下界](nematic.md)的二阶项。由 Ginibre 正关联，
$$
                         \log E_\mu e^{sU}\ge c_0(L/n)^3 .
$$
又 $Z_i=2\cos^2\theta_i-1$，振幅平方有[格条件](../stress/label.md#端记录的序)，在任意位置乘以 $e^{s_i Z_i}$ 后仍有格条件。因而只在 $B_L$ 加 $s$ 场的律在振幅平方上被全空间加场的律随机上盖。先在有限自由盒使用再送穷竭即可。
取 $c=c_0/2$，则 (5) 左边第二项至多
$$
                     e^{c(L/n)^3}/E_\mu e^{sU}
                                      \le e^{-c(L/n)^3}.
$$
第一项按 $t s$ 的指数 Markov 估计，至多
$$
        \exp\{-ct(L/n)^3+L^3P_2(t s)\}
                    \le \exp\{(-ct+C t^{6/(6-4\gamma)})(L/n)^3\}.
$$
取 $t>0$ 充分小即得 (5)。所用判别事件在共同反号下不变。对原态与真实二荷场扰动态，(1) 与 (5) 因此给出同一个长度两侧的整盒、乃至半周商记录的总变差阈值。
