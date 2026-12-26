# 周期小数据上的极限总作用与二次提取

**研究推导，待复核。** 使用[固定高度小场图](profile.md#结论)的实数据 $U=(z,B)$、小球 $\mathcal U_h$、向较细一级的数据映射 $\mathcal D_h$ 以及周期约定。$N$ 为细化总步数，$h$ 自最粗端编号。目标是比较两个不同去格距子列在实小数据上的总作用。本页给出紧性与剩余项估计，下一步在[逐步实压强](contraction.md)处理非线性积分。

## 候选总作用

固定 $\kappa,d,\ell$ 及实际的窗口和局部类。令 $N\to\infty$，取最粗环面边长 $M_N\to\infty$，使每个固定容许周期最终整除 $M_N$。可令 $M_N$ 含递增的阶乘倍数。由[中心反项的热力学唯一性](period.md#结论)，若要同时逼近热力学层值，还可将 $M_N$ 取得任意大。取任意满足下列条件的输入轨道。

* 每个 $N$ 的全部层在同一个局部类上界内，$5^{-2(N-h)}|\mathrm{mm}(\mu,h)|\le C$。
* 中心比较时另用 $\mathrm{mm}(\mu,0)=0$。也允许在原有限中心上增加 $s5^{-N}$ 的输入，$s$ 为[稳定区间](stability.md#留出固定质量区间)中的固定小数。

对每个固定 $h$，在任何固定容许周期 $m$ 上取小数据，复制到边长 $5^h M_N$ 的格上。将对应小场解交给下列三个逐站函数
$$
         W_h=\mathrm{WW}(\mu,h),\qquad
       S_h=\mathrm{SS}_h(W_{h+1}),\qquad
                   125 Z_{h+1}\circ\mathcal D_h^{(N)} .
$$
最后一项逐站先把下一级 $125$ 个子站的归一标量数据模平方求和，$\mathcal D_h^{(N)}$ 是尚未取极限的数据映射。以后 $Z_h(U)$ 表示 $|z|^2$ 的**每站平均**，同样用 $125 Z_{h+1}$ 记最后一项的每站平均。

三个站函数在固定小复数据盘有共同上界，且改动距给定站 $l$ 以外的任意数据时，该站函数的差至多 $C e^{-c l}$，距离用当层格步。使用[局部类和步定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L28-L80)、[下层和与数据平方](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L278-L336)及[单开关证明](fluctuation.md#内部的-hessian-比较)。数据已按 $5^{N-h}$ 归一，所以读子层模平方时其局部界的 $5^{-2(N-h-1)}$ 恰抵消。复盘以 $\Re z,\Im z,B$ 的独立复化为坐标。在固定小盘内，求解器和局部函数的全纯性给上述结论。各站函数都在粗数据的规范变换
$$
          z(q)\mapsto e^{-i v(q)}z(q),\qquad
          B(q,j)\mapsto B(q,j)+v(q+e_j)-v(q)
                                                                    \tag{1}
$$
下不变，只要求原、末数据都在盘内。另有电荷共轭 $z\mapsto\bar z,B\mapsto-B$ 和平移协变。

对所有固定 $h,m$ 和站项取共同的全纯收敛子列，使用有限维正规族。不同周期重复同一数据时站项的极限一致，因为复制到充分大的同一 $M_N$ 后两份数据完全相同。由[周期解的相容性](period.md#线性核与复制)与[小场图](profile.md)，第三项在实数据上已由 $\mathcal D_h$ 唯一确定。对前两项，将平均值减去零数据的平均值，记为 $q_h(U),p_h(U)$。这是每个周期上的总作用除以站数。以 $A_h$ 表示 $q_h$ 在常数据 $z(q)=t\in\mathbb R,\ B=0$ 的 $t^2$ 系数，则
$$
          A_h=\lim_{N}5^{-2(N-h)}\mathrm{mm}(\mu,h).                \tag{2}
$$
这由[常背景二次系数](range.md#闭合局部界)给出。对中心轨道有 $A_0=0$。

## 递推与归一

由[总和恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L112-L132)，在 $\mathcal U_h$ 上
$$
                  q_h(U)=125 q_{h+1}(\mathcal D_h U)+p_h(U).       \tag{3}
$$
在固定周期上应用有限格恒等式，输入的较细数据由[小场图 (1)](profile.md#结论)收敛，站项在小球内局部一致收敛，故可传递。若 $c_h$ 为 $p_h$ 在上述常数据的二次系数，设
$$
         D_h=1-\frac{4\kappa d^2 5^{-2h}}{2(1-1/25)} .
$$
常细标量的各级数据有[显式三次式](window.md#统一的一步输入)，故下一级归一数据的线性部为 $D_{h+1}/(5D_h)$。于是
$$
             D_h^2 A_h=5D_{h+1}^2 A_{h+1}+D_h^2 c_h .              \tag{4}
$$
$D_h$ 一致远离零。特别
$$
                V_h(U)=125 Z_{h+1}(\mathcal D_h U)
                           -5(D_{h+1}/D_h)^2 Z_h(U)                \tag{5}
$$
在常标量方向的二次系数为零，仍有上节的局部性和对称性。

## 实小量保留到四次尺度

给定一个当层的总量 $Q(U)$，设它是有限个上述站项线性组合的每站平均减零值。系数与站项的局部常数有统一界。以下也允许不同候选之差。假设
$$
           |Q(U)|\le a\quad\text{在全部周期及 }\mathcal U_h
                      \text{ 上},\qquad 0\le a\le C_0 .
$$
定义 $\mathcal L_p(a)=a(1+\log(C_0/a))^p$，零处取零。允许增大固定的 $C_0$ 或乘绝对常数，使所比较的数落在定义域内。存在固定整数 $p$，对 $Q$ 的常数据二次系数 $c_Q$ 及任意 $U\in\mathcal U_h$ 有
$$
 \begin{aligned}
 |c_Q|&\le C\mathcal L_p(a),\\
    |Q(U)-c_Q Z_h(U)|&\le C\mathcal L_p(a)\,s^4
      \quad\text{若}\quad
      \|U\|_\infty\le C_*s,\quad
      \|\nabla_{\rm lat}U\|_\infty\le C_* s^2,\quad 0<s\le1 .
 \end{aligned}                                                       \tag{6}
$$
常数可依赖给定 $C_*$，不依赖高度、周期或 $a$。这一步需要把小量 $a$ 本身留下，仅允许有限个对数损失。

**导数小量。** 在统一的小实数据球中，固定阶方向导数对上确界单位方向至多 $C_k\mathcal L_{2k}(a)$。沿实方向直线有固定复邻域和共同上界。按[实导数估计的 Taylor 截断](range.md#单步实差)，取次数为 $1+\log(C_0/a)$ 的充分大倍数，保留实区间 Markov 因子 $m^{2k}$ 即得。不同方向用极化。特别第一行成立。对 $s$ 大于固定小数时，第二行由原上界及第一行直接给出。以下取小 $s$，实 Taylor 展开到三次，四次余项因方向导数界已有 $C\mathcal L_8(a)s^4$。

**平移核的绝对矩。** 对二次、三次项，存在与周期无关的平移核，在相对位置 $y_2,\ldots,y_j$ 上有 $C e^{-c\max |y_i|}$ 界，$j=2,3$。说明此处的无限格核如何得到。固定站点的函数因指数局部性从周期数据连续延至全部有界小数据，可取任意越来越大盒内一致、盒外周期化的逼近。先保留半径 $l$ 内的变量并把其它取零，邻近两次截断之差在复盘至多 $C e^{-c l}$，导数在小盘有同一界。每阶展开每个半径只涉及多项式个变量组，故系数绝对可和，且具有指数尾。在周期数据上求值时可用这个无限格展开。把所有站项的平均按第一槽平移，就得到相对位置核。

进一步，设 $K_j$ 为任一这样的总量核，任意固定 $b\ge0$ 有
$$
    \sum_{y_2,\ldots,y_j}|K_j(y_2,\ldots,y_j)|
              (1+\textstyle\sum|y_i|)^b\le C_b\mathcal L_{p_b}(a).
                                                                    \tag{7}
$$
事实上在各槽代入动量和为零的平面波，取任意允许周期，复方向由实虚展开。导数小量给 Fourier 变换的 $C_j\mathcal L_{2j}(a)$ 界。允许频率稠密且核绝对可和，故对所有实频率成立。反演给每个系数同一上界。截在 $1+\log(C_0/a)$ 的充分大倍数以内，位置权和项数只多对数幂，尾用指数估计即得 (7)。

**二次项。** 一次项因常相位及共轭消失。二次项没有标量和键的交叉。纯标量由常相位及共轭使实二维分量矩阵为单位阵的倍数，核为偶。其空间常数项给 $c_Q Z_h$。其余按 $\|z(q+y)-z(q)\|^2$ 的平均估计，(7) 给 $C\mathcal L_p(a)s^4$。

纯键二次项须排除一阶空间导数。每个**站项**已经满足 (1)。在零处的两键 Hessian 对任一槽的离散梯度为零，可先以周期数据取导数。其两独立频率的 Fourier 变换以 $e^{ip_i}-1$ 的梯度列收缩为零。固定另一频率，把这一频率沿各坐标轴趋零，知在该槽频率零时整个矩阵为零。由于有指数尾，这在两槽分别成立并且变换光滑。限制到相反频率后，所得总量核的常数及一阶项都消失。故对任一 $k\in[-\pi,\pi]^3$，由 (7)，总量的键符号至多
$$
                        C\mathcal L_p(a)\sum_i|e^{ik_i}-1|^2 .
$$
此式中 $\mathcal L$ 的下标为固定的对数幂。对周期表用 Parseval 即得所需 $s^4$。若只使用全体站点相加后的规范不变性，上述两个独立的零频率消去不直接成立。

**三次项。** 在空间常量上，常相位和共轭使每个奇总次数消失。比对某站的平移核求值与全部输入取该站值，差的每项至少有一次位移差，至多 $C s^2\sum|y_i|$，其余两槽各付 $O(s)$。再用 (7)，证明 (6)。

## 在较粗解上的读数

若 $U\in\mathcal U_h$，逐次向细端读出数据 $U_l$，$l\ge h$，则
$$
           \|U_l\|_\infty\le C\,5^{h-l},\qquad
           \|\nabla_{\rm lat} U_l\|_\infty
                          \le C\,5^{2(h-l)} .                       \tag{8}
$$
第一式由[解的缩放与小球](profile.md#只用场值选择嵌套的小球)和 (1) 迭代。第二式可直接将[各层数据差分界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L101-L120)取极限。协变标量差改成普通差时，多出已受第一式平方控制的项。键数据是原 $A$ 的线段均值再乘 $5^{h-l}$，用一致 Lipschitz 界即可。所有这些 $U_l$ 留在 $\mathcal U_l$。

取两份候选之差 $\Delta$，令
$$
        d_h=\sup_{\mathcal U_h}|\Delta q_h|,\qquad
        b_h=\sup_{\mathcal U_h}|\Delta p_h|
$$
均对全部允许周期取上确界。由 (3)–(5)，对
$Q_h=\Delta q_h-\Delta A_h Z_h$ 有
$$
    Q_h(U_h)=125 Q_{h+1}(U_{h+1})+
       (\Delta p_h-\Delta c_h Z_h)(U_h)+\Delta A_{h+1} V_h(U_h).
$$
将 (6)–(8) 用于各项。递推至 $l=H$，末项 $125^{H-h} Q_H(U_H)$ 至多 $C5^{h-H}$，趋于零。于是
$$
    \boxed{\quad
     d_h\le C|\Delta A_h|+C\sum_{l\ge h}5^{h-l}
              \left(\mathcal L_p(b_l)+|\Delta A_{l+1}|\right),
          \qquad |\Delta c_h|\le C\mathcal L_p(b_h).
      \quad}                                                        \tag{9}
$$
这里 $\Delta$ 的两份候选有完全相同的高度图，因为 $x=d5^{-h}$ 与实际粗化数据固定。质量输入可以不同。式 (9) 将问题化为确定含质量信息的一列常量与每步压力差的实上界。
