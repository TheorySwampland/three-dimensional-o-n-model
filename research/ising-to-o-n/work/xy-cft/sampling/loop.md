# 真实错位读数的三角恒等式

**局部推导，待复核。** 本页只用[实际得分与四配置估计](../comparison/step.md#记号与结论)和[相邻位移的逐格混用](../rayleigh/shift.md)。沿一条短边，每个格胞只保留一种读数。用该张表自身的得分计算逐格切换的费用。绕三角的费用在每个位置上都是二次差的散度，其一次空间矩有显式局部势。绕一整个粗格时，起点字母对一次空间矩的贡献还含两个邻接项。

## 在同一个空间上切换字典

记 $A$ 为初始表，$q$ 为基准律，$S_U$ 为其在有限位集 $U$ 的得分。取固定的 $t\ge1$ 和 $N=b^t$，允许 $t=1$。按[终端报告的记号](../rayleigh/shift.md#位移的单位)，在每个粗格 $v$ 可给定 $A$ 后独立抽若干份报告
$$
                         X_v^a\sim K_{t,z_a}(\cdot\mid\tau_{Nv}A).
$$
一条边或三角中所用的 $z_a$ 都在某个细格点的 $\delta N$ 邻域中。以下在这些边或三角上相应重取分格。不同的 $a$ 使用不同的私有数，即使位移相同也可如此。每个粗格实际只读一份，比较时允许在一处增加到两份。设 $\Lambda$ 为有限粗表，对预定位图 $\sigma\in\{a,b,c\}^{\Lambda}$ 取
$$
         G_\Lambda(\sigma)=
            E[S_U\mid X_v^{\sigma_v},\ v\in\Lambda] .
$$
$U$ 包含这些通道所用的全部细位即可，取更大的 $U$ 不改变条件期望。$G_\Lambda(\sigma)$ 给定所读字母后是确定函数，在共用真样本上求值。改变 $\sigma$ 时，条件期望使用的核和代入的数值都要换。只把另一张表的数值代入原条件概率不提供以下估计。

用 $m_v$ 记在三个字典上选一份的概率，$\mathbf a,\mathbf b,\mathbf c$ 表示相应的点质量。定义逐位仿射的多项式
$$
            F_\Lambda(m)=
                   \sum_\sigma G_\Lambda(\sigma)
                                \prod_{v\in\Lambda}m_v(\sigma_v).
$$
这是已经按每张预定表算完得分再取的平均。$D_v^u$ 表在位 $v$ 沿和为零的向量 $u$ 作导数。省略 $m$ 的位置指标时，表示所有位置用同一概率。令 $u=\mathbf b-\mathbf a$，$w=\mathbf c-\mathbf a$，置
$$
 \begin{aligned}
  \alpha_{v,\Lambda}(a,b)
     &=\int_0^1 D_v^u F_\Lambda(\mathbf a+s u)\,ds ,\\
  \beta_{vj,\Lambda}(a,b,c)
     &=\int_{\Delta^2}
         (D_v^u D_j^w-D_v^w D_j^u)
                              F_\Lambda(\mathbf a+s u+r w)\,ds\,dr .
 \end{aligned}                                                       \tag{1}
$$
积分域是 $s,r\ge0,\ s+r\le1$ 的普通平面三角形，面积 $1/2$。有 $\alpha_v(a,b)=-\alpha_v(b,a)$，$\beta_{vj}=-\beta_{jv}$。有限表上有
$$
 \boxed{\begin{aligned}
      \sum_v\alpha_{v,\Lambda}(a,b)&=G_\Lambda(b)-G_\Lambda(a),\\
      \delta\alpha_{v,\Lambda}
       :=\alpha_{v,\Lambda}(a,b)+\alpha_{v,\Lambda}(b,c)
                           +\alpha_{v,\Lambda}(c,a)
                       &=-\sum_j\beta_{vj,\Lambda},\\
      \sum_v v_i\delta\alpha_{v,\Lambda}
                       &=-\tfrac12\sum_{v,j}(v_i-j_i)\beta_{vj,\Lambda}.
 \end{aligned}}                                                       \tag{2}
$$
首式直接对 $s$ 求导。次式对 $D_v^u F\,ds+D_v^w F\,dr$ 用 Stokes 公式，外微分的 $ds\wedge dr$ 系数为 $\sum_j(D_j^u D_v^w-D_j^w D_v^u)F$。末式由反对称性。它把绝对位置权换成两处的间距。

## 指数局部极限

下文的范数指 $A$ 和相关字典共同真样本上的 $L^s$，$1<s<p$，$p$ 为[得分上盖](../comparison/step.md#记号与结论)的矩阶。常数允许依赖 $t$。若 $v+B_n\subset\Lambda\subset v+B_L$，
$$
       \|\alpha_{v,\Lambda}-\alpha_{v,v+B_n}\|_s
                           \le C(1+L)^C e^{-c n}.                  \tag{3}
$$
确实，固定全部其它位的选择后，比较 $v$ 处选 $a$ 或 $b$ 的得分，可先同时给出这两份，再分别减去原两表的得分。每次是[补读一格 (4)–(5)](../comparison/step.md#补读一格及其全空间极限)。两份报告的条件正底和所需混合图形的分隔由[相邻位移 (1)–(2)](../rayleigh/shift.md#位移的单位)给出。所得估计与其余选择无关，平均即得 (3)。同样的证明适用于在其它固定处预先指定字典的导数。因而 $\alpha_{v,v+B_n}$ 有指数局部极限 $\alpha_v$。对 $\beta_{vj}$ 也有此结论，具体为
$$
 \begin{aligned}
      \|\beta_{vj}\|_s &\le C e^{-c|j-v|_\infty},\\
      \|\beta_{vj}-\beta_{vj,v+B_n}\|_s
                              &\le C e^{-c n}\qquad(j\in v+B_n).
 \end{aligned}                                                       \tag{4}
$$
逐项取半径从 $n$ 到 $n+1$ 的差，对 $j$ 的两种指定分别使用 (3)。若 $j$ 在小盒外，则两个小盒主项相同。由此从 $n=|j-v|_\infty-1$ 起求和即证。$j=v$ 时原式为零。以后只用 (4) 的绝对可和性，没有对一个增长的字典族取样本上确界。

第二个 (2) 可送至无限格。对固定的 $v$，先保留 $|j-v|_\infty\le L/2$，余项由对 $v$ 的两次单点切换用同一 $v+B_{\lfloor L/2\rfloor}$ 逼近，费用为多项式乘指数小量。对于第一个 (2)，在整张联合字典中对某份报告 $X^d_y$ 取单点改字差 $\nabla^d_y$ 后也能送至无限格。特别地，记 $h^+$ 为单独读出整张相同位移的报告之根差，使用同一参考字母，平移不变性使它与 $a,b$ 无关，按分量有
$$
         \sum_v \nabla^d_y\alpha_v(a,b)
            =\mathbf1_{\{d=b\}} h^+(\tau_y X^b)
                     -\mathbf1_{\{d=a\}} h^+(\tau_y X^a).
                                                                    \tag{5}
$$
这里 $a,b$ 表示不同私有副本。指定一个完整字母只付其条件正底的倒数。对远离 $y$ 的有限盒边缘项，先在每一张预定表上对 $y$ 作差。$v$ 的切换没有改变 $y$ 的局部表，故[根差估计 (3)](../comparison/step.md#每张混合表的根差分)给出的两个小盒主项相抵。对 $|v-y|_\infty\le L/2$ 使用 (3)。这也说明带固定次位置幂作差时边缘误差仍趋零。给定 $A$ 后平均，再改一个初始字母，(5) 右侧相应变为两个通道的根传回之差，理由是[大盒边缘的换元](../comparison/step.md#大盒边缘的项)。

## 绕短三角和绕一整格

对每个 $d$ 置
$$
         R_i^d(a,b)=\sum_v v_i\nabla_0^d\alpha_v(a,b),
       \qquad
         B_i(a,b,c)=\tfrac12\sum_j j_i\beta_{0j}(a,b,c).
$$
由 (3)–(4) 均为指数局部读数。$\partial^d$ 表对全部字典同时作粗格平移再在 $d$ 中改原点，按全部平移求和。于是
$$
                \delta R_i^d(a,b,c)=\partial^d B_i(a,b,c).           \tag{6}
$$
这由 (2) 或其无限格次式直接得到。绝对求和还须控制距原点的尾。对 $|j-v|_\infty\le |v|_\infty/2$，以 $v+B_{\lfloor |v|_\infty/2\rfloor}$ 逼近后改字为零，余项用 (4)。其余用 (4) 的首行，按距离计数即可。故同一三角对全部 $d$ 共用一个局部势。公式也可先给定 $A$ 平均，再只在 $A$ 中改根。此时平移按 $N$ 格进行。

最后固定坐标方向 $e=e_i$，取细位移
$$
                    0=z_0,z_1,\ldots,z_m=Ne
$$
每段均满足上述条件，$m\ge3$。抽不同副本 $X^0,\ldots,X^{m-1}$，末份取 $X^m_v=X^0_{v+e}$，无需额外私有数。每次只比较邻对，均按其自身分格计算。令
$$
                 D_v=\sum_{a=0}^{m-1}\alpha_v(a,a+1).
$$
对首份和末份的联合函数求导时，以下约定 $R_i^0(0,1)$ 先按首份的编号求导，$R_i^m(m-1,m)$ 先按末份的编号求导。$\tau_{-e}$ 同时平移该边两份字典。由 (5) 有
$$
 \boxed{\begin{aligned}
                   \partial^d D_0 &=0\qquad (0\le d<m),\\
    \sum_v v_i\nabla^0_0D_v &=
            -h^+(X^0)+R_i^0(0,1)+\tau_{-e}R_i^m(m-1,m).
 \end{aligned}}                                                      \tag{7}
$$
确实首份的原点在末份编号中是 $-e$。把末边的求和换元为 $w=v+e$，位置权为 $w_i-1$。常数项由 (5) 给出 $-h^+(X^0)$，未加权的总差则望远镜为零。每个中间副本出现于两条相邻边，未加权时亦相抵。

取两端的短段均长至多 $\delta N$，设 $X^-=\tau_{-e}X^{m-1}$，位移为 $z_{m-1}-Ne$。三角 $(-,0,1)$ 可以逐格混用，且补边 $(1,-)$ 不读首份。重新编号不改变无限域的费用，故 (6) 给
$$
       \sum_v v_i\nabla^0_0D_v =
                        -h^+(X^0)+\partial^0 B_i(-,0,1).            \tag{8}
$$
对每个中间副本 $d$，若相邻两段同样满足这份短段条件，则其一次矩正好是 $\partial^d B_i(d-1,d,d+1)$，最后一处按 $X^m$ 的编号读。各个副本所得的势不同，(8) 只把两项邻接校正并为一个**单份改字**的局部势。若用它纠正全部改字方向，同一势在其它副本上还会产生差。特别是 $\partial D_0=0$ 并不由本页推出其一次空间矩也有共同局部势。也未把一整圈错位同时当成可逐格任意混合的同一张表。仍需一步才可将[错位之差](../comparison/step.md#错位时只剩支撑拆分)的局部势转成单侧的势。
