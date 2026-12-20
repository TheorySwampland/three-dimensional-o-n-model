# 极大单侧荷源下的多项式端场锁定

沿用[端场的 Gram 变量](gram.md)。取 $W/\log n\to\infty$，$W\le C_0 n$，$\mu=e^{6W}$，$u,v\in[-2W,-W]$，$d=0$。允许左右端投影 $c_L,c_R$ 的比值随 $n$ 指数增大或减小。以下常数可依赖 $C_0,N,\beta$。记 $P_{ab}$ 为两端分别按 $a,b\in\{0,1\}$ 选择无延伸或有延伸的对数配分。写 $\mathcal D P=P_{00}+P_{11}-P_{10}-P_{01}$。在本页中函数参数写实场强度 $t,s$，不取对数。

**定理。** 对 $M=n^{24}$，有
$$
      \boxed{\qquad |\mathcal D P(M,s)|+|\mathcal D P(t,M)|
                           \le C n^{-4}\quad (s,t\ge0). \qquad}         \tag{1}
$$
特别不必让实场强度超过 $\mu$。关键是每次越过端面进入延伸的角指数在延伸那一侧总荷为零。上界中不对复测度使用绝对连续的概率估计。

## 端面上的两种读数

先看左端，图上暂不接左延伸。令 $c=c_L$，$e$ 为 $v_L$ 在 $T,Z$ 平面外投影的单位方向。把单点自旋写作 $(z_i,U_i)$，$U_i$ 收集平面外实坐标。记
$$
 M_i=\langle z_i\rangle,\qquad N_i=\langle\bar z_i\rangle,\qquad
                      K_{ij}=\langle Y_iY_j\rangle .
$$
这里已取完整期望。给定平面外实坐标的圆周配分严格正，故 $U$ 本身有概率律。

左端原场是 $M\sqrt{1-c^2}\,e$ 和正负两荷各 $Mc/2$。允许把 $e$ 场减半，也允许把两荷同时改成 $p$，其中
$$
                    Mc/2\le p\le Mc/2+C_1 n^6 c.
$$
记 $p'=sc_R/2$。由[整体转动 (4) 和单侧转动 (6)](../infrared/null.md#单侧转动)，
$$
   M_i=2p K(i,L)+2p'K(i,R),\qquad
             pp'K(L,R)\le C D/\mu^2 .
$$
$K(i,L)$ 和 $K(L,R)$ 都对集合变量求和。又若 $e$ 场大小为 $a$，则 $e,Y$ 整体转动给
$$
   a K(i,L)=\langle e\cdot U_i\rangle+
                  \frac{s c c_R}{\sqrt{1-c^2}}K(i,R).
$$
这里用 $v_R\cdot e=-c c_R/\sqrt{1-c^2}$。因为 $a\ge M/3$、$K$ 逐项非负和 $|e\cdot U_i|\le1$，有
$$
 0\le M_i\le C c\quad(i\in L),\qquad
     c\sum_{i\in L}N_i\le C S c^2+C D W/M .                           \tag{2}
$$
第一式使用 $p'K(i,R)\le C D/(p\mu^2)=o(c)$。第二式用[中段总次数 (7)](../infrared/null.md#中段的荷数总量)和 $N_i-M_i=2\mu K(i,B)\ge0$。这里及下文的估计对右端 $s=0$ 也成立。

## 一强一弱的补荷

置 $r=n^{-6}$，固定 $C_1\ge 1+\beta$。在左端每点增加正荷 $C_1 r/c$、负荷 $C_1 c/r$，用 $Z^\sharp$ 表示结果，未增加时的配分记为 $Z$。有
$$
             1\le Z^\sharp/Z\le \exp(C n^{-4}) .                     \tag{3}
