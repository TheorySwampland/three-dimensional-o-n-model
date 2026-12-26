# 真磁通的质量支撑必达单极质量的两倍以下

**研究推导，待复核。** 取[连续点词](packet.md#结论)的齐次 GG 同列极限，$J=*(db+2\pi m)/(2\pi)$ 按[真实面线积分](../current/puncture.md#同一份原格族)取连续值。令 $\rho$ 为[纯磁通的质量测度](../gauge/spectrum.md#从法向读数取零横动量)，即
$$
        \Sigma_J(k)=c_e^2 (|k|^2I-kk^{\mathsf T})
                       \int\frac{d\rho(M)}{|k|^2+M^2},
              \qquad c_e=e/(2\pi).
$$
仅此处的真空二点使用[真磁通的全旋转](../diagonal/rotation.md#结论)，带点词不预设全旋转。记 $m_J=\inf\operatorname{supp}\rho$，$m_b$ 为磁荷 $b$ 的点源率。

## 结论

对任意有限集合 $D\subset(0,\infty)$，有
$$
     \boxed{\qquad
         \inf(\operatorname{supp}\rho\setminus D)
                               \le 2\inf_{b\ne0}m_b .
     \qquad}                                                       \tag{1}
$$
空集的下确界按 $+\infty$。特别 $m_J\le 2m_b$，且
$$
   \rho(\{0\})=0
     \quad\Longrightarrow\quad
      \operatorname{supp}\rho\cap[0,2\inf_{b\ne0}m_b+\delta]
        \ \text{有无穷多点}\quad(\delta>0).
                                                                    \tag{2}
$$
故若真磁通有隙，删去任意多个但有限个低端向量粒子后，剩余阈值仍不超过任一带荷质量的两倍。在有隙基线 $m_J>0$ 上，这给出比单独使用基线隙更强的全荷共同下界，即磁通质量支撑**首个聚点**的一半。若 $m_J=2m_1>0$，则 $m_b\ge m_1$ 对所有非零 $b$ 成立，而且 $2m_1$ 不可能是孤立质量。若 $\inf_{b\ne0}m_b=0$ 则 $m_J=0$，此时 (1) 没有排除仅在零质量处有孤立的 Goldstone 极点。

证明将[两种排序下的荷交换子](../thermal/edge.md#两个排序及横向读取)用于指数奇性的点单极。真磁通有多项式能量界，单极只需要固定一侧留隙的估计。最后可以对交换子打任意有限阶的波算子多项式，保持空间总荷。

## 两种单场的能量界

取 $H,P$ 为时间及空间生成元，$P_L=\mathbf1_{H\le L}$，$\Pi_i=\mathbf1_{i\le H<i+1}$。按[尖谱锥](addition.md#尖锥常数)，$H\ge |P|$。在开时间板上插入一枚真实 $J_E^\alpha$，板算子在整份点词空间中有
$$
                   \|D_\ell(f)\|\le C c_e\|f\|_{L^2(\mathbb R^3)} .
$$
用[原 Maxwell 的带荷流板](../lattice/charge.md#原-maxwell-的带荷流板)在点词相位间传极限即可。于是有相容的点矩阵元
$$
                 \|P_L J_E^\alpha(0,0)P_L\|\le C c_e L^{3/2}.
                                                                    \tag{3}
$$
具体按[能带反演](../insertion/energy.md#在能带上反演平均)，在 $P_L$ 上先解时间和空间平移的分布微分方程，读数为
$$
       e^{-uH} U(x) A_{L,\alpha} U(-x) e^{-(\ell-u)H},
                    \qquad 0<u<\ell .
$$
乘逆指数后各坐标分布导数均为零，故 $A_{L,\alpha}$ 为常算子。方程可在任意两个单位向量之间逐次解，有限带上的 $H,P$ 有界，幂级数在紧支测试上范数收敛。用中心在 $(\ell/2,0)$、三个方向宽 $r=c/L$ 的单位质量光滑平均，$\ell=4r$。去掉两端中心传播后，与 $A_{L,\alpha}$ 相差至多 $(e^{C r L}-1)\|A_{L,\alpha}\|$。固定 $c$ 足够小，吸收后由平均的 $L^2$ 范数得 (3)。板相接使矩阵元与板宽无关，压低截止相容。法向 $J_E^0$ 自伴，切向反自伴。记 $J^0=J_E^0$，本文仅取法向实时间矩阵元。由正时间拼接和 (3)，其真空频动量正谱在每个有限能带由
$$
        c_e^2\,\frac{|p|^2}{2\sqrt{M^2+|p|^2}}\,
                  d\rho(M)\,\frac{d^2p}{(2\pi)^2},
                 \qquad E=\sqrt{M^2+|p|^2}                          \tag{4}
$$
给出。由上面的法向二点公式先涂抹空间和留正时间，再由谱唯一性即可，无需给接触项取实时间值。

记 $V=\mathcal M_b(0)$ 为[时间零带间的点单极](../bound/sandwich.md#结论)，在欧氏正侧加入荷 $-b$，$b\ne0$。对每个固定 $a>0$ 及某个 $\lambda>\sqrt{\pi b^2/e^2}$ 有
$$
     \|\Pi_i V e^{-aH}\|+\|\Pi_i V^* e^{-aH}\|
                       \le C_{a,\lambda}e^{\lambda\sqrt{i+1}} .     \tag{5}
$$
这是[一侧撤到零 (13)](../bound/sandwich.md#一侧撤到零时的临界能量权)，在任意实紧增量段适用。下文不要求 $C_{a,\lambda}$ 随 $a\downarrow0$ 有特定上界。

## 真空到一荷的跃变

令 $\Psi_{s,y}=e^{-sH}U(y)V^*\Omega$，$s>0$，其中 $U(y)$ 是空间平移。以 $u$ 表流的相对欧氏时间，在两种排序读
$$
 \begin{aligned}
   F_-^\alpha(u,x;\Psi)&=
          \langle\Omega,J_E^\alpha(x)e^{uH}V\Psi\rangle ,
                                             &&u<0,\\
   F_+^\alpha(u,x;\Psi)&=
          \langle\Omega,V e^{-uH}J_E^\alpha(x)e^{uH}\Psi\rangle ,
                                             &&0<u<s .
 \end{aligned}                                                      \tag{6}
$$
对 $\Psi=\Psi_{s,y}$ 由 (3)、(5) 在各自开竖带内全纯，在实轴是同一欧氏三点的两份限制。可先用三处互离的小板读，再令流测试收缩。两侧有正传播足以绝对求和，分离点值由[联合极限](../current/puncture.md#结论)识别。

若 $|x_j|>d>0$，取 $y$ 充分小使同一轴也有 $|x_j-y_j|>d$。沿该轴作反射，把流单独放在外侧，得到关于 $u$ 在 $|\Im u|<d$ 的共同全纯延拓。确实空带可留宽 $d'>d$，变化只在 $e^{-d'H_{\rm 横}} e^{\pm iu P_{\rm 原时}}$ 中，由 (4) 所用的尖锥界控制。流侧留正间隙的反射范数用 (3)。两点侧自身相距至少 $s$，与各自镜像也有固定间隔，反射范数由[分离四点上界](../current/puncture.md#结论)控制。相符性在两个实开区间分别成立，故给出两竖带交到这份横带时的共同取值。

取实光滑紧支 $\chi$ 在原点附近为一，$\operatorname{supp}\nabla\chi$ 到原点的最大范数距离大于 $d$，令
$$
       Q_\pm(u)=\int \chi(x) F_\pm^0(u,x;\Psi)\,d^2x .
$$
由[真实外荷 Ward](../current/puncture.md#结论)，在 $(-s/2,s/2)$ 有分布等式
$$
       Q'(u)=\sum_{j=1}^2\int(\partial_j\chi)F^j(u,x;\Psi)\,d^2x
                            -b\,\delta_0(u)\langle\Omega,V\Psi\rangle .
$$
这里 $Q$ 是按全部测试的真实单流响应。右边第一项按上段有公共全纯延拓，取紧支梯度上的有限覆盖。故 $Q_\pm$ 都由同一原函数加常数延拓到 $|\Im u|<d$，并且
$$
                   Q_-(u)-Q_+(u)=b\langle\Omega,V\Psi\rangle .     \tag{7}
$$
只用外荷在零时为 $-b$ 的符号。没有将未正则化的 $J^0(0,x)V$ 当作算子积。

## 固定一侧的能量权

取 $1<h<2$ 的紧支 Gevrey 时间窗 $\varphi$，导数上界 $C^{n+1}(n!)^h$，可用[无穷卷积的窗](../thermal/commutator.md#乘子和辅助波方程)。以下在 $u=\mp\delta-it$ 分别取 (6) 的边界值，$\delta\downarrow0$ 之前先按 $\varphi(t)$ 积分。固定 $a>0$，矩阵元连续地作用在
$$
                       \|\Psi\|_a=\|e^{aH}\Psi\|
$$
的空间上。第一排序按中间带 $i$ 求和，(5) 给出平方根指数，分部积分给 $C_\varphi e^{-c_\varphi i^{1/h}}$。第二排序取中间带 $i$、外带 $j$，绝对值由常数乘
$$
      (1+i+j)^{3/2}
        \exp\{\lambda\sqrt{i+1}-c_\varphi |i-j|^{1/h}
                              -(a-\delta)j\}\|\Psi\|_a
$$
控制。这里 $V$ 的左端是真空，(5) 可直接用。两式剥去整数带中心的时间相位后，剩余时间生成元的范数至多一，故逐次分部积分取最优阶给出所用指数。$\delta<a/2$ 时一致可和。由此消去 $\delta$ 后，若 $\operatorname{supp}\varphi\subset(-d,d)$，横带读数给出
$$
 \begin{aligned}
   &\int\varphi(t)\langle\Omega,[J^0(t,x),V]\Psi\rangle\,dt=0
                                               &&(|x|_\infty>d),\\
   &\int\varphi(t)\int\chi(x)
       \langle\Omega,[J^0(t,x),V]\Psi\rangle\,d^2x\,dt
                      = b\langle\Omega,V\Psi\rangle\int\varphi .
 \end{aligned}                                                      \tag{8}
$$
此处交换子只表示两份涂抹后的带和，$J^0(t,x)$ 用 $e^{i(tH-x\cdot P)}$ 平移。

记 $\mathscr L$ 为 $e^{-H}V^*\Omega$ 的平移谱循环空间。在 $\mathscr L\cap\operatorname{Dom}(e^{aH})$ 中，任意小开盒的 $y$ 和任意 $s>a$ 开区间的 $\Psi_{s,y}$ 按 $\|\cdot\|_a$ 的线性包稠密。乘上 $e^{aH}$ 后，正交关系在 $s>a$ 和全部 $y$ 实解析，消失于开集即处处消失，由 Fourier 和 Laplace 唯一性得证。因此 (8) 对 $\mathscr L$ 中所有有限能量 $\Psi$ 成立。这里允许为不同 $x,\chi$ 选择不同的 $y$ 邻域。

取实偶 Gevrey 窗 $v$ 支在 $[-r,r]$，以带矩阵定义
$$
       V(v)=\int v(l)e^{ilH}V e^{-ilH}\,dl .
$$
由 (5) 对有限能量 $\Psi$，$V(v)\Psi$ 和 $V(v)^*\Omega$ 是具有任意阶能量矩的向量，使用同一分部积分。于是
$$
     C(t,x)=\langle\Omega,J^0(t,x)V(v)\Psi\rangle
                   -\langle V(v)^*\Omega,J^0(t,x)\Psi\rangle
$$
是各阶导数有界的光滑函数。按[时间窗的平移](../thermal/edge.md#真正的温和交换子)，在 (8) 中按 $l$ 换成 $\varphi(t+l)$ 和 $e^{-ilH}\Psi$，再以 $v(l)$ 积分。可得
$$
     \operatorname{supp} C\subset\{|x|_\infty\le |t|+r\},\qquad
             \int C(t,x)\,d^2x=b\langle\Omega,V(v)\Psi\rangle .
                                                                    \tag{9}
$$
在空间分离处选支撑充分小的 $\varphi$，总荷式则把 $\chi$ 取为覆盖紧时间段及 $[-r,r]$ 所需的整个空间切口。涂抹后的读数光滑，收缩单位积分窗即可得到点值。

## 删除任意有限个正质量

反设 (1) 对某个 $b\ne0$ 及有限 $D$ 失效。取 $\eta>0$ 与 $d_0$ 使
$$
        2(m_b+2\eta)<d_0<\inf(\operatorname{supp}\rho\setminus D).
$$
选择 $v$ 为非负单位积分窗，支撑足够小使其 Fourier 变换在 $[0,m_b+\eta]$ 严格为正。令 $\Psi$ 是 $V(v)^*\Omega$ 在 $E\le m_b+\eta,\ |p|\le\eta$ 的投影。它属于 $\mathscr L$ 且非零。确实带正时间的单点谱下确界为 $m_b$，[带静质量锥](addition.md#在固定物理尺度传播谱底)使趋向该下确界的动量必趋零。于是 (9) 右端为 $b\|\Psi\|^2\ne0$。

置
$$
            C_D=\prod_{M\in D}
                \left(1+\frac{\partial_t^2-\Delta_x}{M^2}\right) C .
$$
仍有 (9) 的两个结论，因波算子是局部微分，空间紧支时积分空间散度为零，总荷常数的时间导数也为零。Fourier 符号采用 $e^{i\omega t-ik\cdot x}$。第一项由 (4) 只见正能量的真空单流谱，所乘多项式在 $M\in D$ 的壳上消失。这里每个有限带是真正的复测度，与真空法向平方谱绝对连续，不含壳上的法向导数。故余下第一项只在 $\omega\ge d_0$。第二项的频动量来自右侧 $\Psi$ 的谱点减去左向量的谱点，故
$$
                 \omega\le m_b+2\eta-|k_1| .
$$
按 (3) 先截能，使用平移谱定理，再用 $V(v)^*\Omega$ 的任意阶能量矩撤掉高能尾，乘固定多项式后仍成立。

由[因果频谱引理的坐标轴版](../thermal/commutator.md#用于二倍阈值)，在上述两块之间的开区消失及 (9) 的支撑推出 $\widehat C_D$ 在频动量原点的一个开邻域消失。取积分一且频率支在该邻域内的 Schwartz 时间窗，同时将空间切口扩大到全空间，由[零动量与局部荷](../thermal/commutator.md#零动量与局部荷)得总荷为零。与 (9) 矛盾，证明 (1)。式 (2) 中若紧区间支撑有限且有零点，零点须为孤立原子，故在所述条件下全部可删去。

## 对匹配的限制

若目标质量 $m_1>0$，只有再排除 $(0,2m_1)$ 内的磁通质量并排除零质量，才能由 (1) 得 $m_J=2m_1$。若仅知下方有有限多个正质量且磁通有隙，则删去这些质量后的下端恰为 $2m_1$，仍不推出原流隙相等。XY 使用的[反号偶部比较](threshold.md#谱的下限)依赖特定角模型的相消。GG 的真实面和物质流有接触互补，未给出该下界。式 (1) 也未把首个聚点认成绝对连续谱的起点。
