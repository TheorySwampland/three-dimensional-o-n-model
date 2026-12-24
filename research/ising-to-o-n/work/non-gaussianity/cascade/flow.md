# 对角行列式可任择每次删除的比例和点的顺序

**研究推导，待复核。** 把[部分删除的 Schur 更新](erosion.md)用于[对角行列式](../arrival/puncture.md)。在给定的有限总剂量内，每次删回线的比例及各点先后可由已经看到的历史选择，允许每处采用不同方案。用累计的剩余半径积分改权以后，终点所有对角行列式读数和带一枚磁窗标记的读数均不变。以下给出有限图等式，以及磁极点上由此得到的共同常数。

## 单点算子

沿用[有限图的记号](erosion.md#点与回线)，$N\ge2$，$\kappa=N/2$，当前平方半径 $r\ge0$。对任意实对称格点矩阵 $C$，定义
$$
  P(C;r)=\mathcal P_{J^r}\big(\operatorname{diag}(\sqrt r)\,
                                 C\,\operatorname{diag}(\sqrt r)\big),
       \qquad J^r_{ij}=J_{ij}\sqrt{r_i r_j}.
$$
$\mathcal P$ 用[加两维的行列式](../arrival/wedge.md#全阶的恒等式)，自边在单位半径时只给配分的常因子。由同一页的径向变换及逐点尺度变换，写 $L=\operatorname{diag}(m)-J,\ A=L^{-1}$，有
$$
           \widehat{P(C;\cdot)}(m)=\frac{\det(L+C)}{\det L}.
$$
帽号表示乘径向配分作变换后再除以 $\det L^{-\kappa}$。令 $\partial_i^C$ 表对 $C_{ii}$ 的偏导。取[比例删除核](erosion.md#点与回线) $K_i(u)$，$0<u\le1$。则
$$
 \boxed{\quad
       \partial_i^C P(C;r)
          =\frac{r_i}{N}Q_i P(C;r)
          =\frac{r_i}N\left(I+\frac{K_i(u)-I}{u}\right) P(C;r),
                    \qquad Q_i=K_i(1).
              \quad}                                                \tag{1}
$$
算子作用在 $r$ 上，外面的 $r_i$ 只取删除前的值。故最后一式允许 $u$ 依赖 $r$。

证明取 $i$ 以外的集合 $B$，对 $L$ 及 $L+C$ 沿本点展开行列式。乘子恰为
$$
       \frac{\det(L+C)_{B,B}}{\det L_{B,B}}
                       + A_{ii}\,\Psi(m_B)
$$
的形式，余项系数与 $m_i$ 无关。按[部分删除的变换 (1)](erosion.md#变换所有读数)，$K_i(u)$ 只给第二项乘 $1-u$。故 $K_i(u)P=(1-u)P+uQ_iP$，其中 $Q_iP$ 的乘子是第一项。将它乘 $r_i/N$，即对完整变换用 $-2\partial_{m_i}/N$，只需在 $\det L^{-\kappa}$ 上求导。因此得到第一项再乘 $A_{ii}$，正好是所需的 $\partial_i^C$。回到正半径后由连续性可允许半径为零。

还有一份对任意连续读数的恒等式。令 $B_i Y=r_i Q_iY/N$，则
$$
                 B_i^2=0,\qquad B_i B_j=B_j B_i .
$$
第一式因删完后 $r_i=0$。第二式可先对多项式增长的 $Y$ 作变换，得
$$
             \widehat{B_i Y}(m)=A_{ii}
                           \lim_{m_i\to\infty}\widehat Y(m).
$$
右侧的极限仅对 $\widehat Y$ 取，是删点图上 $Y(0,r_B)$ 对应的乘子。连续读数的证明也可在高斯变换中直接让该点方差趋零。于是 $i\ne j$ 时连续两次操作就是将 $\widehat Y$ 限制到删去两点后，乘 $A_{\{i,j\},\{i,j\}}$ 的行列式，与顺序无关。一般连续读数只需在初始半径盒上截断，因删除不增加半径。由此
$$
            P(\operatorname{diag}H;\cdot)=
                \prod_i(I+H_i B_i)1
                 =\exp\!\left(\sum_i H_i B_i\right)1 .              \tag{2}
$$
对 $0<u<1$，(1) 末项只在所列读数上给相同结果，不能当成对一般读数的相同算子。

## 可依历史的程序

从 $q(0)=r$ 起，给定要用完的非负剂量表 $H$，在有限时段 $[0,T]$ 内选非负有界可预测速率 $v_i(s)$，使得
$$
                 \int_0^T v_i(s)\,ds=H_i
                                      \quad\text{几乎必然}.
$$
每点取可预测比例 $u_i(s)\in[\epsilon,1]$，其中 $\epsilon>0$ 任意固定。可使用独立辅助随机性。具体地，以下以速率及比例已给出一个可按先后资料运行的过程为准，在有界率下可对每点从常速 Poisson 候选时刻依序接受。点 $i$ 的接受率为
$$
                        \frac{v_i(s)q_i(s-)}{N u_i(s)} .
$$
接受时根据 $K_i(u_i(s))$ 从当前半径抽取新半径。具体回线的抽取可同时保留，供决定以后的速率与比例。当前步所删回线在决定本次比例以前尚未看到。定义
$$
       h_i(s)=H_i-\int_0^s v_i(l)\,dl,\qquad
                      R(s)=\int_0^s\frac{v(l)\cdot q(l)}{N}\,dl .
$$
则对每个固定对称 $C$，
$$
               e^{R(s)}P(C+\operatorname{diag}h(s);q(s))
                        \quad(0\le s\le T)
$$
为有界鞅。确实无跳时的连续项为 $-v_i\partial_i^C P$ 与 $v_i q_iP/N$ 的和，跳跃补偿给 $v_i q_i(K_i(u_i)-I)P/(Nu_i)$，由 (1) 恰相消。全部变量留在紧盒内，且 $0\le R(s)\le H\cdot r/N$。故
$$
    \boxed{\quad
              \mathbb E[e^{R(T)}P(C;q(T))]
                        =P(C+\operatorname{diag}H;r).
               \quad}                                               \tag{3}
$$
特别可取恒定 $C=0$，得到累计剩余半径的 Feynman–Kac 表示。

对 $H\ge0$，$P(\operatorname{diag}H;r)>0$。将路径律乘 $e^{R(T)}/P(\operatorname{diag}H;r)$，仍是概率，记 $\mathbb E_*$。从 $C=zff^{\mathsf T}$ 取 $z$ 系数，得任意实窗 $f$ 的单轴方差
$$
  \mathbb E_* G_{ff}(q(T))=
         \frac{[z]P(\operatorname{diag}H+zff^{\mathsf T};r)}
                                      {P(\operatorname{diag}H;r)}.   \tag{4}
$$
从 $C=\operatorname{diag}x$ 的一阶和二阶对数导数得到
$$
 \begin{aligned}
   N\partial_{H_i}\log P(\operatorname{diag}H;r)&=\mathbb E_* q_i(T),\\
   N^2\partial_{H_i}\partial_{H_j}\log P(\operatorname{diag}H;r)
       &=\operatorname{Cov}_*(q_i(T),q_j(T))
                                 -\mathbb E_* Q_{ij}(q(T)).
 \end{aligned}                                                       \tag{5}
$$
这里 $Q_{ij}(q)=q_i q_j H_2^q(i,j)$ 是[剩余真空二荷](mark.md#给定标记的表)，用[两点主子式](../arrival/hole.md#剩余半径)即可。取系数时并不对自适应过程的选择求导。

## 连续减小本点半径的版本

还可以在每个确定的分段常值速率时段内取 $u=0$ 的极限算子。写 $\lambda_i^q$ 为拆开 $i$ 后每一根回线各计一次的平均测度。其时间 $\tau$ 只记 $i$ 以外各点，在本点补零。对光滑函数 $Y$，
$$
 \begin{aligned}
       X_iY(q)&=\lim_{u\downarrow0}\frac{K_i(u)Y(q)-Y(q)}u\\
          &=-q_i\partial_{q_i}Y(q)
                    +\int [Y(q-\tau)-Y(q)]\,d\lambda_i^q(\tau).
 \end{aligned}
$$
确实同时删至少两根的概率至多 $u^2$ 乘回线数二阶矩。回线数受本点边副本数控制，把碰到本点的边强加倍，便在任意固定半径盒上控制它的各阶矩。故可在该盒上一致取极限。$P(C;q)$ 在闭正交域内光滑，因径向配分的边数展开去掉初始幂后为幂级数，带行列式的各项只多出固定阶多项式因子，分母严格正。也可在单位球面公式中用每点总次数为偶数取得同一结论。

此时在没有回线删除的时段按
$$
                    \dot q_i=-v_i q_i^2/N
$$
演化，并以强度测度 $v_i q_i\,d\lambda_i^q/N$ 跳到 $q-\tau$。时段内常微分方程显式可解，跳率一致有界，故过程存在。由 (1) 的极限，(3)–(5) 对此程序照旧成立。确定的各个常值时段可混用这个规则和前面的正比例规则。

在变换侧，$X_i$ 的作用是 $(m_i-b_i)\partial_{m_i}$。因此
$$
 \widehat{\frac{r_i}N(I+X_i)Y}
   =\left[A_{ii}+\frac{\kappa-2}\kappa\,\partial_{m_i}
               -\frac{m_i-b_i}\kappa\,\partial_{m_i}^2\right]\widehat Y .
                                                                    \tag{6}
$$
这里先取紧支光滑 $Y$ 或 $Y$ 与一阶导数有多项式增长，用 (1) 的变换及本点平均回线数至多多项式增长换导即可。后一上界由平均边数是对应边强乘自旋内积均值、再用 $\sqrt{r_i r_j}$ 上界得到。最后用乘 $r_i$ 对应 $-2\partial_{m_i}$。式 (6) 在每个关于 $A_{ii}=1/(m_i-b_i)$ 的仿射乘子上，恰等于完整删除的 $B_i$。

## 可用的常数

取[磁极点](../arrival/puncture.md#两份多项式)的三维最近邻、$\beta_*$、W、可积二荷牛顿纪录、任意固定有限 $N\ge3$、增边 $J'$、窗 $F,H$，同样先取热力学及格距，再送 $\delta\downarrow0$。在前文取 $r=\mathbf1$，用 $tH$ 代总剂量，$t>0$ 固定。记 $T_0=\sum H_i/N$ 和 $D(q)=H\cdot(\mathbf1-q)/N$。则对以上所有程序，包括每张有限图重新选择的程序，有
$$
 \boxed{\begin{aligned}
       \mathbb E e^{R(T)-tT_0}&\longrightarrow
                \frac{1+a t}{(1+t/\kappa)^{\kappa+1}},
             \qquad a=1+1/\kappa,\\
       \mathbb E_* G_{FF}(q(T))&\longrightarrow\frac1{1+a t},\\
       \mathbb E_* D(q(T))&\longrightarrow
                       \frac{a t}{(1+t/\kappa)(1+a t)},\\
       \operatorname{Var}_* D(q(T))
              -N^{-2}\mathbb E_*[H^{\mathsf T}Q(q(T))H]
          &\longrightarrow \frac{\kappa+1}{(\kappa+t)^2}
                                      -\frac{a^2}{(1+a t)^2}.
 \end{aligned}}                                                      \tag{7}
$$
由 (3)–(5) 及[极点公式及导数](../arrival/puncture.md#两份多项式)直接得到。特别要排除该支的 W，只须在这些程序中找到一份，使末行在某个 $t>\kappa/\sqrt{\kappa+1}$ 处的上极限非正。不同的程序只保证这里的差相同，不能直接把两项分别视为与程序无关。
