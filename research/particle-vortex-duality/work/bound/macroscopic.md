# 大点荷扣除 Coulomb 能后的自由能

**研究推导，待复核。** 固定原齐次 GG 的一层，保留全部整数扇区，取[三向周期自由能](../diagonal/magnet.md#结论)和[全空间磁通长波原理](../insertion/induction.md#结论)的参数，格步记为一。$X=*(m+db/(2\pi))$，$\partial X=q$ 用净流出，$c=g^2/(4\pi^2)$。每一张有限表先取无偏正方偶周期的热力学聚点，允许单侧律和冻结质量的趋零误差。记 $z(q)$ 为裸点配分比，
$$
        H_q=e^{E(q)/(2c)}z(q),\qquad
           E(q)=\langle q,G_{\rm lat}q\rangle ,
$$
其中 $G_{\rm lat}$ 是无限格正 Laplace 算子的 Green 核。只在本页及[稀释极限](dilute.md)中，用 $L\to\infty$ 表放大距离，**不改变物理格距**。

## 结论

取固定有限个标签，
$$
   q_L=\sum_i b_{i,L}\delta_{x_{i,L}},\quad
          b_{i,L}\in\mathbb Z,\quad \sum_i b_{i,L}=0,\quad
   \frac{b_{i,L}}{L^2}\longrightarrow d_i,\qquad
   \frac{x_{i,L}}{L}\longrightarrow y_i .
$$
允许任意速度的合点，甚至格点重合。置
$$
   f=\sum_i d_i\delta_{y_i},\qquad
   g_f=-\nabla\sum_i\frac{d_i}{4\pi|x-y_i|},
           \qquad \operatorname{div}g_f=f .
$$
记 $I$ 为每格三向固定磁密度自由能，$p=I^*$ 为恒磁源压强增量。按[周期余项](../diagonal/magnet.md#结论)，$R(v)=I(v)-|v|^2/(2c)$ 非负、有界、Lipschitz 且按整数向量周期。则
$$
 \boxed{\quad
      \lim_{L\to\infty}-L^{-3}\log H_{q_L}=\mathscr A(f)
       :=\inf_{\substack{v\in L^2(\mathbb R^3;\mathbb R^3)\\
                         \operatorname{div}v=0}}
           \left\{\frac{\|v\|_2^2}{2c}
                          +\int_{\mathbb R^3} R(g_f+v)\right\}.
       \quad}                                                      \tag{1}
$$
该值有限，极小值可达。特别两个相反大荷的宏观距离趋零时，右端为零。未从此断定剩下的低阶项对内部间隔不敏感。

扣除的 $E$ 包括自能和交叉项。单枚 $L^2$ 量级点荷的自能通常已有 $L^4$ 量级。直接把它作为连续 $L^2$ 散度约束会使代价无穷。下面先在原格精确减去一份紧支梯度，再把余量与[整数切口](../insertion/repair.md)接合。

## 将大荷移到一层光滑的散度

取固定 $\chi\in C_c^\infty(\mathbb R^3)$ 在所有宏观点及其一邻域为一。沿对偶边取 $D$ 为终点减起点。定义
$$
  \begin{aligned}
       g_L&=-D G_{\rm lat} q_L,\qquad
       U_L=-D(\chi(\cdot/L)G_{\rm lat}q_L),\qquad
       f_L=q_L-\partial U_L,\\
       U&=-\nabla\!\left(\chi\sum_i\frac{d_i}{4\pi|x-y_i|}\right),
                    \qquad f_*=f-\operatorname{div}U .
  \end{aligned}
$$
$f_*$ 光滑紧支，积分零。$U$ 紧支且局部可积，$g_f-U$ 为 $L^2$ 中的梯度。格点上 $U_L$ 外伸为零，可放入充分大的环面。以下三项极限按格位置除以 $L$ 读取，
$$
 \begin{gathered}
   U_L\to U\quad\text{离开各点的紧集上一致},\qquad
   Lf_L\to f_* \quad\text{全域一致},\\
              L^{-3}\|g_L-U_L\|_2^2\to\|g_f-U\|_2^2 .             \tag{2}
 \end{gathered}
$$
确实 $f_L$ 只在截断变化区及一层邻域非零。格核扣除 $1/(4\pi|z|)$ 的余项及前两次差分为 $O(|z|^{-3-j})$，$0\le j\le2$，按[格余项分壳](cluster.md#完整-maxwell-扣除在远处的符号)在乘 $j$ 个差分因子后求和即可。因此变化区的差分极限给前两项。外区 $|z|>A L$ 且 $A$ 充分大时，$|g_L(z)|\le C L^2/|z|^2$，所用归一平方尾至多 $C/A$。这给第三项。

在带荷权中将 Maxwell 代价改为 $\|X-U_L\|^2/(2c)$，其配分仍除通常无荷真空，记结果为 $Z_L^\sharp$。因 $U_L$ 是梯度，
$$
               Z_L^\sharp=e^{-\|g_L-U_L\|_2^2/(2c)} H_{q_L}.        \tag{3}
$$
等式在容纳截断的每个大环面上也成立，右端 $E$ 仍用全格，只须按分部求和写 $\langle X,U_L\rangle=\langle g_L,U_L\rangle$。此后只需证明
$$
    \lim_L-L^{-3}\log Z_L^\sharp
         =\inf_{\substack{w\in L^2\\\operatorname{div} w=f_*}}
                   \int \mathcal L_x(w(x)),\qquad
           \mathcal L_x(w)=|w|^2/(2c)+R(w+U(x)).                  \tag{4}
$$
事实上此处 $w=g_f-U+v$，$v$ 闭，二者正交，代入 (2)–(4) 即得 (1)。

## 变分式与光滑逼近

虽然余项单独不必凸，$\mathcal L_x$ 是 $I(w+U)$ 减一个仿射函数。它的共轭为
$$
    \mathcal L_x^*(a)=p(a+U/c)-a\cdot U-|U|^2/(2c).
$$
由 $R$ 的界，有
$$
        c|a|^2/2-\|R\|_\infty\le \mathcal L_x^*(a)
                                             \le c|a|^2/2 .
$$
在 $U$ 的支撑外可以零代替左端的下界。故 $\mathcal P(a)=\int\mathcal L_x^*(a(x))\,dx$ 在 $L^2$ 上有限连续且凸。它的共轭就是 $\int\mathcal L_x$，用有界盒中的有理向量逐点取最大再逼近即可，见[二次增长下的对偶](../insertion/induction.md#指数紧性和率上界)。取一紧支光滑向量场 $w_0$ 满足 $\operatorname{div} w_0=f_*$，可在大盒用[沿三轴取原函数](../insertion/induction.md#有限代价场的逼近)的做法。将 $\mathcal P(a)-\langle w_0,a\rangle$ 在梯度闭子空间取下确界，等价于对商空间上的函数取双共轭。确实它有全局二次下界，商函数有限且局部有界。得 (4) 右端等于
$$
       \sup_{\phi\in C_c^\infty}
             \left[-\int f_*\phi-\mathcal P(\nabla\phi)\right].    \tag{5}
$$
原极小值有限由 $w_0$ 可行，弱下半连续和二次下界给出可达性。

在 (4) 右端只试光滑紧支 $w$ 足够。对任意有限代价的 $w$，$v_0=w-w_0$ 闭且 $\int I(v_0)<\infty$，因为只在固定紧集上有改动，该处有二次加常数的上界。由[有限代价闭场逼近](../insertion/induction.md#有限代价场的逼近)，取光滑紧支闭 $v_j\to v_0$ 于 $L^2$，$\int I(v_j)\to\int I(v_0)$。加回 $w_0$，在 $U,w_0$ 的共同大盒上，平方项和 Lipschitz 余项均按积分收敛，外部未改。即得所需逼近。

## 局部压强上界

对 (5) 中固定的 $\phi$，令 $a_L=D(L\phi(\cdot/L))$。在 $Z_L^\sharp$ 中加真实源 $\exp\langle a_L,X-U_L\rangle$，记比值为 $Z_L^\sharp(a_L)$，分母仍为无偏真空。源因子恰为 $\exp(-\sum f_L L\phi)$。因此 (4) 中代价的下界只需
$$
            \limsup_L L^{-3}\log Z_L^\sharp(a_L)
                                    \le\mathcal P(\nabla\phi).      \tag{6}
$$

先取定层唯一质量。将荷、$U_L$、$a_L$ 都放在同一格胞内，边长 $\sim A L$，留固定比例余量。在偶数胞的环面上，按[实面源棋盘 (3)](chess.md#带实面源的棋盘)反射铺满。这里一胞除源和荷外还含确定实面位移 $U_L$，等价于用源 $a_L+U_L/c$ 和相应常数，故棋盘逐字适用。胞壁远离确定位移，不跨缝重复加位移。分子依次估计如下。

* 以边长可比 $\delta L$ 的小立方分割，离每个点小于固定 $\zeta L$ 的盒及其交盒划为内区，$0<\delta<\zeta$。对其中所有整数坐标改用中心为最邻近 $U_L$ 整数的参考高斯。按[局部增长界 (1)](../insertion/repair.md#局部自由能)，写 $m'=*m-\operatorname{round}U_L$，真面减位移为 $m'+*db/(2\pi)+O(1)$，主角有界，故仍有同样的 $a'(|m'|^2+y^2)-C$ 下界，$y=\rho^2$。源 $a_L$ 一致有界。舍去内区的全部散度约束及作用只付 $C_{\phi}(\zeta+\delta)^3L^3$ 的每胞对数。**常数与点处位移大小无关**。在外区保持原参考测度，位移有依赖 $\zeta$ 的固定界。
* 舍去跨缝作用与闭性检查只付 $O_{\zeta,\delta}(L^2)$。外区按[紧支源的开盒估计](../insertion/induction.md#紧支源的上界)将 $a_L+U_L/c$ 换为相应盒心常量，包含 $db$ 的部分作分部求和。具体地 (2) 在外区给出固定 $\zeta$ 下的振荡 $O_\zeta(\delta)+o_L(1)$，而开盒内的整数总二阶矩至多为依赖 $\zeta$ 的常数乘体积。于是替换误差除以 $L^3$ 在先 $L\to\infty$ 后 $\delta\downarrow0$ 时为零。用[开盒上界 (6)](../insertion/repair.md#开盒上界)，扣除真空体压强后，另有确定项 $-a_L\cdot U_L-|U_L|^2/(2c)$，所得恰为外区 $\mathcal L_x^*(\nabla\phi)$ 的积分。各反射胞给相同值，因 $p$ 保持分量反号和置换。

内区漏掉的真空体项和目标积分都是 $O_\phi(\zeta^3)$。在固定 $L$ 先送周期，随后送 $L,\delta^{-1},\zeta^{-1}$，得 (6)。对任一周期聚点，先在固定 $L$ 用[带荷的实源质量序](../current/unique.md#真实磁通倾斜的质量序)从稍大的唯一质量压住该配分比，位移只是实源和常数。固定 $\zeta$ 时外区所有局部压强随参数连续，内区仍有同一界，故令辅助质量回到原值即得一般情形。


## 使整数散度精确的背景

反向固定一份光滑紧支 $w$，$\operatorname{div}w=f_*$。在原格各个正向面取 $*^{-1}w$ 的缩放面积平均，星算回对偶边，记为 $w_L^0$。于是散度为相应体平均除以 $L$。由 (2)，
$$
       r_L=f_L-\partial w_L^0,\qquad
                      \|r_L\|_\infty=o(L^{-1}),\quad\sum r_L=0 .
$$
在固定倍 $L$ 的立方内有一实边表 $e_L$，$\partial e_L=r_L$，$\|e_L\|_\infty=o(1)$。具体从 $r_L$ 减去按第一个坐标的行平均，对差沿该坐标作部分和。余下的行平均依次沿第二、第三坐标同做，最后总平均为零。所得表不穿外壁，代价至多 $C L\|r_L\|_\infty$。故
$$
        u_L=U_L+w_L^0+e_L,\quad
        \partial u_L=q_L,\qquad
        u_L-U_L\longrightarrow w\quad\text{全域一致}.               \tag{7}
$$
在所有离点紧集，$u_L$ 还一致趋于 $U+w$。这允许只在光滑部分与平稳样本接合，原格最大的各分量无需截掉。

## 局部试探律

取固定宏观立方 $D$，在其严格内部容纳上文全部支撑，使用实际格盒 $LD$。无偏真空给出外部样本。在固定外部下比较修改后的带荷配分和无荷配分。分母满足[条件开盒上界 (5)](../insertion/induction.md#目标为光滑紧支闭场时的下界)。分子与分母之比对原外部平均即 $Z_L^\sharp$，因为第一步可在内部取任一实现 $q_L$ 的整数串，再乘确定位移的改权。对固定 $L$ 的局部指数可用 Maxwell 高斯界传至热力学聚点。以下按[阵列的条件积分](../insertion/prism.md#将恒定磁通在两端打开)对这个平均取 Jensen，对分子用另一份试探律的参考熵，保留外部边际。

**不作平稳拼接的内区。** 仍先固定 $\zeta>0$，除去上节距点 $\zeta$ 内的小盒，保留这部分的实背景 $u_L$，不作平稳替换。参考整数在此用 $\operatorname{round}U_L$ 作中心，与同一底层计数测度相容，不改变配分。由 (7)，整数化前该处与参考中心的差有只依赖 $w$ 的共同上界。后续整数化每边误差至多一，此处的熵和修改后 Maxwell 代价总和只付 $C_w(\zeta+\delta)^3L^3$。标量和角可直接用连续参考边际。靠内外区接缝固定层的作用另付 $O_{\zeta,\delta,w}(L^2)$，因 $U_L$ 在接缝处有固定界。

**外区平稳拼接。** 各外区小盒的平均磁密度目标为 $U+w$ 的盒心值。按[局部自由能 (3)](../insertion/repair.md#局部自由能)取均值和自由能误差都不超过 $\delta$ 的平稳律，各盒独立。$u_L$ 在小盒内闭，故[实数切口 (5)](../insertion/repair.md#小势与实数切口)可在每盒厚度比例 $\eta$ 的边带将核心样本接回 $u_L$。在大盒外缘另留 $\eta L$ 的一带，从原样本以逆向切口接回零，这里 $u_L$ 恒为零。所有接合改动都是旋度，不改 (7) 的散度。最后在整个剩余区域作[回路整数化](../insertion/repair.md#整数化与费用)。$q_L$ 为整数，故每个非整数边的端点至少还接一条非整数边，原来的论证保留每一站的散度。核心已是整数，不受影响。

给出相对于无源长波下界的费用变化。在外区核心，普通负对数作用增加
$$
        -(X,U_L)/c+\|U_L\|^2/(2c) .
$$
给定该盒 $U$ 的中心值 $u$ 和 $w$ 的中心值 $w'$，由平稳均值、(2)、(7)，核心单位体积相对于无偏真空的代价至多
$$
       I(w'+u)-(w'+u)\cdot u/c+|u|^2/(2c)+O_{\zeta,w}(\delta)+o_L(1)
        =\mathcal L_{\rm center}(w')+O_{\zeta,w}(\delta)+o_L(1).
$$
由平移不变性，角差部分的均值严格为零。外区的共同二阶矩上界允许依赖 $\zeta,w$。边带和原样本接合区按[切口面积和二阶矩 (6)–(7)](../insertion/induction.md#目标为光滑紧支闭场时的下界)付
$C_{\zeta,w,D}(\eta+\delta+\delta^2/\eta^2)L^3+o_{\zeta,\eta,\delta,w,D}(L^3)$。这里对 (7) 中 $e_L$ 只需在 $\eta,\delta$ 固定时让它小于 $\delta$，小盒内振荡为 $O_{\zeta,w}(\delta)$。非核心的整数参考熵按中心化后的参考负对数权控制，所以内区没有 $U_L$ 自身的平方项。内区核心漏掉的目标积分也只是 $O_w(\zeta^3)$。

先送 $L\to\infty$，再依次送 $\delta,\eta,\zeta$ 到零，得到
$$
       \limsup_L-L^{-3}\log Z_L^\sharp
                                  \le\int\mathcal L_x(w(x)).
$$
这证明 (4)，从而证明 (1)。所有小盒近似均在已固定的格距下进行，格层号可以进入每个切口常数。

## 两个直接结论

* 若给每一枚点各扣自能且 $y_i$ 两两互异，则
  $$
      \lim_L-L^{-3}\log
       \left(e^{G_{\rm lat}(0)\sum_i b_{i,L}^2/(2c)}z(q_L)\right)
       =\mathscr A(f)+\frac1{4\pi c}
                      \sum_{i<j}\frac{d_i d_j}{|y_i-y_j|}.
  $$
  这里交叉项可能为负。连续合点时仍应使用 (1) 的完整能。
* 对任意有限点表 $f$，$\mathscr A(f)\ge0$，且 $\mathscr A(f)=0$ 当且仅当 $f=0$。若为零，可达性迫使 $v=0$ 且 $R(g_f)=0$ 几乎处处。由[周期余项的零点](../diagonal/quantum.md#结论)，点外连续的 $g_f$ 必为常整数向量，无穷远给零，散度于是为零。对非零表还可用 (1) 或重标度直接得到
  $$
       \mathscr A\!\left(\sum_i \lambda^2 d_i
                    \delta_{\lambda y_i}\right)
                      =\lambda^3 \mathscr A(f),\qquad \lambda>0 .
  $$
