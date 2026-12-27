# 余项的二阶见证只能落在近对数盒的极小概率上

**固定阶条件推导，待复核。** 在[实际余项](extension.md)的基点和坐标上，以同阶二次平均度量扣完驻定多项式后的余项。稀有事件上的归一量仍有缺口，但可以不损失矩阶地排除大于近对数半宽的盒。在剩下的盒中，任何占固定比例的逃逸都须来自下述随半宽伸指数稀有的历史。

## 归一量及假设

固定 $m\ge2$。取实际律 $Q$，基准固定律 $q$，坐标 $x=Q\varphi$，逐固定盒 $Q\to q$。$P_N(x)$ 为驻定商 $B$ 在盒 $B_N$ 上的密度多项式提升，$P_m^{\rm drift}$ 表**漂移**的 $m$ 阶截断。记
$$
 \begin{aligned}
     \Xi_N(Q)&=\|\sqrt{Q_N}-\sqrt{q_N(P_N(x))_+}\|_{\ell^2},\\
     \rho&=d+|x|^m+|P_m^{\rm drift}(x)|
                     +\sup_{N\ge1}(1+N)^{-a}\Xi_N(Q),\\
     M_N&=(Q_N+q_N)/2,\qquad
     Z_N=(Q_N-q_N P_N(x))/(\rho M_N).
 \end{aligned}                                                       \tag{1}
