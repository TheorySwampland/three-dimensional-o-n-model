# 常数三球面源的完整半球模生成元

**研究推导，待复核。** 取三维临界自由 XY 的任一伸缩不动磁聚点，完整物理空间 $\mathcal K$ 及其[物理共形表示](group.md#结论)。记 $D$ 为径向能量，$X(f)$ 为[完整球面磁迹](field.md#结论)的第一色分量。取[三球面常数源态](../hitting/hemisphere.md#结论)
$$
             \xi_T=e^{-F(T)/2}[e^{T W_+}],\qquad T\in\mathbb R .
$$
单位向量 $a\in\mathbb R^3$ 给定时间零半球 $H_a=\{n\in S^2:x(n)=a\cdot n>0\}$，记完整物理片代数 $M=\mathcal R(H_a)$。对数和相对模按[有界扰动的约定](../hitting/araki.md)读取，$K=\log\Delta_{M,\Omega}$。

## 结论

以下各个未取闭包的和都在共同域 $\mathscr D=\operatorname{Dom}D$ 读取，在此域上本质自伴。有
$$
 \boxed{\begin{aligned}
    \log\Delta_{\xi_T|\Omega}
       &=\overline{K+2\pi T X(x_+)}-F(T),\\
    \log\Delta_{M,\xi_T}
       &=\overline{K+2\pi T X(x)} .
 \end{aligned}}                                                     \tag{1}
$$
$x_+(n)=\max(x(n),0)$。第二行磁窗是有号的一次球谐。两个酉群都保持 $\mathscr D$，在它的图范数下强连续。第二行还可用
$$
          B_{a,T}=-\frac1{2\pi}\log\Delta_{M,\xi_T}
                =\overline{B_a-T X(x)},\qquad B_a=-K/(2\pi)        \tag{2}
$$
记正向快度生成元。$B_{a,T}$ 及真空转动共同保持 $\xi_T$。全文的各式用于完整物理半球，不要求物理空间由磁空间张满。

## 两个磁项的交换子相消

用[球柱生成元 (1)–(2)](../copy/cylinder.md#生成元)的 $P_i,K_i$，$K_i$ 仅指降算子。由[盘模方向](group.md#全部物理荷上的盘模量)和[半球的坐标符号](../hitting/hemisphere.md#向量的角延拓)，在有限带上
$$
             B_a=\tfrac12\sum_i a_i(P_i+K_i).
$$
这也可先取 $a=-e_0$ 使半球是立体图的单位盘，此时 $(P_0+K_0)/2$ 是盘的负向模生成元除以 $2\pi$，其余方向用转动。故 $B_a$ 和 $[B_a,D]$ 都从 $\mathscr D$ 连续到 $\mathcal K$，后者先在有限带作出。有限带在 $\mathscr D$ 中稠密。

任一实有界窗 $f$ 满足下列**型等式**，
$$
              [B_a,X(f)]=[D,X(x f)]\qquad\text{在 }\mathscr D .
                                                                    \tag{3}
$$
左边配对为 $\langle B_a\phi,X(f)\psi\rangle-\langle X(f)\phi,B_a\psi\rangle$，右边同约定。确实在单位球面，根据[径向共形速度 (8)](../copy/cylinder.md#径向共形速度)，平移加特殊共形速度的一半为
$$
          \tfrac12\{a+2(a\cdot n)n-|n|^2 a\}=x(n)n .
$$
磁标签是标量初级，局部长度倍率的一阶变化为 $x(n)$，故点场的交换子恰为 $x(n)[D,Y(M_1,n)]$。在有限带间按[磁迹公式 (1)](field.md#结论)积分，再按图范数推广，得 (3)。

取
$$
          L=B_a-TX(xf),\qquad N=D-TX(f)+c .
$$
选 $c$ 足够大，由[实磁源的共同图域](tilt.md#自伴性和正时间的图范数)，$N$ 自伴、$N\ge1$、$\operatorname{Dom}N=\mathscr D$ 且两份图范数等价。磁迹是同一角图的实乘子，其相互交换子在 $\mathscr D$ 上按型为零。由 (3)，
$$
    \boxed{\qquad [L,N]=[B_a,D],\qquad
          \|L\psi\|+\|[B_a,D]\psi\|\le C\|N\psi\|,
                              \quad\psi\in\mathscr D .
           \qquad}                                                \tag{4}
$$
这里两种交叉项分别为 $-T[B_a,X(f)]$ 和 $T[D,X(xf)]$。无需假定一次磁迹的像仍在 $\mathscr D$。选 $f=\mathbf1_{H_a}$ 处理相对模，$f=1$ 处理完整模。

## 自伴闭包与图域保持

给出适用于 (4) 的直接证明。令 $R_\epsilon=(1+\epsilon N)^{-1}$。$LR_\epsilon$ 有界，由型等式
$$
          LR_\epsilon-(LR_\epsilon)^*
                      =\epsilon R_\epsilon[N,L] R_\epsilon .
$$
这由在两槽先施 $R_\epsilon$ 再配对得到。若 $L^*\psi=\pm i\psi$，左侧在 $\psi$ 的配对绝对值为 $2\langle\psi,R_\epsilon\psi\rangle$，右侧至多 $C\|\psi\|\|\epsilon N R_\epsilon\psi\|\to0$。所以亏指标均为零。

再取有界自伴 $L_\epsilon=R_\epsilon L R_\epsilon$。它将全空间连续送进 $\mathscr D$，故其酉群在该图域内可微，并有
$$
               [N,L_\epsilon]=R_\epsilon[N,L]R_\epsilon
                                \quad\text{在 }\mathscr D .
$$
对 $e^{itL_\epsilon}\psi$ 的 $N$ 图范数平方求导，$L_\epsilon$ 作用在 $N$ 之后的项实部为零，余项由 (4) 上盖其自身乘 $2C$。因而
$$
                   \|N e^{itL_\epsilon}\psi\|
                                      \le e^{C|t|}\|N\psi\| .
$$
$L_\epsilon$ 在 $\mathscr D$ 上逐向量趋 $L$，在共同核心收敛给强预解收敛，故实时间酉强收敛。由闭算子图范数的下半连续性，原界对 $e^{it\overline L}$ 仍真。$t\to0$ 时在图中弱收敛由图范数有界及普通范数收敛得到，范数上极限至多为初值，故在图中强收敛。群律给全部时刻。

## 从有界扰动认同模生成元

写 $J=J_{M,\Omega}$，$V_l$ 为 $2\pi X(x_+)$ 按值截在 $[-l,l]$ 后乘 $T$。这些有界扰动属于 $M$。固定 $l$ 令 $\xi_l$ 为对应归一化向量，$Z_l$ 为配分。由[模角的有界扰动 (5)–(6)](../hitting/hemisphere.md#有界扰动再取极限)，在完整物理网也有
$$
                \xi_l\to\xi_T,\qquad \log Z_l\to F(T).
$$
这里 $\xi_l,\xi_T$ 都循环分离。由[有界扰动 (3)–(4)](../hitting/araki.md#换右向量)，

$$
     \log\Delta_{\xi_l|\Omega}=K+V_l-\log Z_l,\qquad
     \log\Delta_{M,\xi_l}=K+V_l-JV_lJ .
$$
第二式的符号可由相对 Tomita 图直接核对。$\xi_l|\Omega$ 的极分解反酉为 $J$，交换两向量就是逆图，故 $\log\Delta_{\Omega|\xi_l}=-J\log\Delta_{\xi_l|\Omega}J$。在右向量固定为 $\xi_l$ 时再对左端加同一扰动并归一，配分常数相消。

在时零实标量磁迹上，$J$ 将 $X(x_+)$ 换成 $X((-x)_+)$。确实在[单位盘的模共轭](inversion.md#磁层与完整模共轭)中这是物理平面反演与真实时间反演的乘积。真实时间反演保留实磁迹，立体图的单位圆反演在球上只翻转法向分量，标量的面积与场权依[球面坐标片](field.md#一张球面坐标片)恰好换成球面积元。可先在磁空间作有界局部谱投影核对，再由[连通开区的忠实压缩](lift.md#连通开区的单次压缩)识别物理提升。去掉两极及边界的条带由 $L^{p_2}$ 窗逼近，最后按乘子谱演算截幅。因此 $V_l,JV_lJ$ 在 $\mathscr D$ 上强趋于相应的两份未截幅乘子。

于是两份右端在 (4) 保证的核心上逐向量收敛，故强预解极限为 (1) 的右端。左端的收敛按[模图极限 (7)](../hitting/araki.md#改变参考态)，同一证明也适用于相对模。具体地，$X\Omega\mapsto X^*\xi_l$ 的图和 $Y\xi_l\mapsto Y^*\Omega$ 的伴随图在固定 $X\in M,Y\in M'$ 上收敛，且分别给极限两图的核心，故图投影强收敛。由其首块 $(1+\Delta)^{-1}$ 做连续函数演算，$\big(\log\Delta-i\big)^{-1}$ 的标量函数在 $\Delta=0,\infty$ 处都可补零。普通模两槽一起变化同理。故两份极限相同，证明 (1)。

特别 $\Delta_{M,\xi_T}^{it}$ 保持 $\xi_T$，球心转动也保持它，因为整份三球面源为常数。(1) 第一行给相对模群在 $M$ 上与完整模群相同的共轭作用，亦可先用有界扰动、再用强预解收敛得到。