$$
先同时增加 $C_1 c/r$，(2) 给对数增量至多
$C(S c^2+D W/M)/r$。再把正荷增加到指定值。由[同号二阶符号](charge.md#全图的二阶符号)，所有 $M_i$ 只能减小，故第二次增量至多 $C S r$。系数展开非负给下界。两步都允许 $e$ 场减半。

在原模型和补荷模型中，令 $H=\sum_{i\in L}(1-e\cdot U_i)$。则
$$
                   \Pr[H>n^{-12}]\le e^{-c_2 n^{12}}                \tag{4}
$$
对充分大的 $n$ 成立。将 $e$ 场减半比较指数矩 $\mathbb E e^{aH/2}$。补荷前后至多用 (3) 的因子。去掉中段荷的上下比较损失至多 $\exp(C D W^2)$，由[中段增压 (7)](../infrared/null.md#中段的荷数总量)适用于两种场强。对余下的实图，去掉与左端相接的全部边，只损失 $e^{C S}$。此时左端单点积分可独立计算，$e^{a/2}$ 乘以减半后与减半前之比至多 $C M^{(N-1)/2}e^{Mc}$，由下界只积半径 $M^{-1/2}$ 的球冠即可。故指数矩的对数至多 $C(D W^2+S\log M)$。Markov 不等式给 (4)。

## 补回自由延伸

在延伸一侧先给定各点平面外坐标。延伸内部只有平面角差，故展开跨端面各边
$$
            \exp\left\{\tfrac\beta2(z_i\bar z_j+\bar z_i z_j)\right\},
                       \quad i\in L,\quad j\ \text{在延伸内}
$$
时只保留两种箭头总数相等的表。相对于延伸的无跨边角配分，每张表额外的延伸角矩在 $[0,1]$，因为 Fourier 系数非负且真实角律为概率。主图一侧固定全部 $U$ 后，各表的插入积分非负。竖边是匹配，表的每项次数及阶乘都可在 (3) 的补荷展开里逐点找到。两种补荷系数的乘积为 $C_1^2$，故可逐项上界所有表，保留零表则给下界。

令 $W_e$ 是延伸的实配分，包括把所有跨面边的主图一侧自旋固定成 $e$ 的作用。平面外跨面指数与此固定值之差绝对值至多
$$
               \beta\sum_{i\in L}|U_i-e|\le\beta\sqrt{2 S H}.
$$
若 $Z_{\rm ext}$ 是接回延伸的配分，刚才的比较给
$$
   \mathbb E e^{-\beta\sqrt{2 S H}}
          \le \frac{Z_{\rm ext}}{Z W_e}
          \le \frac{Z^\sharp}{Z}\,\mathbb E^\sharp e^{\beta\sqrt{2 S H}} .
$$
两端由 (3)、(4) 及 $H\le2S$ 得到对数误差 $O(n^{-4})$。$W_e$ 与另一端的选择无关，故在四图交替中相消。对右端交换角色即得 (1)。

## 两端只留负荷的读数

对 $\xi,\eta\ge0$ 定义 $F_{ab}(\xi,\eta)$ 为同一张图取下列指数后的对数配分，
$$
      \sum_{\rm 边}\beta\,s_i\cdot s_j
        +\sum_{i\in B} z_i
        +\frac{\xi}{2}\sum_{i\in L}\bar z_i
        +\frac{\eta}{2}\sum_{i\in R}\bar z_i .
$$
两端均只留一种符号。设 $\epsilon=n^{-8}$，$W=n^{4/5}$，$\xi,\eta$ 独立，在对数区间 $\log\epsilon+[4W,5W]$ 上均匀。则
$$
        \boxed{\quad \mathbb E|\mathcal D F(\xi,\eta)|
           \le C n^{-4}+ C D n^{-3/5}\log^3(2n) .\quad}                \tag{5}
$$
事实上先在 $[\epsilon,M]^2$ 对[径向混合导数 (2)](gram.md#主估计)积分，另外三角用 (1)，得 $\mathbb E|\mathcal D P(\epsilon,\epsilon)|$ 的同一上界。取 $\xi=\epsilon\mu c_L$，$\eta=\epsilon\mu c_R$，则 $P_{ab}(\epsilon,\epsilon)$ 与 $F_{ab}(\xi,\eta)$ 的差至多 $2S\epsilon$。因为给后一个模型在左、右各增加一根正交实轴 $X_1,X_2$ 上强度为 $\epsilon$ 的场，三种源向量的双线性 Gram 矩阵就完全相同。而这两个实轴在正的平面外记录中读出有界函数。此处大参数不会放大误差。

在 $W=n^{4/5}$ 的选取下 (5) 的右侧为 $o(D)$ 对各边同阶的柱成立。更一般地，$W\le C_0n$ 且 $W/\log n\to\infty$ 时，第二项可换成 $CS\log^3(2n)/W^2$。尤其取 $W=c_0 n$，任意固定 $c_0>0$，对数四图差在这种抽样下至多为 $O(\log^3 n)$ 的一阶绝对矩。

剩余问题是从两端只有负荷的 $F$ 回到零荷。写
$$
 \begin{aligned}
 J_{ab}(\xi,\eta)&= F_{ab}(\xi,0)+F_{ab}(0,\eta)
                       -F_{ab}(\xi,\eta)-F_{ab}(0,0),\\
 A_{ab}(\xi)&=F_{ab}(\xi,0)-F_{ab}(0,0),\qquad
 B_{ab}(\eta)=F_{ab}(0,\eta)-F_{ab}(0,0).
 \end{aligned}
$$
由[同号负相关](charge.md) $J_{ab}$ 非负、分别不减，且
$$
 \mathcal D F(0,0)=\mathcal D F(\xi,\eta)
                    +\mathcal D\big[J(\xi,\eta)-A(\xi)-B(\eta)\big].
$$
左侧就是原自由柱交比。只有第一项已用 (5) 消去。直接对 $A,B$ 分别用中段压强上界仍会留下大项，单靠 $J$ 的符号也不能去掉四图交替。