$$
这里 $Q_N,q_N$ 为整盒边缘，$\ell^2$ 用计数测度，$d\to0$。原格访问用[整块补读](../interior/ladder.md#结论)。从本步回溯到 $\lceil2\log_b(2+|\log\rho|)\rceil$ 步，假设相邻两步的每只盒有
$$
             \|\sqrt{Q_{j,N}}-\sqrt{Q_{j-1,N}}\|_{\ell^2}
                        \le C e^{Cj}d(1+N)^{a_0}.                  \tag{2}
$$
$Q_0=Q$，$Q_{-1}=QK$，$j$ 增大向细层走。$j=0$ 也要求 (2)。各处使用同一份实际实验，包含[祖先分隔](../armmotion/rectangle.md#假设和结论)。$j>0$ 的 (2) 只在下文近对数盒的分析使用，且只用多对数半宽。保持 $x$ 不动来比较其它层的余项。

任取 $0<\gamma<1$，取 $0<\delta$ 使 $\gamma<1/(1+\delta)$。令 $a$ 充分大，可依赖这些参数、$a_0,m$ 和各固定输入常数。则 $\rho\to0$，并且
$$
 \boxed{\begin{aligned}
       \sup_{N\ge (2+|\log\rho|)^{1+\delta}}
                 \frac{\Xi_N(Q)}{\rho(1+N)^a}&\longrightarrow0,\\
       \sup_{1\le N\le (2+|\log\rho|)^{1+\delta}}
                 \frac{\|Z_N\|_{2,M_N}}{(1+N)^a}&\le C .
 \end{aligned}}                                                       \tag{3}
$$
第二行也对任意固定多对数半宽成立。更有，对每列 $N\to\infty$、$N\le(2+|\log\rho|)^{1+\delta}$，
$$
       \boxed{\qquad
          (1+N)^{-a}
              \|Z_N\mathbf1_{\{|Z_N|\le \exp(N^\gamma)\}}\|_{2,M_N}
                                      \longrightarrow0 .
             \qquad}                                                 \tag{4}
$$
因此在 $\rho/(d+|x|^m+|P_m^{\rm drift}(x)|)\to\infty$ 且全部固定盒均不可见的情形，必有这样的 $N\to\infty$，使 $M_N$ 质量至多 $e^{-N^\gamma}$ 的事件承担按 (1) 加权后至少固定比例的二阶余项。

## 在一只大盒内统一截正

记 $L_\rho=2+|\log\rho|$。基准[驻定有限盒密度](stationary.md)的每个系数在任意固定矩都有多项式上盖。因此全部盒有 $\Xi_N(Q)\le C(1+N)^{A_1}$，其中 $A_1$ 不依赖 $a$。先取 $a>A_1$，逐盒收敛及小尾给 $\rho\to0$。

在半宽 $C_b N$ 的一只完整细盒中，先取原有号密度 $P$，再将它截在 $[1/2,3/2]$ 内得 $\widetilde P$。不要求后者总质量恰为一。存在固定 $\theta>0$，只依赖 $m$、驻定系数矩的上盖及几何常数，使 $N\le \rho^{-\theta}$ 时
$$
                 \|\widetilde P-P\|_{4,q}\le C\rho^2 .              \tag{5}
$$
确实 $\|P-1\|_{16m,q}\le C |x|(1+N)^{A_2}\le C\rho^{1/(2m)}$，取 $\theta$ 小即可。截断误差只在 $|P-1|\ge1/2$，得 (5)。各有限历史 $\mathcal I$ 用同一份 $\widetilde P$ 关于 $q$ 的条件平均作密度 $\widetilde P_\mathcal I$，则 (5) 在任何一步保留，因 $P_\mathcal I$ 是线性相容的。故用共同正测度 $q^\circ=q\widetilde P$ 代替各记录自己的 $q(P)_+$ 比较平方根，至多付 $C\rho^2$，用到分母中的 $\sqrt{\widetilde P_\mathcal I}\ge1/\sqrt2$。同理 $\|Z_N\|_{2,M_N}$ 与 $\Xi_N/\rho$ 互相为固定倍控制，另付 $O(\rho)$。这给 (3) 第二行。

对 $N\ge\rho^{-\theta}$，取 $a>A_1+1/\theta$，则粗界已给 (3) 第一行在此范围的结论。

## 对数宽度外不损失二阶

仍取 $N\le\rho^{-\theta}$。照[整盒补读的次序](../armmotion/chain.md#逐位补出和求和)从半宽 $\lfloor3N/b\rfloor$ 以内的粗记录补至能读出 $B_N$ 的细记录，每次补一位时有半宽 $c_b N$ 的完整混合环，全部历史在一只 $C_b N$ 盒内。对前后历史 $I\subset J$ 写 $\alpha_J(z\mid I)$、$\alpha_J^\circ(z\mid I)$ 表 $Q,q^\circ$ 下新增读数的条件概率。整盒平方根距离的平方在这一步增加
$$
       \sum_I\sqrt{Q_I q^\circ_I}\,
            \sum_z\big|\sqrt{\alpha_J(z\mid I)}
                         -\sqrt{\alpha_J^\circ(z\mid I)}\big|^2 .   \tag{6}
$$
两者都在各可行值上有固定正底，由[固定档的根概率下界](../comparison/step.md#每张混合表的根差分)及截正。保留根周围半宽 $l\le c_b N$ 的历史，记小盒前后历史 $I_l,J_l$。有
$$
 \begin{aligned}
     \|\alpha_J-\alpha_{J_l}\|_{4,Q}&\le C e^{-cl},\\
     \|\alpha_J^\circ-\alpha_{J_l}^\circ\|_{4,q}
                         &\le C(1+N)^{A_3}(\rho+e^{-cl}).
 \end{aligned}                                                       \tag{7}
$$
第一行是实际混合环的匹配分隔。为证第二行，以 $\bar p_J$ 表驻定商中给定旧表后的正式概率。实核为 $p_J$，则 $\bar p_J=p_J\bar D_J/\bar D_I$。$\bar p_J$ 与 $\bar p_{J_l}$ 的各个系数在 $q$ 的四阶中有指数差乘固定盒幂，见[混合根差估计 (2)](ladder.md#混合表和局部根)及[驻定盒四角](stationary.md)。在大盒外部还有其它档位时，所用切口都在内盒中，按[薄片证明](slice.md#条件累积量仍有四角差)仍成立。有限菜单的条件概率由根对数差作有限乘积取得。比较
$$
        \alpha_J^\circ
              =p_J\,\widetilde P_J/\widetilde P_I
                   \quad\text{与}\quad s(\bar p_J)(x) .
$$
先乘 $\widetilde P_I$。由 (5) 和 Hölder，改回 $P_I,P_J$ 的四阶费用至多 $C(1+N)^{A_3}\rho$。这里若需要八阶截断误差，可在 (5) 的证明中先增加固定的矩阶并减小 $\theta$。剩下的多项式 $p_J P_J-P_I s(\bar p_J)(x)$ 属于驻定理想，每个系数的固定矩只付盒幂。因此按[一维取值的估计](extension.md#将取值的误差记录在一个新方向)，它在四阶中至多 $C(1+N)^{A_3}\rho$。去掉正分母，在小盒做同样的比较即得 (7)。

对 (6) 用三角不等式比较至小盒。两个误差项按 Cauchy 分别用 (7) 的四阶上界，因为权为两侧密度的几何平均。中间的小盒项可先把几何平均沿 $I_l$ 条件求和，由 Cauchy 至多为小盒的几何平均，故至多付小盒平方根距离的平方。于是对 (6) 求和，再由数据处理取出 $B_N$，得
$$
     \Xi_N(Q)\le \Xi_{\lfloor3N/b\rfloor}(QK)
        + C_b N^{3/2}\left[\Xi_{\lceil C_b l\rceil}(Q)
                            +(1+N)^{A_3}(\rho+e^{-cl})\right]
                             + C_b\rho^2 .                         \tag{8}
$$
初始和小盒从同一截正测度换回 (1) 时均用 (5)。在初始粗盒，$P$ 的投影仍是同一份 $P_{\lfloor3N/b\rfloor}$，因为 $\bar\nu K=\bar\nu$。故按 (2) 可将 $QK$ 换成 $Q$，只多付 $C d(1+N)^{a_0}$。

当 $N\ge L_\rho^{1+\delta}$，取 $l=\lceil C' L_\rho\rceil$，使 $e^{-cl}\le\rho$。选 $a>\max(A_3+3/2,a_0)$ 且 $a\delta/(1+\delta)>3/2$。除第一项外，(8) 的右端都是 $o(\rho(1+N)^a)$。第一项还可在相同的 $Q$ 上递推任意固定次数，因为每次只将 $N$ 除以固定数，条件 $c_bN\ge l$ 最终仍成立，所有余量仍趋零。迭代 $k$ 次后，首项在所取单位下的上极限至多 $(3/b)^{ak}$。送 $k\to\infty$，得 (3) 第一行。

## 剩下的盒中让矩阶逼近二

选
$$
         \gamma<\beta<\beta'<1/(1+\delta),\qquad
                  t_N=2-N^{-\beta}.
$$
对 $N\to\infty$、$N\le L_\rho^{1+\delta}$，在[扣多项式的弱矩链](chain.md)用 $p=2$、$t=t_N$。由 (3) 第二行，全部所需多对数盒在目标层有共同 $C(1+N)^a$ 上界。按该文 (4) 及本页 (2)，祖先同样成立，取 $a$ 足够大盖过真实一步所需的固定幂。此处该文 (4) 的 $\ell^2$ 距离和本页 (2) 的平方根距离等价，常数固定。因而可在第零层和所有所需祖先使用该文的四角估计，特别其 (3) 的指数和 $\rho$ 正幂均与 $t_N$ 无关。

在第零层做半宽 $N$ 的补读时，于每一位取 $n=\lfloor N^{\beta'}\rfloor$。将[混合记录的一次根差](chain.md#混合记录的一次根差)中所用误差先在一阶估计，再与其二阶多项式上盖插值。下面逐项说明。

* 校正只在 $q$ 中计，用固定二阶矩，其上盖 $C(1+N)^A$ 与 $a,\beta,\beta'$ 无关。
* 插值前一阶有 $C(1+N)^{C_a}(e^{-cn}+\rho^\epsilon)$，二阶有 $C(1+N)^{C_a}$。系数 $2/t_N-1$ 至少为 $N^{-\beta}/2$。因此 $t_N$ 阶误差至多
  $$
            C(1+N)^{C_a}
                    \big(e^{-c'N^{\beta'-\beta}}
                              +e^{-c'N^{1/(1+\delta)-\beta}}\big).
  $$
  指定根、用条件概率比换元、从基准到混合的条件预测差都用这一估计。最后把 $\Delta Z$ 从 $q$ 换成 $M$ 时，用二阶上界乘 $\|M-q\|_{\rm TV}^{1/t_N-1/2}$，仍有同样的小量。
* 小盒的根差在二阶至多 $C(1+n)^a$，故至多 $C N^{a\beta'}$。

于是即便直接对 $C_b N^3$ 次补读作三角不等式，仍有
$$
       \|Z_N\|_{t_N,M_N}
        \le \|Z_{\lfloor3N/b\rfloor}\|_{t_N,M_{\lfloor3N/b\rfloor}}
          + C(1+N)^3\big[(1+N)^A+N^{a\beta'}\big]
          + C(1+N)^{A_0}.
$$
最后一项按[真实步差 (4)](chain.md#递推及真实步差的代价)取得，该式中可固定一个大于二的 Hölder 因子并在 $t_N\in[3/2,2]$ 一致使用 $d_{t_N}\le d_2$，故 $A_0$ 固定。取 $a>A_0$、$a>A+3$ 且 $a(1-\beta')>3$。同样递推任意固定 $k$ 次，每次都用**原先的** $t_N$，因半宽只差依赖 $k$ 的固定倍，两个误差指数仍是正幂。以 (3) 的二阶上盖终止再送 $k\to\infty$，得
$$
                  \|Z_N\|_{t_N,M_N}=o((1+N)^a).
$$
截在 $e^{N^\gamma}$ 时，把该矩提升到二次矩只乘 $\exp(N^{\gamma-\beta})$，故有 (4)。最后按 (3) 与 Markov 不等式，截去的事件质量至多 $C(1+N)^{2a}e^{-2N^\gamma}\le e^{-N^\gamma}$。至此得到开头的必要条件。它不排除这些稀有事件上的二阶质量本身。
