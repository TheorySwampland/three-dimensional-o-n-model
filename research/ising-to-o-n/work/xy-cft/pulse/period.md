# 任意正场剖面的完整物理球柱与首奇异值

**研究推导，待复核。** 三维临界自由 XY 的任意伸缩不动磁聚点。取[全物理球柱谱隙](pillar.md#结论)、[全物理热迹和两端正测试](../pairball/heat.md)与[任意周期的磁比较](../hitting/period.md)。记 $h$ 为磁维数、$\nu=1/(3-h)$，$D$ 为完整物理径向能量。以 $0$ 表磁真空扇区。

## 结论

在时间段 $0<v<s\le1$ 上取第一色可测体源
$$
          bT\le q(v,n)\le BT,\qquad
                         0<b\le B<\infty,\quad T\ge1 .
$$
不要求有反射，不限制变化速度。$\mathscr U$ 表从 $0$ 到 $s$ 的[全物理有序热步](cap.md#同一端向量的中间热步)，瞬时生成元 $D-X(q(v,\cdot))$，不扣去能量。用 $\mathscr U_I$ 表其在一族物理荷直和上的限制，单荷写 $\mathscr U_\chi$。则
$$
 \boxed{\begin{aligned}
        \frac{\|\mathscr U_\chi\|}{\|\mathscr U_0\|}
                &\le \exp\!\big(-s[p_0(bT)-p_\chi(bT)]\big),\\
        \|\mathscr U\|&=\|\mathscr U_0\|,\\
        \frac{\operatorname{Tr}\mathscr U^*\mathscr U}
                      {\|\mathscr U_0\|^2}
                &\le 1+\exp(Cs^{-2}-c s T^\nu).
 \end{aligned}}                                                     \tag{1}
$$
$p_\chi(t)$ 表本荷在常数第一色源 $t$ 下的负最低值。常数只需模型及 $b,B$。特别相对于首奇异值的全部次奇异值平方和有上述指数尾，取固定 $s>0$ 即为 $C_s e^{-c_s T^\nu}$。

对任意只含非磁荷的 $I$，还有
$$
 \boxed{\quad
       \frac{\operatorname{Tr}\mathscr U_I^*\mathscr U_I}
                         {\|\mathscr U_0\|^2}
          \le \exp(Cs^{-2}-csT^\nu)\,
                            \operatorname{Tr}_{\mathcal K_I} e^{-sD}.
       \quad}                                                       \tag{2}
$$
源的总配分无需同逐时扣除的基态能量配分可比。特别允许两段正场在一张球面上发生跳变。

## 直接比较每个荷的范数

将 $q$ 接上时间反向的副本，作周期 $L=2s$ 的源 $f$。记常数源 $t=bT$。一周期的传递正是 $\mathscr U^*\mathscr U$，按[分段乘积与磁迹](../fixed/tilt.md#结论)及[有序积分](cap.md#同一端向量的中间热步)成立。两式先对阶梯源核对，一般情形保持共同界逐时在角窗范数内逼近，所有正长度段按算子范数收敛。每段均为迹类，在阶梯源上用[完整热迹 (4)](../pairball/heat.md#非齐次段)，归一因子在固定 $T,s$ 时有共同上界。可将长于一的段分开。取极限只需迹范数下半连续性。各单荷保持非负函数。

以 $v_\chi$ 为本荷的零场正单位底态，$\chi=0$ 时取 $\Omega$。按[局部增场 (2)](../pairball/gap.md#结论)，在 $m$ 个周期上同时把源从 $t$ 增至 $f$ 得
$$
  \frac{\langle v_\chi,(\mathscr U_\chi^*\mathscr U_\chi)^m v_\chi\rangle}
       {\langle v_\chi,e^{-mL A_t}v_\chi\rangle}
         \le
  \frac{\langle\Omega,(\mathscr U_0^*\mathscr U_0)^m\Omega\rangle}
       {\langle\Omega,e^{-mL A_t}\Omega\rangle},
             \qquad A_t=D-tX(1) .
$$
本荷的零场径向幂在分式内抵消。取 $m$ 次根送 $m\to\infty$，非负自伴紧算子 $\mathscr U_\chi^*\mathscr U_\chi$ 保持角正锥，故若范数非零，取任一首向量的绝对值仍是首向量，与 $v_\chi$ 配对严格正。常数源同理。因此得到 (1) 首行。由[基态间隙 (1)](../pairball/gap.md#结论)及[常数窗的强场改进](pillar.md#结论)，便有第二行，非磁部分的范数比至多 $e^{-csT^\nu}$。这两项对任意 $s>0$ 成立。

## 把单周期的迹增量放到磁开柱中

以下给出[磁周期迹比较 (2)–(3)](../hitting/period.md#改一份远离切口的源)所需的完整物理版本，标明 $s$ 依赖。令 $f_0,f_0+w$ 为任意周期 $L$ 的两个剖面，都在 $bT,BT$ 之间，$w\ge0$。选定一处切口，使 $w$ 在该周期支于距切口至少 $L/8$ 的部分。记从该处起一周期的算子为 $V,V'$。则对任一荷集 $I$ 有
$$
      \operatorname{Tr}_{\mathcal K_I} V'
           \le \exp(Cs^{-2}e^{-csT^\nu})\,
                 \frac{\langle\Omega,V'\Omega\rangle}
                      {\langle\Omega,V\Omega\rangle}
                         \operatorname{Tr}_{\mathcal K_I} V .       \tag{3}
$$
两份迹均非负且与切口无关，不要求 $V$ 自伴。

先对阶梯场，将迹换成任一单荷的两枚非负二阶向量的配对。用[真实薄层正测试 (2)](../pairball/heat.md#从两只薄球壳读出非负两端)，先取两端为任意两份该文给出的平方磁多项式角向量，切口的内外再有正底及共轭点作标记。在原格先给定这一周期两端真角，因两端及外段标记非负，$w$ 的指数条件均值至多为给定两端全正时的均值。用的是[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，所有已有源仍保留。这个上界只读柱内核，故可放回普通真空图上计算两壁钉正的对数增量。

具体地，以周期中点的物理半径为一。$w$ 的支撑在厚度 $O(s)$ 的环带内，离两端均至少 $c_1s$。用 $C s^{-2}$ 只边长 $\epsilon s$ 的小立方体切分，$\epsilon$ 足够小。在每只小块外取宽度和距块距离均为固定小倍 $s$ 的最大模壳，不碰两端，里面有完整 $bT$ 量级的场。逐块给 $w$ 增场，保留此前所有块。由[正场壳的混合压强 (2)](../screening/wall.md#全正混合压强)，在任一步，给两端钉正与不给钉正时的对数配分增量之差至多 $Ce^{-csT^\nu}$。确实两个增量源分别为本块和壳外的两层硬钉。$sT^\nu$ 大时用自然长度 $c_2 T^{-\nu}$，如[固定尺度的换元](pillar.md#两个空端)，$sT^\nu$ 有界时只用硬接线曲率的常数界。壳的长宽比在两种用法中都有共同上界。

送格距、正标记缩宽及远端极限后，普通无钉的增量比正是 $\langle\Omega,V'\Omega\rangle/\langle\Omega,V\Omega\rangle$，来自同一周期真空开柱。原格比较在分子分母间的零场径向因子相同。按[两端正测试的稠密性](../pairball/heat.md#从两只薄球壳读出非负两端)，所得齐次双线性上界传到任意单荷非负端点。一般可测 $f_0,w$ 可按时间阶梯逼近，保留非负及两侧余量，按算子范数传递。最后每荷对递增分箱的归一指标正交表求和，投影强趋恒等，按迹类收敛取得 (3)。同理可见各迹非负。单荷求和再穷尽即可。切口改变只交换两段因子的次序，迹的循环性仍成立。

将 $f-t$ 沿一周期分成固定有限份，各份均可另选切口满足上述余量。依次从 $t$ 加到 $f$。以原左端作共同起点，记 $Z_m(g)$ 为 $m$ 周期磁开柱两端取真空的配分。由[正场开柱增量 (3)](../hitting/period.md#用开柱吸收每次增量)，
$$
        \frac{Z_m(f_0+w)}{Z_m(f_0)}
            \ge
         \left(\frac{\langle\Omega,V'\Omega\rangle}
                    {\langle\Omega,V\Omega\rangle}\right)^{m-1}.
$$
这里仅在磁开柱使用 Ginibre，逐段保留其它已有非负源。将 (3) 逐步相乘，最后开柱配分在两端源的 $m$ 次根极限分别为 $\|\mathscr U_0\|^2$ 与 $\exp(Lp_0(t))$，所以
$$
     \boxed{\quad
       \frac{\operatorname{Tr}\mathscr U_I^*\mathscr U_I}
                                {\|\mathscr U_0\|^2}
            \le \exp(Cs^{-2}e^{-csT^\nu})\,
                  \operatorname{Tr}_{\mathcal K_I}
                           e^{-2s(A_t+p_0(t))}.
              \quad}                                                \tag{4}
$$
这里 $I$ 也可以取全部荷。

## 从常数源抽出间隙

写 $G=A_t+p_0(t)$。按[全物理热迹 (1)](../pairball/heat.md#结论)，
$$
               \operatorname{Tr}_{\mathcal K_I} e^{-sG}
                    \le e^{Cs^{-2}}\operatorname{Tr}_{\mathcal K_I}
                                                    e^{-sD}.
$$
由[完整谱隙](pillar.md#结论)，当 $t\ge1$ 时，$G$ 在磁基态的正交补上至少 $c t^\nu$。当 $bT<1$ 时可用 $G\ge0$，将 $e^{csT^\nu}$ 的损失吸收进常数。故 (4) 在非磁部分给 (2)。在全空间，常数源热迹的首项为一，其余在 (4) 右侧至多
$\exp(Cs^{-2}-csT^\nu)$，因[完整物理热迹计数](../copy/purity.md#结论)。首项额外损失由 $e^u-1\le u e^u$ 同样控制，取 $u=Cs^{-2}e^{-csT^\nu}$。即得 (1) 末行。

这给出了相对首项的平方和与任意非磁扇区的分开估计。对于中间热步夹在两端真源制备中的归一配分，尚须比较该配分与首奇异值；本页没有在一般端态上给这种下界。
