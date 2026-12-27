# 弱桥的任意阶有序时间在矩阵乘积下取等

**研究推导，待复核。** 使用[可积纪录下的两张图](../frame/inside.md#结论)的设定。三维零场最近邻球面、$N=3,4$，先在偶周期磁化率端点取原温度周期热力学极限。假设 W，取有效尺度、向外幂、$3/2<\rho<2$ 的带内条件及另一个 $1<\rho_0<3/2$ 的可积纪录。旧路后的合格图为 $q$，弱端 $W$ 非负，$V_q(W,f)=1$，$f$ 为非负光滑磁窗，$D\Subset\{f>0\}$ 位于未动开侧。记 $\nu=\mu^q_{W,f}$，$B$ 为实际终点除以 $s$，时间除以 $m_s=s^3 b_s$，$h$ 为[弱端响应](../frame/restart.md#结论)的极限，$p_g=G*g$，$\alpha=1/\sqrt2$。

## 结论

按[无序时间的记号](../frame/propagate.md#只拆出带弱端的那条路)，$L_\pi(d\mathbf x)$ 为 $n$ 枚位置按 $\pi$ 次序在同一条弱桥上读取的时间测度。令
$$
 \begin{aligned}
      m_{\pi,g}&=\lim_s\int (g/f)(B)L_\pi(d\mathbf x)\,d\nu ,\\
      b_{\pi,g}&=\alpha^n h(x_{\pi(1)})
          \prod_{a<n} G(x_{\pi(a)}-x_{\pi(a+1)})
                    p_g(x_{\pi(n)})\,d\mathbf x .
 \end{aligned}
$$
$g$ 为任意满足 $|g|\le C f$ 的固定光滑窗，位置在 $D$。左式先取共同弱聚点。对任意复对称无迹 $N$ 阶矩阵 $T_1,\dots,T_n$，
$$
 \boxed{\quad
        \sum_{\pi\in\mathfrak S_n} m_{\pi,g}\,T_{\pi(1)}\cdots T_{\pi(n)}
          =\sum_{\pi\in\mathfrak S_n} b_{\pi,g}\,T_{\pi(1)}\cdots T_{\pi(n)} .
       \quad}                                                       \tag{1}
$$
矩阵可不对易。这里未从 (1) 直接读出每个排列单独取等。

## 加权候选列的最高项

固定第一坐标互离的若干紧盒，取[多个平面的逐格表](leading.md#位置颜色及结论)的 $\eta_j=(1,n_j)$、$I$、$d$、$H_I,P_{I,s}$，各处标签可以删至一枚或零枚。放入一根弱腿
$$
 \begin{split}
   Q_{I,s}(w)&=\left\langle U_\zeta(W)H_I
                \exp\{U(w)-\langle U(w)^2\rangle_q/2\}\right\rangle_q ,
             \quad \zeta=(1,n_*),\quad |n_*|=1,\\
   l_W(w)&=-[\zeta,h(w)],\qquad
          h(a)=\lim_s\int (a/f)(B)\,d\nu .
 \end{split}
$$
体窗仍限于绝对值受 $C f$ 控制，源可以先只取固定有限维空间。$h$ 在 $D$ 上是所述密度。$d\mathbf x$ 在格上用 $s^{-3}$ 倍计数的乘积，删光标签的位置也保留。下面证明
$$
 \begin{aligned}
   &M_s=1+\sum_{J\subset I}\mathrm i^{|J|+1}Q_{J,s}(\mathrm i f,0),
                  \qquad M_s\ge1,\qquad \int M_s\,d\mathbf x\lesssim1,\\
   &\left(\frac{Q_{I,s}}{M_s}\right)_{\![d+1]}
                 -M_s^{-1}l_W\prod_{a\in I}l_a\longrightarrow0
                       \quad\text{依 }M_s\,d\mathbf x\text{ 的测度}.       \tag{2}
 \end{aligned}
$$
行 $l_a(w)=-[\eta_a,p_w(x_a)]$ 用每处的实际定标位置。更精确地，随 $M_s\,d\mathbf x$ 取所有位置、$p_s=1/M_s$、$P_{J,s}$ 和 $Q_{J,s}/M_s$ 的联合聚点时，极限表 $Q_J$ 几乎处处为次数至多 $|J|+1$ 的多项式，最高项等于 $p\,l_W\prod_{a\in J}l_a$。

先说明普通位置测试下的界和最高项。在以非负光滑位置窗作乘积测试以后，未删去的单标签成为普通磁腿，两枚同处标签合成无迹对称张量。考虑
$$
                    Q_{J,s}
        =\langle U_\zeta(W)\,H_J\,e^{U(w)-\langle U(w)^2\rangle_q/2}\rangle_q .
$$
照[矩阵切口](../tensor/cut.md#原格点恒等式)拆出带 $W$ 的唯一支。沿它经过任意一批双标签，在普通磁腿或源上结束，未使用的腿在末图上读。若末端是源，选择它抵消对应阶乘，多出一次源。若末端是一枚单标签，直接用其位置窗。两端的空间权都由 $C f$ 控制。零或任意固定个源系数可以这样计算。

* 以 $\mathrm i^{|J|+1}Q_{J,s}(\mathrm i f,0)$ 计，内积 $1-n_a\cdot n_b$ 非负，故整个逐格项非负。可在所取各盒上用非负光滑上包络。合并位置后，弱桥的标记只需[任意固定阶时间高矩](../frame/restart.md#多添普通桥)，末图上的普通磁腿和无迹张量只需[固定阶矩](../frame/inside.md#结论)。实指数用 Cauchy 和[带一根弱腿的磁矩](../unmarked/extra/weak.md#同窗磁矩)，所以积分有界。这一步直接保留各处自己的零方向，不将穿过奇数枚标记的闭圈改成共面词。
* 对任意源的固定系数，末图上的矩可先在乘积测试以后用同一[固定阶恢复](../frame/inside.md#结论)。与路径上任意固定次的时间相乘时，用 Hölder 即可。扣去指数以后，末图的高斯式对源的次数至多为在末图所留的标签数。只有弱腿直接接源且所有标签都留给末图的项能在总次数 $|J|+1$ 出现。此时各处真腿都接普通源，双标签按单位 $1/(\alpha b_s)$ 已消去 $\alpha$，故最高项的测度极限是
$$
                l_W(w)\prod_{a\in J}l_a(w)\,d\mathbf x .
$$
横轴或纵轴都只使用双线性收缩。对所取的紧盒可先用支撑在稍大互离开盒内的连续测试，最后在开盒内限制。位置测试从乘积推广到连续函数，由第一项的非负上包络和有限磁阶即可。具体地，固定磁阶可将所有磁窗方向按模放大为纵场 $C f$，保持真标签之间的非负收缩，然后用同一正级数的固定项。

由于 $M_s$ 包含所有子表的纵场值，相邻商同[无弱腿的第一条事实](leading.md#相邻商和两枚删除)给 $Q_{J,s}/M_s$ 的正规性和次数界。对联合聚点，第一项证明了
$$
        \int \varphi(\mathbf x)(Q_J)_{[|J|+1]}\,d\Lambda
         = \int \varphi(\mathbf x)\,p\,l_W\prod_{a\in J}l_a\,d\Lambda .
$$
这里 $\Lambda$ 是联合测度，$\varphi$ 为任意紧支连续位置测试。这还没有在极限位置的同一纤维上逐项取等。

用删腿归纳得到后者。$J=\varnothing$ 时为一次项的定义。对 $a\in J$，删一枚弱腿和一枚真腿的实源 Rayleigh 比较为
$$
             Q_J P_{J-a}\le Q_{J-a} P_J ,
$$
两侧各只除过一次 $M_s$。最高项按[逐格最高项 (1)](leading.md#位置颜色及结论)及归纳假设给
$$
       \left((Q_J)_{[|J|+1]}-p\,l_W\prod_{b\in J}l_b\right)
                                      \prod_{b\in J-a}l_b\le0 .
$$
括号外的因子只依位置，括号内投影为零，故整个乘积作为联合测度的密度几乎处处为零。先取可数稠密的实源，再作多项式延拓。因每个 $l_b$ 在纵向 $f$ 源上都非零，即得 (2)。同一证明可在源空间增加有限张窗以后再作。

## 弱腿上消去横场

现在 $I$ 在每一处都有两枚标签。取 $e$ 为单位横色，$w=(\mathrm i t f,r e g)$，并在极限的各处位置要求 $p_g(x_j)=0$。联合极限中写
$$
        F(t)=\mathrm i^dP_I(\mathrm i t f,0),\qquad
        T(t,r)=\mathrm i^{d+1}Q_I(\mathrm i t f,r e g).
$$
[无弱腿的横场消去 (2)](leading.md#消去一份实横场)允许在 $F$ 补入相同的 $r e g$。于是
$$
        \Re\frac{T(t,r)}{F(t)}\ge0\qquad(\Re t>0,\ r\in\mathbb R).
$$
这是对公共纵轴取弱腿的对数导数，$F$ 无极点且在右半平面无零点。由 (2) 的最高项，$[r^k]T$ 在 $k\ge2$ 时对 $t$ 的次数至多 $d-1-k$。若最高正次数 $k\ge2$，对 $r\to\pm\infty$ 再用同一纯虚常数或 Harnack 论证，它只能为零。$[r]T/F$ 则是纯虚常数，令 $t\to+\infty$ 用 (2) 即得
$$
                  [r]T=\mathrm i(n_*\cdot e)\,h(g)\,p F.           \tag{3}
$$
对可数稠密的窗先同时取限，故 (3) 中可在各纤维按位置选择满足条件的有限线性组合。投影时 $p P_I$ 按普通位置测度取极限，因 $p_s M_s=1$。所需的只是该极限投影，不需 $P_I$ 低阶系数在纤维上为常数。

## 矩阵乘积还原

把 (3) 在 $t=0$ 的等式投影到位置变量。与[拆开弱端一支 (3)](../frame/propagate.md#只拆出带弱端的那条路)相同，改用
$$
           \xi=e_1+\mathrm i n_*,\qquad
           T_j=(e_1+\mathrm i n_j)(e_1+\mathrm i n_j)^\top ,
$$
横色按自然嵌入书写。双标签从 $1/(\alpha b_s)$ 改为该页的 $1/(2 b_s)$，只须在两边同乘 $(\alpha/2)^n$。弱腿直接接 $g$ 的项在 (3) 两侧抵消，因为普通位置投影正是[两张图的矩恢复](../frame/inside.md#结论)中的高斯式。凡弱腿途经非空真子集 $A$ 的项，都等于
$$
 \left(\sum_{\pi\in\mathfrak S_A}
          m_{\pi,g}\,\xi^\top T_{\pi(1)}\cdots T_{\pi(|A|)} e\right)
     \cdot P^{\rm G}_{I\setminus A}(0)\,d\mathbf x_{I\setminus A} ,
$$
这里 $I\setminus A$ 表余下位置，$P^{\rm G}$ 用同一组张量的高斯真空值。末图的应用仍先对乘积测试，使用条件矩的一次绝对误差。按 $n$ 作归纳，低阶 (1) 使每项在所有位置 $p_g(x_j)=0$ 时为零。为明确按位置的说法，可用[无序时间公式 (1)](../frame/propagate.md#结论)和非负性，使每个 $m_{\pi,g}$ 对体积有密度。由此在几乎处处的互离位置，
$$
         p_g(x_j)=0\ (\text{所有 }j)
           \quad\Longrightarrow\quad
               \sum_\pi m_{\pi,g}\,\xi^\top T_{\pi(1)}\cdots T_{\pi(n)} e=0 .
                                                                    \tag{4}
$$
空积按恒等矩阵，$n=1$ 可直接用[真实一访](../frame/restart.md#结论)。

$\xi$ 张成全部颜色，$T_j$ 张成所有无迹对称阵。事实上分别用 $n$ 和 $-n$ 先取纵横混合项，再取纵轴平方与任意横向平方之差。换纵轴方向还可使终端 $e$ 取遍一组基，故 (4) 对整个矩阵成立。只须有限多种方向。按[末端位置判别](../arrival/order.md#末端位置的有限维判别)，左边对任意终窗 $g$ 是各个 $p_g(x_j)$ 的矩阵系数线性组合，系数可在互离小盒积上局部取为有界变差测度。

在第 $j$ 处用[真实终点壳](../frame/propagate.md#缩去末端的一枚标记)的算术平均，确定相应的系数。若 $j$ 之后还有某一枚 $k$，将其余位置限在互离小盒，终点也限在 $j$ 盒，则只用 $j,k$ 有序两刀时壳项的质量至多为 $C/I(r)$，因为 $k$ 同时与 $j$、终点互离。先把其它时间乘积按紧区总时间截断，再用壳二阶界和总时间高矩去截断。于是只剩 $j$ 最后出现的各项，而它们都在最右边乘相同的 $T_j$。去掉 $j$ 的一枚壳后，用低阶 (1) 乘 $T_j$ 即可，无须低阶每个次序已分别取等。这正给出参考矩阵的相同系数。对所有 $j$ 使用，再按无序时间公式略去等高集合，完成 (1)。
