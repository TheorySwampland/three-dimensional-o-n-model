# 任意磁聚点上的有限割线和四角模群误差

**研究推导，待复核。** 沿用[有限脉冲的两种直径](sandwich.md)与[物理模谱尾](spectrum.md)，针对三维自由 XY 在 $\beta_\chi$ 的任意方差单位磁聚点 $P$ 及同一实现列的任一自由超滤。以下常数共同适用于这些选择。引入[连续的有限臂下界](../screening/gap.md#给所有短臂共用的连续下界)
$$
 \begin{aligned}
   \gamma&=\log_2(7/6),\qquad q_w(P)=e_P(w)/w,\qquad z(P)=Z_P(2),\\
   B(P)&=\sup_{j\ge1}2^{-j\gamma}\min\{1,[q_{2^{-j}}(P)-z(P)]_+\},
      \qquad D_I(P)=\int_I B(S_{\log(a/2)}P)\,da .
 \end{aligned}
$$
$S$ 是改变格距单位的作用，$I=[a_0,a_1]\Subset(0,\infty)$，$a_0<a_1$。$D_I$ 是场律上的连续有界函数。在这些估计中不使用直臂的初斜率有有限统一上界。

## 结论

用[角区 (1)](sandwich.md#同一份有限步图)上任意一对固定的左、右改动 $l,r$。它们的横向范围在 $m_0\le|s|\le M_0$，剖面在紧区间上 Lipschitz，位于 $1$ 与 $1+s^2$ 之间。写
$$
     U_{ij}(a,t)=\Delta_{\mathcal A_a(f_{ij}),\Omega}^{it},\qquad
                  i=0,l,\quad j=0,r,
$$
零侧仍为 $1+s^2$。以 $\xi=A\Omega,\ \zeta=C\Omega$ 作探针，先取 $A,C$ 为收缩，支在[夹逼后的两只共同小开盒](sandwich.md#从外面比较)内，分别在共同内侧和外侧；取盒足够小，使两支撑都可有严格余量地平移到两侧。假设
$$
                  \|H^{12}\xi\|+\|H^{12}\zeta\|\le L
$$
其中 $H$ 为物理能量。任意小开盒内收缩的固定光滑时间涂抹均可选择。令
$$
         F(a,t)=\langle\xi,
             [U_{l0}(a,t)U_{lr}(a,t)^*
                         -U_{00}(a,t)U_{0r}(a,t)^*]\zeta\rangle .
$$
交换 $l,r$ 也作同样定义。对每个 $T>0$，
$$
   \boxed{\quad
        \int_I\int_{-T}^{T}|F(a,t)|^2\,dt\,da
                 \le C\, D_I(P)^{1/2}.
      \quad}                                                        \tag{1}
$$
还得到包含模能量的两种弱估计，
$$
   \boxed{\quad
        \int_I \sup_{|t|\le T}|F(a,t)|^3\,da
              +\int_I|\partial_t F(a,0)|^5\,da
                          \le C\, D_I(P)^{1/2} .
         \quad}                                                     \tag{2}
$$
这里 $\partial_t F(a,0)$ 正是四份对数模算子的有号矩阵元乘 $i$，签号依次 $l0,lr,00,0r$ 为 $+,-,-,+$。常数只依赖 $I,T,L$、两盒几何、改动的固定角范围和 Lipschitz 上界。无需指定来自不同聚点的物理向量的共同嵌入，也不要求探针随 $P$ 连续。左右探针在每份网内先固定，不随 $a$ 改变。

## 先在有限词上截取两翼

取 $w=2^{-j}$ 充分小，$\epsilon=w^{2/3}$，步长 $h=Rw/4$，$R=a/2$。用[有限脉冲](sandwich.md#同一份有限步图)的同一份图、同一 $n$ 及所有四份投影。记 $\widetilde U_{ij}$ 为对应 $\mathcal B_a(f_{ij})$ 的模酉，$\widetilde F$ 是替换四份酉后的矩阵元。沿初盘圆周去缝并用[图上的切开法](../armmotion/tube.md#由边界确定的开区)，四份代数恰为同一盘分别加左翼、右翼、两翼和都不加的结果。两翼分别在实际同向 $n$ 步的左右臂中。因而给定盘的两翼条件信息至多为 $d(X^n,X^n)$。此处只使用严格速度和有限图，不需先趋于任何匀速臂。

记 $P_R=S_{\log R}P$。由[有限拼接 (2)](../screening/repeat.md#不等长的拼接及全尺度求和)、[有限步严格差额 (4)](../screening/gap.md#同一份网的末端试验)，
$$
 \begin{aligned}
   d(X^n,X^n)
       &\le nh(s_X+s_Y)\\
       &\le C_{M_0}\big( [q_w(P_R)-z(P_R)]_+
                              +w^\gamma+w/\epsilon+\sqrt\epsilon\big).
 \end{aligned}
$$
$nh/R$ 有共同上界。这里 $s_X,s_Y$ 为两种同向词的每单位时长极限费用。按[四模群估计 (3)](../fixed/matrix.md#定义与结论)，以[物理共同有限输出](physical.md#开区中的共同有限输出)接入，取两种次序之一，再用 $\int_{-T}^T|\widetilde F|^2\le 8T$，得到
$$
       \int_{-T}^T |\widetilde F(a,t)|^2\,dt
                 \le C_{M_0,T}\big(w^\gamma+w^{-\gamma}B(P_R)\big).
                                                                    \tag{3}
$$
具体地，核 $\pi/(2\sinh^2(\pi t))$ 在此区间有正下界，右侧的大差额只须取至一，故可直接用 $B$。交换左右相同。没有用 $B$ 控制可能无界的 $q_{0+}$。

## 半径积分上的极限费用

由[两向夹逼 (2)](sandwich.md#同一份有限步图)，每一份 $\mathcal B_a(f_{ij})$ 夹在直径 $a-\theta$ 的理想角区和经微小平移的直径 $a+\theta$ 的角区之间，$\theta=C_0(w+\epsilon)$。$\mathcal A_a(f_{ij})$ 随 $a$ 递增。按[模预解式的望远镜 (5)](spectrum.md#半径夹逼下的酉群)，每个 $i,j$ 都有
$$
       \int_I\sup_{|t|\le T}
           \|(\widetilde U_{ij}^*-U_{ij}^*)\xi\|^2\,da
                                   \le C(w+\epsilon)^{1/2}.
$$
$\zeta$ 同理。两份酉群的乘积在矩阵元中一份移到左端，另一份留在右端，因此全程没有对依赖 $a$ 的模变换后向量使用望远镜。结合 (3) 得
$$
         \int_I\int_{-T}^T |F(a,t)|^2\,dt\,da
                \le C\big(w^\gamma+w^{-\gamma}D_I(P)\big),           \tag{4}
$$
因为 $(w+\epsilon)^{1/2}=O(w^{1/3})$，$\gamma<1/3$。即使中间图随参数的可测性未经检验，也可逐个 $a$ 用 (3) 和[可测上盖](spectrum.md#半径夹逼下的酉群)再积分。理想角区的模酉本身可测，由递增代数的预解式和有界连续演算即可。

对 $D_I(P)$ 充分小而正，取 $w^\gamma$ 与 $D_I(P)^{1/2}$ 同阶的二进值，得 (1)。为零时送 $w\downarrow0$，其余情形增加常数。特别 (4) 在 $P$ 不变时还能直接用一根指定的有限割线的正超额，替换 $w^{-\gamma}D_I(P)$ 为
$$
       \int_I\min\{1,[q_w(P_R)-z(P_R)]_+\}\,da .
$$

由[模谱上界 (3)](spectrum.md#有限阶能量给任意指定的幂次)在 $m=12$ 时的幂次三，左右端向量对四个对数模算子有统一二阶作用范数。故 $F$ 对 $t$ 的一、二阶导数一致有界，写成 $\langle U_{l0}^*\xi,U_{lr}^*\zeta\rangle$ 等来微分。每个固定 $a$ 上，若 $\sup|F|=b$，则在长至少 $c b$ 的一段有 $|F|\ge b/2$。若 $|\partial_t F(0)|=p$，由 $F(0)=0$ 和二阶余项，$0\le t\le c p$ 有 $|F(t)|\ge pt/2$。常数可依赖 $T$。分别积分给出 (2)。

## 跨场的使用

若 $P_j$ 是任意一列磁聚点，$D_I(P_j)\to0$，则即使每个 $j$ 重选其实现列、超滤及平滑物理收缩，(1)、(2) 的左端仍一致趋零。若一列原格晚期时刻 $t_j\to\infty$ 满足
$$
        \int_{\log(a_0/2)}^{\log(a_1/2)}
                                 B_*(t_j+s)\,ds\longrightarrow0 ,
$$
则任一对应的场聚点 $P$ 有 $D_I(P)=0$，这里 $B_*$ 是[同列连续下界 (5)](../screening/gap.md#给所有短臂共用的连续下界)。因此在该聚点的任意实现中，内外稠密的时间平滑测试给区间内几乎处处四角模等式，按[从下方逼近直径](../armmotion/end.md#从稠密半径到任意角区)可取到区间内除左端外每个直径。这个推论不预设任何模酉在不同物理网之间直接强收敛。
