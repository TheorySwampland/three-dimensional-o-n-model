# 两色各指定一段的二阶投影

**研究推导，待复核。** 与[同一颜色的二阶投影](../arrival/second.md)用同一份段表，第一枚编号分给 $X$，第二枚分给 $Y$。两枚编号不同，但允许其余能接入两份底块的编号相交。以下得到一份精确的二元生成函数，并把完全相同的单编号另行分出。

## 有序的两枚编号

采用[一阶段投影](../arrival/first.md#窗与段)的三维最近邻球面、周期磁化率端点、固定有限 $N\ge3$、W 及纯牛顿可积纪录。取极点窗 $f$，$G(f,f)=1$，$p=G*f$。取实光滑紧支 $u$，支撑限在 $\{f>0\}$ 内，写 $h=up$，$m_h=\int h p$。在格点上用
$$
           H_v(u)=\frac{2\delta}{\alpha m_R}u(v/R),\qquad
                       \alpha=1/\sqrt2 .
$$
各实坐标本身不带 $\sqrt2$。段数为 $n$，$D=2\delta n/(1-\delta)$。先在每个固定 $\delta$ 下取偶周期体积及格距的共同极限，最后送 $\delta\downarrow0$。段的时间单位为 $\alpha m_R$，极限中的 $L_i$ 是独立参考桥占用。

对每个格点 $v$，读两张[底表](../arrival/segment.md#接到各段的底块)。记 $K_v=I^X(v),\ L_v'=I^Y(v)$ 为各自所见的编号集，$r_v^X,r_v^Y$ 为两张底表的绝对值，均不含直接增加。对 $i\ne j$ 取

$$
 \begin{aligned}
       a&=|(K_v\setminus L_v')\setminus\{i,j\}|,\quad
       b=|(L_v'\setminus K_v)\setminus\{i,j\}|,\quad
       c=|(K_v\cap L_v')\setminus\{i,j\}|,\\
       B_{ij}(s,t;u)&=\sum_v H_v(u)\,r_v^X r_v^Y
           \mathbf1_{\{i\in K_v,\ j\in L_v'\}}
                               (1-s)^a (1-t)^b(1-s-t)^c .
 \end{aligned}
$$
沿用[布朗相交局部时](../arrival/second.md#结论)
$$
           J_{ij}(d)=\lim_{\epsilon\downarrow0}
                      \int d(z)(\eta_\epsilon*L_i)(z)
                                          (\eta_\epsilon*L_j)(z)\,dz
$$
的二阶均方极限。则有
$$
     \boxed{\quad
       \sum_{i\ne j}\left| B_{ij}(s,t;u)
             -\frac{\delta^2}{D\sqrt{st}}J_{ij}(u/p^2)\right|
                         \longrightarrow0\quad\text{依概率}.
             \quad}                                                 \tag{1}
$$
$n<2$ 取空和。此式对 $s,t>0,\ s+t\le1$ 的任意紧子集一致成立，$0^0=1$。给定 $i,j$ 的各次系数可以先在每个固定 $n,\delta$ 后取极限，再使用 (1)。下文还说明在更大的实参数域内如何解释此式。

## 用含新增边的块代替最大块

沿用[分色资料](../arrival/first.md#给段的颜色留出一份随机性) $\mathcal B$，包括各段、时间、底圈、底表、补开试验和给段选色的概率 $P$，不含实际分色。写 $s=P_X,\ t=P_Y$，$w_X=\sqrt{Ds},\ w_Y=\sqrt{Dt}$。给定 $\mathcal B$，编号独立分色，实际分给两轴的集合记为 $S_X,S_Y$。如引文用下标 $*$ 表限制在
$$
           c_0\le D\le c_0^{-1},\qquad s,t,1-s-t\ge c_0
$$
的未归一积分，$c_0>0$ 任意充分小。记
$$
  T=\sum_v H_v(u)X_vY_v=\sum_{C,E}T_{CE}\sigma_C\tau_E,\qquad
  A(S_X,S_Y)=\sum_v H_v(u) r_v^X r_v^Y
      \mathbf1_{\{K_v\cap S_X\ne\varnothing,\ L'_v\cap S_Y\ne\varnothing\}} .
$$
$C,E$ 为给各色拼回新增边并补开以后的完整图块，$\sigma_C,\tau_E$ 为其独立公平号。各自按 $F_f$ 磁质量最大的一块标为 $C_*,E_*$。置 $V_X(a)=\sigma_{C_*} M_X(a)$，其中 $M_X(a)$ 为实坐标按 $F_a$ 计的有号磁窗，$Y$ 轴同样。

下面证明，对任意不看最后的独立块号且八阶范数一致有界的测试 $\mathcal Z$，
$$
           \left|\mathbb E_*\mathcal Z
                [A(S_X,S_Y)-\sigma_{C_*}\tau_{E_*}T]\right|
                              =o(\delta).                           \tag{2}
$$

先把 $A$ 换成两份含直接振幅增加的接入读数之积。这一步在固定 $\delta$ 的 $*$ 上误差趋零，不保留到第二层极限。两份读数只有访问点才有差异，且若访问点在两个不同轴都给非零读数，则该点至少看见两个不同编号。因此[典型访问点 (1)](solo.md#结论)已经给出误差依概率趋零。给定 $n$ 有限时，带增加的读数积按 $H$ 求和正是两边都含新增边的全部块对的 $T_{CE}$ 之和，因为每个入选段都被拼回一条圈。取正包络时这份和支配去掉直接增加以前和以后的绝对值，按 Cauchy 至多为 $n(\sum T_{CE}^2)^{1/2}$，在 $*$ 上 $n$ 有只依赖 $\delta,c_0$ 的上界，平方和由条件符号矩控制。真实张量在固定 $\delta$ 的格距极限有全部固定阶矩，故也可乘 $\mathcal Z$。

记 $U_X$ 为除 $C_*$ 外全部 $F_f$ 磁质量的平方和，$K_X$ 为最大块外新增边重数的总和，$k_X$ 为最大块以外含新增边的**块数**。$Y$ 轴同样。由[最大块外的误差 (4)–(6)](../arrival/first.md#最大块外的误差)，
$$
       \|U_X\|_2=o(\delta),\qquad
        \mathbb E_* K_X=o(\delta),\qquad
        \Pr_*\{C_*\text{ 不含新增边}\}=o(\delta^2).
$$
为了控制两侧同时出现的多块，另有
$$
                 \|k_X\|_{p,*}+\|k_Y\|_{p,*}=o(1)
                                       \qquad(1\le p<\infty).
$$

确实 $k_X\le K_X$，又 $k_X$ 不超过把本色段拼回的[参数 $1/2$ 的 Ewens 置换](../arrival/segment.md#未拼回的段)的圈数。后者在有 $m$ 段时的概率母函数是 $\prod_{j=0}^{m-1}(j+x/2)/(j+1/2)$，故任意固定阶范数至多为 $C_p\log(2+n)$。与 $k_X>0$ 的概率界合用即得。这里未把整个新增边重数当成对数级。

用未对齐的实色磁读数作如下分解
$$
      T=M_X(f)M_Y(h)+M_X(h)M_Y(f)
                     -m_h M_X(f)M_Y(f)+\delta R .
$$
$R$ 的任意固定阶范数有一致上界。先固定 $\delta$ 取格距极限，$T$ 的极限是 $\delta\int u\,\Phi_X\Phi_Y$，两轴均有[去掉极点方向的分解](../skew/pole.md#用平方恢复正交磁场再回来恢复平方)，故余项正是 $\int u\,\Phi_X^\perp\Phi_Y^\perp$，其律不依赖 $\delta$。取两色块号的系数，写 $R_{CE}$ 为余项的系数，则 $(\sum R_{CE}^2)^{1/2}$ 也有同样的矩界。

给定 $\mathcal B$、分色、拼接及所有开块，$\sigma_{C_*}\tau_{E_*}T$ 的均值恰为 $T_{C_* E_*}$。若任一最大块不含新增边，用其概率 $o(\delta^2)$ 及这个系数的四阶矩估计测试误差。其余多计的块对，分三类处理。

* 余项系数的总贡献至多
$$
        \delta\sqrt{k_X+k_Y+k_X k_Y}\left(\sum R_{CE}^2\right)^{1/2}.
$$
乘测试后的均值为 $o(\delta)$。
* 磁乘积中两枚非最大块的贡献至多 $C\sqrt{k_X k_Y U_X U_Y}$，因为 $|h|\le C f$。$\sqrt{k_X k_Y}$ 四阶范数趋零，$\sqrt{U_X U_Y}$ 的二阶范数为 $o(\delta)$。
* 只一边为非最大块，例如 $X$ 边，贡献至多 $C W_Y^* \sqrt{K_X U_X}$，其中 $W_Y^*$ 为第二色最大块的 $F_f$ 磁质量，有全部固定阶矩。下文的测试 $\mathcal Z$ 有全部固定阶矩，因而用
$$
           \mathbb E_*|\mathcal Z| W_Y^*\sqrt{K_X U_X}
            \le(\mathbb E_* K_X)^{1/2}
                \|\mathcal Z W_Y^*\|_{4,*}\|U_X\|_2^{1/2}=o(\delta).
$$

这就得到 (2)，其中测试取第八阶范数一致有界已经足够。

## 一边各取一次差

令 $Q_X=(V_X-w_X p)/\sqrt\delta$，$Q_Y$ 同样，$\eta_{\epsilon,z}$ 为支在 $z$ 半径 $\epsilon$ 的平滑近似单位。用[去掉共同的大磁场 (2)–(3)](../arrival/second.md#去掉共同的大磁场)的同一论证，有
$$
 \begin{aligned}
     \sigma_{C_*}\tau_{E_*}T
        &= w_X V_Y(h)+w_Y V_X(h)-w_X w_Y m_h\\
        &\quad+\delta\int u(z)Q_X(\eta_{\epsilon,z})
                                       Q_Y(\eta_{\epsilon,z})\,dz
                     +\delta E_\epsilon,\qquad
     \lim_{\epsilon\downarrow0}\limsup_{\delta\downarrow0}
                       \|E_\epsilon\|_{2,*}=0 .
 \end{aligned}
$$
这里先取格距极限。两色的正交高斯余项之积用 $G^2$ 局部可积逼近，其余是各轴正交余项乘固定平滑函数和四阶有界的 $Q_X(f),Q_Y(f)$。只用 Hölder 就够，不要求在 $*$ 及对齐以后继续独立。固定充分小的 $\epsilon$，可以把乘积中的 $Q_X(a)$ 换成
$$
       Q_X^0(a)=\mathbb E[Q_X(a)\mid\mathcal B]
                 +\frac{\sqrt\delta}{w_X}
                       \sum_i(e_i^X-s)L_i(a/p),
$$
$Y$ 色同理。$e_i^X,e_i^Y$ 是实际分色的指示。这一步在与 $\mathcal Z$ 的积分里只多 $o_\epsilon(\delta)$，因为每份替换有二阶小误差且原量及替换量均有四阶界。第一行的 $V$ 可按[一阶误差 (3)](../arrival/first.md#给段的颜色留出一份随机性)分别换为各自的底表接入磁窗。

对给定 $\mathcal B$ 后的任意 $|a_{ij}|\le1$，在 $*$ 上取
$$
   \zeta_i^X=\frac{e_i^X}s-\frac{1-e_i^X-e_i^Y}{1-s-t},
   \quad
   \zeta_i^Y=\frac{e_i^Y}t-\frac{1-e_i^X-e_i^Y}{1-s-t},
   \quad
   \mathcal Z=\frac1n\sum_{i\ne j}a_{ij}\zeta_i^X\zeta_j^Y .
$$
其它情形置零。这个测试有任意固定阶矩界，因展开 $2k$ 次矩时每个有贡献的编号至少出现两次，故至多 $2k$ 个不同编号，正好有分母 $n^{2k}$。又给定 $S_X$ 或 $S_Y$ 后测试仍有零均值。因此两个线性磁窗都无贡献。

对 $A$ 作这份测试，第 $i$ 枚在 $X$ 与其它颜色中除 $Y$ 外的一组间作差，第 $j$ 枚在 $Y$ 与同组间作差。保留的格点恰要求 $i\in K_v,\ j\in L'_v$，并且所有其余编号都没有在对应接入表中触发。对其余独立颜色平均就得到 $B_{ij}$。对 $Q_X^0 Q_Y^0$ 作此测试，仅 $X$ 边第 $i$ 项及 $Y$ 边第 $j$ 项留下，反过来不留第二份。因此由 (2)，

$$
 \begin{aligned}
      \mathbb E_*\frac1n\sum_{i\ne j}a_{ij}
             \left[B_{ij}(s,t;u)
                 -\frac{\delta^2}{w_X w_Y}J_{ij}^\epsilon\right]
         &=o_\epsilon(\delta)+O(\delta\|E_\epsilon\|_{2,*}),\\
      J_{ij}^\epsilon&=\int u(z)
                 L_i(\eta_{\epsilon,z}/p)L_j(\eta_{\epsilon,z}/p)\,dz .
 \end{aligned}
$$
取每份中括号自己的符号，使用 $n\le C_{c_0}/\delta$。$J_{ij}^\epsilon$ 在依次极限中可以换成 $J_{ij}(u/p^2)$，因为每对的误差由同两条独立参考桥的二阶逼近控制，且 $\delta^2n^2$ 有界。得到 (1) 在 $*$ 上的一次平均结论。这里可以对每个固定 $\delta$ 和 $*$ 内的有限个 $n$ 先取系数共同极限，因所有有限图估计对有界 $a_{ij}$ 一致。测试所用的时间读数在格点上先用实际时间，取限时也可先把符号函数换成有界连续逼近。

## 参数和共同编号

对 $u$ 先取非负。为每对非空集合 $K,L'$ 记系数
$$
       b(K,L')=\sum_{v:\ K_v=K,\ L_v'=L'} H_v(u)r_v^X r_v^Y .
$$
去掉 $K=L'=\{i\}$ 的项，所剩全部系数的和紧。事实上只要不是这种共同单编号，就可以指定 $i\in K,j\in L'$，$i\ne j$。所以 $A$ 的给定资料均值至少为其系数和乘 $st$。用 (2) 取常数测试，再对 $s,t$ 的一座内部小盒积分即可，因给段分色的参数与这些系数独立，且 $D$ 可先限在正紧区间。

这个论证也给固定 $n,\delta$ 所需的系数紧性。只须给每个编号独立分配一个颜色，再用均值的上界。固定 $n$ 时可按原 Dirichlet 律平均，$A$ 由固定 $n$ 的磁张量矩控制，条件于这份 $n$ 的归一也只付固定常数。

在连通复域
$$
             |1-s|<1,\qquad |1-t|<1,\qquad |1-s-t|<1
$$
每个紧子集上，$\sum_{i\ne j}|B_{ij}(s,t;u)|$ 一致紧。确实大小取到的参数模上界为 $\rho<1$ 时，每份系数至多被放大
$|K\cup L'|^2\rho^{|K\cup L'|-2}$。目标项同样成立，因 $\delta^2\sum_{i\ne j}J_{ij}(u/p^2)$ 紧，且可先将 $D$ 限在正紧区间。复平方根取两变量各自右半平面的正支。

因此 (1) 还能推广到上述域的任意紧子集，其中绝对值用复模。具体地，将 (1) 左侧括号内各项乘任意模至多一的常系数求和，所得标量解析函数在每个紧集上一致有界，只需先截住上一段的随机总量。它在一座内实盒上的绝对值积分按上节一致趋零于概率。由解析正规族和逐变量唯一性，在给定这些上界的函数族内，实盒的一次范数趋零必使任一固定紧集的一致范数趋零。将确定性结论同时用于全部系数，取上确界再放开截断即可。有号 $u$ 按非负包络拆开。这证明了 (1)，也包括实斜边 $s+t=1$ 上远离两端的紧区间。

对非负 $u$，这些系数还有一份二元约束。令
$$
 \begin{aligned}
     \mathcal A(s,t)&=\sum_{K,L'} b(K,L')
        \big[1-(1-s)^{|K|}-(1-t)^{|L'|}\\
         &\hspace{35mm}
           +(1-s)^{|K\setminus L'|}(1-t)^{|L'\setminus K|}
                                     (1-s-t)^{|K\cap L'|}\big] .
 \end{aligned}
$$
对 $s,t>0,\ s+t<1$，这是实际 $A$ 对分色的条件均值，且
$$
      \mathcal A(s,t)-D m_h\sqrt{st}\to0\quad\text{依概率}.
                                                                    \tag{3}
$$
可用 (2) 乘任意有界的 $\mathcal B$ 测试，再将其中 $T$ 作上面的极点分解，或直接用[两轴接入的极限 (4)](../arrival/segment.md#用共同均匀数放回各段)和访问点的去除。前一种证明先在 $*$ 上取条件差的符号为测试，得到真实分色参数的平均结论，再用解析正规族。同样，(3) 在上述复域内局部一致，混合导数恰为 $\sum_{i\ne j}B_{ij}$。

这里可以再将 $s,t$ 同时送到一。须先控制大集合尾部。去掉共同单编号后，$|K|\to\infty$ 的系数尾和在依次极限中可忽略。事实上令 $t=1/2$，$s$ 固定很小。当 $(1-s)^{|K|}\le1/4$ 时，方括号至少为 $1/4$，而右边随 $s\downarrow0$ 趋零。$L'$ 同理。

因此先令 $s=t\uparrow1$，可得
$$
       \boxed{\quad
          \sum_{K\ne L'} b(K,L')
            +2\sum_{\substack{K=L'\\|K|\ {\rm 偶}}} b(K,L')
                     -D m_h\ \longrightarrow\ 0
                \quad\text{依概率} .
             \quad}                                                 \tag{4}
$$
此处每份集合都非空。式 (4) 中共同的奇数大小集合没有贡献。特别要注意，不能据此把所有系数的总和定为 $D m_h$。允许把同一段同时给两根轴而且加回直接增加时，[共同单编号](solo.md#直接访问对异色交量的贡献)自身在 $m_h=1$ 的情形已至少给出 $D-o_{\Pr}(1)$，而 (4) 强迫其余项至少再有 $D/2-o_{\Pr}(1)$。本页没有将这种非物理分色与真实磁张量作上界比较。
