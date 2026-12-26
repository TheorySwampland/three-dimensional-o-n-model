# 以整路换色控制真实横向贯穿簇

**有限图推导，待复核。** 将[小端角的横向簇](../../../ising-to-o-n/work/xy-cft/amplitude/angle.md#带有完整纵向资料的分隔)放回**同一张**实色配对表。这样能控制[按两端横向磁权取样的 FK 簇](../../../ising-to-o-n/work/xy-cft/amplitude/ward.md#临界尺度与同簇项)，不再需要该处的整表贯穿权上尾假设。

## 结论

有限铁磁 XY 图，非负纵场 $h=u+v$。取 $r_i=|Y_i|$，在给定振幅的横向零场 Ising 模型上抽 FK 开边。在每个横向簇 $C$ 上记
$$
   U_C=\sum_{i\in C} u_i r_i,\qquad
   V_C=\sum_{i\in C} v_i r_i,\qquad
   F_C=\sum_{i\in C} f_i r_i,\qquad H_C=U_C+V_C ,
$$
其中 $f$ 为任意非负表。令 $S_{uv}=\sum_C U_CV_C$，
$$
  T=\mathbb E S_{uv}=K_h(u,v)>0,\qquad
       \mathbb E_{uv} g(A)=\frac1T\mathbb E\sum_C U_C V_C g(C),\qquad
       m_f=\langle X_f\rangle_h .
$$
则对于 $T\ge1$、$z>0$ 有绝对常数 $c,C$ 使
$$
 \boxed{\begin{aligned}
       \Pr_{uv}(F_A\ge z)
             &\le C m_f/(z\sqrt T)+C e^{-cT},\\
       \mathbb E_{uv} F_A
             &\le C m_f/\sqrt T+C e^{-cT}\sqrt{K_h(f,f)} .
 \end{aligned}}                                                     \tag{1}
$$
第一行可同时用于任意预先给定的有限测试族 $(f_j,z_j)$，将左侧换成存在 $j$ 使 $F_{j,A}\ge z_j$，右侧第一项求和，末项只付一次。这里可以让 $u,v$ 的支撑重合。

## 一张表上的连续换色

先按两端对齐的真实实色律抽图，给各对半边的访问分配[绝对时间](../../../ising-to-o-n/work/xy-cft/arm/attach.md#路径给定后的补开)。记 $\mathscr P$ 为两场腿之间的全部路径，$\mathscr C$ 为两端属于不同标签的子族，$N=|\mathscr C|$。对每条场路给独立均匀数 $b_\gamma\in[0,1]$。对任意 $0\le p\le1$，让 $b_\gamma\le p$ 的场路整条从 $X$ 色换到 $Y$ 色，闭圈颜色不改。每次访问的时间跟随这次访问的颜色。记新表上的 $Y$ 绝对值为 $r_i(p)$，则
$$
               r_i(p)^2=r_i(0)^2+
                          \sum_{\gamma:\,b_\gamma\le p}T_i(\gamma).
                                                                        \tag{2}
$$
这里在抽时间时把每点的未用份额再按两个参数 $1/2,1/2$ 分给两轴。给定实色配对后，每次访问另有参数一，故 (2) 和两色的真实绝对值律相符。

固定 $p$，该表恰是纵场 $\sqrt{1-p}\,h$、横场 $\sqrt p\,h$ 的真实配对图。确实，每条场路两端给 $1-p$ 或 $p$，而沿路的边副本、配对分母和时间单纯形都不依赖其颜色。把颜色加回后权重仍为一。对 $Y$ 正重数边必开，其余普通边独立以
$1-\exp[-J_{ij} r_i(p) r_j(p)]$ 补开，所有 $p$ 及换色子集共用各边的同一份独立均匀数。因此 $Y$ 振幅与整张内部开边都随**换色的路径集合**递增。所比较的簇尚未通过任何场端额外接线。

称一个内部簇有标，当且仅当它含一枚 $Y$ 场腿。给定全部振幅和内部开边，各簇的 $Y$ 场腿按均值 $\sqrt p\, h_i r_i(p)$ 的独立 Poisson 数取样，再在每簇条件于总数为偶数。可将两类场腿分开记录。为核对条件律，给定两色绝对值，对普通边取 $K=J_{ij}r_i(p)r_j(p)$。闭边的重数为零，剩余权 $e^{-K}$。开边上奇数、偶数重数的权分别为 $\sinh K,\cosh K-e^{-K}=\sinh K$。固定各点场腿数后，若每簇总和为偶数，每个开簇内可行的边奇偶表数目都一样，否则没有可行表。得到所述 Poisson 条件律。特别一簇有标的概率为 $1-\operatorname{sech}(\sqrt p H_C)$，这里以及下式中簇权都按当前 $r(p)$ 读取。

记所有有标簇的 $f$ 质量和为 $Z_f(p)$。因 $1-\operatorname{sech} x\le\tanh x$ 对 $x\ge0$ 成立，而给定内部 FK 图后的横向符号均值为 $\tanh(\sqrt p H_C)$，共同旋转给出
$$
                 \boxed{\quad
         \mathbb E Z_f(p)
          \le\mathbb E_p\sum_C F_C\tanh(\sqrt p H_C)
          =\sqrt p\,m_f .
                 \quad}                                            \tag{3}
$$
只用不等号，单枚场腿的标记与接到固定号的全部补开边是两种记录。

## 只换一条真正贯穿

在原始的对齐场图上，给每条 $\gamma\in\mathscr C$ 各读一次**只换这条路**的表。记 $A^\gamma$ 为该表中包含整条 $\gamma$ 的 $Y$ 开簇，$F^\gamma$ 为其质量。则
$$
         \boxed{\qquad
           \mathbb E\sum_{\gamma\in\mathscr C} g(F^\gamma)
                               =T\mathbb E_{uv} g(F_A).
                \qquad}                                             \tag{4}
$$
这是单次实色配偶的换色。选定的一枚 $u$ 场腿和一枚 $v$ 场腿变为两枚显式横向插入，抽走这两枚源副本的编号恰好抵消阶乘，余下的全部场腿仍为 $X$ 色。展开 $Y_uY_v$ 时两枚 $Y$ 插入必须实际互配。对给定的振幅和补开表，刚才的奇偶计数换成两枚外腿必须同簇，权为相应的 $u_i v_j r_i r_j$。这给 (4)，同点两腿时也成立。参见[给定路径后的 FK 耦合](../../../ising-to-o-n/work/xy-cft/arm/attach.md#路径给定后的补开)。此处把有序选择从 $u$ 指向 $v$，不另除以二。

给定原图、时间和全部内部补开均匀数，考虑事件 $\gamma$ 已换色且其它**贯穿**均未换色。同端场路可任意。各 $\gamma$ 的这些事件互斥，各自概率是 $p(1-p)^{N-1}$。由 (2) 及开边单调性，该事件上 $A^\gamma$ 的全部点都属于一枚有标簇，且 $Z_f(p)\ge F^\gamma$。于是
$$
     p\,\mathbb E\left[(1-p)^{N-1}
                      \sum_{\gamma\in\mathscr C} F^\gamma\right]
                                  \le \sqrt p\,m_f .                \tag{5}
$$
$N=0$ 时括号为零。取 $p=1/(2T)$，则 $N\le2T$ 时 $(1-p)^{N-1}$ 有绝对常数下界。故
$$
      \frac1T\mathbb E\left[\mathbf1_{\{N\le2T\}}
                             \sum_{\gamma\in\mathscr C}F^\gamma\right]
                        \le C m_f/\sqrt T .                        \tag{6}
$$
剩余的是**实际配对贯穿数**的计数偏置尾。[相对角乘积](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)给
$\mathbb E[N e^{tN}]\le T e^t \exp[T(e^t-1)]$ 于 $t\ge0$，故
$\mathbb E[N\mathbf1_{\{N>2T\}}]/T\le C e^{-cT}$。这与 (4)、(6) 给出第一行及联合检验。对期望，按[横向 FK 三层分解 (4)](../../../ising-to-o-n/work/xy-cft/amplitude/ward.md#三层非负分解)，
$$
           \mathbb E_{uv}F_A^2
                \le \mathbb E_{uv}\sum_C F_C^2
                \le K_h(f,f)+m_f^2/T .
$$
在计数偏置尾上用 Cauchy，证明 (1) 第二行。整段没有假设 $S_{uv}$ 与 $N$ 有逐图次序。

## 无界纪录的后果

对三维自由临界 XY，假设[非零全格距及一臂增益](../../../ising-to-o-n/work/xy-cft/charge/soft.md)。在标准柱的无界曲率纪录 $T$ 上，任取离两端至少 $cR$ 的非负概率 $f$，则 $m_f\le C_c a_R T^\theta$，$\theta<1/2$。故
$$
          \Pr_{uv}(F_A\ge z a_R)
             \le C_c z^{-1}T^{\theta-1/2}+C e^{-c'T}.
$$
若另有 $G(f,f)\le C a_R^2$，即得 $\mathbb E_{uv}F_A/a_R\to0$。一个完整中段体窗或平面窗都符合此条件。直接用 (3) 只得共同小角中的有标簇质量。通过 (4)、(5)，这里取得原始零角下按两硬端取样的**同一条真实横向路所处簇**的上界。因而只须在这个取样下证明某一固定中段体窗有正概率达到磁单位的下界，就可排除无界曲率。现有[路径余图的接合](../../../ising-to-o-n/work/xy-cft/arm/attach.md)仍要求路径附近有足够的余图响应，尚未得到所需下界。
