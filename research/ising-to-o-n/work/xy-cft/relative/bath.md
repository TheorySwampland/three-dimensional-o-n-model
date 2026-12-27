# 外环热浴的实际扩散时间

**R48，固定共形聚点上的推导，待复核。** 接[四个内锥和外环 Wf70](../weakform/sector.md)，用[真实完整报告环 R28](matched.md)和[光滑换表的得分](../rayleigh/switch.md)。若有线性漂移，外环的真实分块热浴必须保留一个特定的四次信号，直至盒宽与块宽之比的平方除以一个对数。这里只用实际平均分隔。对同一份报告计算热浴作用，未把给定内盒后的律改为自由边界。

## 试验

固定无穷远的一枚实维三标量初级，采用 Wf70 的 $q,S_j,S=B_N,V=B_{10N},O=V\setminus S$、四次密度 $f$、实际得分 $F=F_V$。对 $A\subset V$ 写
$$
             P_A G=E_q[G\mid X_{V\setminus A}] .
$$
按[该页 (1)](../weakform/sector.md#五块的密度)，
$$
         P_O f=P_{S_j}f=0,\qquad
             3E_q[fF]=JH+O(e^{-cN}) .                              \tag{1}
$$
$f$ 的每个固定有限阶范数和 $F$ 的某个 $s>1$ 阶范数均有多项式界。$S_j$ 指四个依次取半区的内锥。任何半径 $N/20$ 的小立方盒必漏掉至少一个 $S_j$，只要它的中心在 $O$。这是因为碰齐四锥迫使三个坐标方向都过零。

取整数 $r$，$\log N\le r\le c_0 N$，$c_0$ 充分小。将 $O$ 分块如下。

* $V\setminus B_{8N}$ 整体作一块，单独一色。
* 其余用边长 $r$ 的整齐网格，相交后去掉空集。网格坐标逐轴模 $20$ 着色，同色不同块有大于 $16r$ 的间隙。

记每色整组为 $A_a$，色数 $b$ 固定，允许空色。取算子
$$
                    D=\frac1b\sum_{a=1}^b P_{A_a}.
$$
这是每次均匀选一色，给定不动的全部位置，**按真实联合律**重抽这一色。$D$ 在 $L^2(q)$ 自伴，$0\le D\le1$，不变空间恰为 $P_O$ 的像。确实达到特征值一必须在每个正交投影的像中，由全支撑即只读 $S$。

有 $c,C>0$，对任一整数 $t\ge1$，
$$
  \boxed{\quad
       |E_q[f(1-D^t)F]|
           \le C(1+N+t)^C\left(e^{-cr}
                    +\exp\{-c N^2/(r^2 t)\}\right).
       \quad}                                                       \tag{2}
$$
下面的平方根换元与反射只用于保住平方时间。若逐项展开多项式再用总变差，会多付次数的指数。

因此只要 $JH\ne0$，取 $r=A\lceil\log N\rceil$ 和
$t=\lfloor c_1 N^2/(\log N)^3\rfloor$，其中 $A$ 充分大，再取 $c_1>0$ 充分小，就有
$$
          E_q[(D^t f) F] \longrightarrow JH/3 .
$$
更一般，在 $\log N\ll r\ll N/\sqrt{\log N}$ 时，可取
$t=\lfloor c_2(N/r)^2/\log N\rfloor$，$c_2>0$ 充分小。这里 $\ll$ 表左边与右边之比趋零。

## 一色的局部近似

对普通块 $B$ 取以本块一点为心、半径 $4r$ 的邻域 $V_B$。外层大块的邻域取该块及向内宽 $4r$ 的领口。令 $k_B$ 是仅给 $X_{V_B\setminus B}$ 后 $X_B$ 的条件律。由[完整环条件总变差](matched.md#结果)，给任意 $V_B\setminus B\subset C'\subset V\setminus B$ 有
$$
 E_q\,d_{\rm TV}\big(q(X_B\in\cdot\mid X_{C'}),k_B\big)
                                      \le C N^C e^{-cr}.           \tag{3}
$$
普通块在 $2r$ 到 $4r$ 间用完整环，外层大块只须交换内外。给定环后两端分别增加记录的说明见[一个切口](../multiplication/slice.md#一个切口)。同一色中各邻域互离。按任一次序增读，用条件核乘积的望远镜即可将整组条件律换成 $\prod_{B\subset A_a} k_B$，仍得 (3) 的指数界。这一近似下的单步不是实际热浴。

还有一个局部增量。存在 $1<u<s$，使
$$
              (1-D)F=\sum_B H_B+E,\qquad
     \|E\|_u\le C N^C e^{-cr},\qquad
     \sum_B\|H_B\|_u\le C N^C,\qquad H_B=H_B(X_{V_B}).                \tag{4}
$$
先看一色。给定该色以外后，按任一次序逐块恢复到全表，用条件均值差展开 $F-P_{A_a}F$。当前块两次预测都给定 $V_B\setminus B$，差别为是否增读 $B$。用[切口分解 (2)](../multiplication/slice.md#一个切口)在本块的缓冲内将 $F$ 写成本地项加远项，另有略低矩指数误差。
例如普通块用半径 $[2r,3r]$ 分开，本地项只读到 $3r$，远项从 $2r$ 开始。远项的两次预测差由 $[r,2r]$ 中的较小完整环压到指数小。对本地项用 $[3r,4r]$ 中的完整环去掉邻域以外的已读记录，亦只付略降矩的指数误差。大块用向内距离代替半径。对所有项求和得 (4)。

## 条件概率的平方根

把 $G$ 等距送入全部配置的计数二阶空间，像为 $\widehat G\Omega$，其中 $\widehat G$ 是对角乘法，$\Omega(x)=\sqrt{q(x)}$。在这空间里，$P_{A_a}$ 成为正交投影 $\mathsf P_a$，在每个给定外部的纤维上投到相应条件概率的平方根。对每块用 $k_B$ 的平方根类似定义 $\mathsf Q_B$，它只在 $V_B$ 内作用。令
$$
    \mathsf Q_a=\prod_{B\subset A_a}\mathsf Q_B,\qquad
       \mathsf D=b^{-1}\sum_a\mathsf P_a,\qquad
       \mathsf D_0=b^{-1}\sum_a\mathsf Q_a .
$$
同色的积是正交投影。由 (3)，
$$
 \begin{split}
   &\|(1-\mathsf Q_B)\Omega\|_2\le C N^C e^{-cr},\\
   &\|(\mathsf P_a-\mathsf Q_a)\widehat G\Omega\|_2
                              \le C N^C e^{-cr}\|G\|_\infty .
 \end{split}                                                        \tag{5}
$$
事实上两个单位向量的投影差至多是向量距离的两倍，而两个概率的平方根距离平方不超过总变差的两倍。对给定外部的每个纤维用此界，再乘该外部的概率求和。第一式用真实单块投影固定 $\Omega$。

因为 $D$ 是真正的条件期望平均，$\|D^iG\|_\infty\le\|G\|_\infty$。把 $\mathsf D_0$ 的二阶收缩放在左侧，作望远镜即得
$$
       \|(\mathsf D^i-\mathsf D_0^i)\widehat G\Omega\|_2
                       \le C i N^C e^{-cr}\|G\|_\infty .             \tag{6}
$$
未假定两个算子在全部向量上的差很小，也未把 $\mathsf D_0$ 解释为对 $q$ 保测的转移。

## 有限次多项式的传播

写 $T_m(\cos\theta)=\cos(m\theta)$。对只读一块邻域 $V_B$ 的有界 $G$，若 $0\le m\le c_3 N/r$，$c_3>0$ 足够小，则
$$
  \left|\left\langle f\Omega,\,
       T_m(2\mathsf D_0-1)\widehat G\Omega\right\rangle\right|
                           \le C N^C e^{-cr}\|G\|_\infty .          \tag{7}
$$
取附加的颜色空间 $\mathbb R^b$，$e=b^{-1/2}(1,\dots,1)$，$V_0 v=v\otimes e$。置
$$
    A=2V_0V_0^*-1,\qquad B_0=\bigoplus_a(2\mathsf Q_a-1),
                         \qquad U=B_0 A .
$$
两因子都是正交反射，$V_0^*B_0V_0=2\mathsf D_0-1$。有
$$
                     V_0^*U^m V_0=T_m(2\mathsf D_0-1).
$$
事实上 $U+U^{-1}=B_0A+AB_0$，在 $V_0$ 的像上恰对应 $2(2\mathsf D_0-1)$。由此直接得到二阶递推，零次和一次也相符。

为控制 $U^m$，从 $C_0=V_B$ 起递推。第 $j$ 步只保留邻域碰到 $C_{j-1}$ 的块，用它们的邻域并上 $C_{j-1}$ 得 $C_j$。每色的积只乘这些保留的块投影，空积为一。用此积替换 $\mathsf Q_a$ 得 $U_j$，仍为正交算子，除颜色外只作用于 $C_j$。令
$$
           v_j=U_j\cdots U_1 V_0\widehat G\Omega .
$$
则 $\|(U-U_j)v_{j-1}\|_2\le C N^C e^{-cr}\|G\|_\infty$。确实按一色看，所有被略去的 $\mathsf Q_B$ 均支在 $C_{j-1}$ 外，故与前面整段、初始乘子及颜色投影交换。它们之积减去一可先作用在 $\Omega$ 上，按 (5) 逐块求和即可。这一步只穿过已经局域化的前段，未要求整色反射是各块反射的乘积。由正交性
$$
       \|U^m V_0\widehat G\Omega-v_m\|_2
                        \le C m N^C e^{-cr}\|G\|_\infty .           \tag{8}
$$

最后 $V_0^* v_m=W\Omega$，$W$ 是支在 $C_m$ 上的算子，范数至多 $\|G\|_\infty$。普通邻域一步至多增加 $8r$。若从未碰到外层大块，取 $c_0,c_3$ 足够小，$C_m$ 可用半径 $N/100$ 的小盒覆盖，中心在 $O$。若碰到了，则 $C_m\subset V\setminus B_{7N}$。

$W$ 未必是对角乘子，还需一次分隔。取 $C$ 为上述小盒，或为 $V\setminus B_{7N}$。略扩大到 $C^+$，分别取半径 $N/20$ 的同心盒或 $V\setminus B_{6N}$。在 $\Omega$ 中将 $C$ 内的条件律换成只给 $C^+\setminus C$ 的核，得向量 $\Omega'$。按 (3) 的同一证明，
$\|\Omega'-\Omega\|_2\le C N^C e^{-cN}$。记外部为 $u_0$，内部为 $x$，该核为 $k(x\mid u_0)$。可定义只读 $C^+$ 的乘子
$$
      G_*(x,u_0)=
         \frac{\big(W\sqrt{k(\cdot\mid u_0)}\big)(x)}
                       {\sqrt{k(x\mid u_0)}} .
$$
它满足 $W\Omega'=\widehat G_*\Omega'$，在真实律下的二阶范数也至多 $\|G\|_\infty$，因为真实律在 $C^+$ 上未改动。这里不使用该乘子的逐点上界。

因 $C^+$ 漏掉一整个 $S_j$，(1) 给 $E[fG_*]=0$。比较
$\langle f\Omega,W\Omega\rangle$ 与这一期望时，先以算子范数将 $W\Omega$ 换为 $W\Omega'$。再将 $f$ 按模截到 $e^{\epsilon N}$，两份内积中舍掉部分均按真实二阶 Cauchy，以 $f$ 的四阶矩支付指数小量。对截后部分用
$$
 \big|\langle f_{\rm cut}\Omega,\widehat G_*(\Omega'-\Omega)\rangle\big|
       \le e^{\epsilon N}\|G_*\|_{L^2(q)}\|\Omega'-\Omega\|_2 .
$$
取 $\epsilon$ 足够小，结合 (8) 即得 (7)。

## 从有限传播回到真实迭代

令 $Z_i$ 为 $2i$ 步独立公平正负一之和的一半。对 $x\in[0,1]$，
$$
              x^i=E\,T_{|Z_i|}(2x-1),
           \qquad \Pr(|Z_i|>m)\le2e^{-m^2/i}\quad(i>0).
$$
第一式即 $2x-1=\cos\theta$ 后的余弦平均。因 $\mathsf D_0$ 谱在 $[0,1]$，对 $0\le i<t$ 用 (7) 至次数 $\lfloor c_3 N/r\rfloor$，其余用二阶收缩，再用 (6) 得
$$
     |E[fD^iG]|\le C(1+N+t)^C\|G\|_\infty
                  (e^{-cr}+e^{-c N^2/(r^2 t)}).
$$
对 $i=0$ 直接用 $P_{S_j} f=0$ 亦可。

将 $(1-D^t)F=\sum_{i<t}D^i(1-D)F$ 与 (4) 合用。对每个 $H_B$ 按模截到
$\exp(\epsilon\min\{r,N^2/(r^2t)\})$，截后使用上式，$\epsilon$ 充分小。对截尾及 (4) 中的误差用 $D^i f$ 的任意固定高矩，从而只需 $H_B$ 略低于 $u$ 的矩。各项取和后即为 (2)。

## 低频的量词

在 $JH\ne0$ 且上述 $t$ 的情形，存在固定 $A_1,C_1$ 使所有充分大 $N$ 都有
$$
   \left\|\mathbf1_{\{0<1-D\le A_1(\log N)/t\}} f\right\|_2
                            \ge N^{-C_1}.                           \tag{9}
$$
确实，非零配对和 $F$ 的 $s$ 阶界先给 $\|D^t f\|_{s/(s-1)}$ 的负幂下界。与 $D^t f$ 在略高阶的多项式界内插得到二阶下界。特征值一由 $P_O f=0$ 排除，$1-D$ 在所列上端以上的部分作用 $t$ 次后至多付 $N^{-A_1}\|f\|_2$，故可去掉。

这还给给定 $X_S$ 后的一份谱检验。$D$ 逐个 $X_S$ 作用，(9) 的投影同样逐个纤维取得。若 $E$ 表纤维上有该区间非零谱的内盒记录，投影范数平方不超过 $E_q[\mathbf1_E f^2]$。由四阶上盖知 $q(E)\ge N^{-C_2}$，某个固定 $C_2$。取 $r\asymp\log N$ 时，区间上端为 $O(N^{-2}(\log N)^4)$。因此若沿某列只有小于任意负幂概率的记录容许此慢谱，就能消去漂移。直接只对 $f$ 验证 (9) 的否定也够。尚未给出 XY 的反向谱估计。R28 的指数分隔在 (3)–(8) 中有用，它并未断言给定内盒后的整个未读外环快速混合。
