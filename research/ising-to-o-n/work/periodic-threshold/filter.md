# 随机梯度场路径上的响应

取三维最近邻单位球面，固定 $N\ge3$，偶周期立方体 $\Lambda_L$，$V=L^3$。起点为逆温度 $\alpha$ 的零场图，记 $\chi_L$ 为其点积磁化率。允许 $\alpha=\alpha_L$ 随 $L$ 变动，限制在某个固定正紧区间 $I$ 内。独立取各有向边坐标的标准布朗运动，边取三个正方向，置
$$
 Y_t=t\nabla s+W_t,\qquad
 \nu_t=\nu_{L,\alpha+t,\nabla^* Y_t},\qquad
 \kappa_t=\|\operatorname{Cov}_{\nu_t}(\nabla s)\|_{\rm op}.
$$
$\nu_t$ 是给定 $0\le u\le t$ 的全部记录后的自旋律，见[五次恢复式](recovery.md#梯度高斯记录与后验磁化率)。用 $\langle\ \rangle_t$ 表示在 $\nu_t$ 下求平均，其它概率与期望取自旋和记录的联合律。这里 $\kappa_t$ 可用依赖记录的单位边函数测试。$\kappa_0\le 1/\alpha$ 由[周期高斯支配](../continuity/endpoint.md#周期盒的穿越)得到。

## 结论

1. 取 $0<T\le1$、$b\ge0$。若
   $$
                  e^b\le c\,T^5\chi_L ,
   $$
   则
   $$
       \boxed{\qquad
       \Pr\left\{\int_0^T\kappa_t\,dt\ge b\right\}
                  \ge c'\frac{e^{-b}}{1+b}.
       \qquad}                                                       \tag{1}
   $$
   特别在任意固定 $\chi=\infty$ 的温度，可取 $T=L^{-a}$，$0<a<1/5$，每个固定 $b$ 均有一致正的概率下界。全部梯度场可以同时限制到下文的弱场范围。
2. 另设
   $$
                   c_0 L/\log L\le\chi_L\le C_0 L^2
                      \quad\text{或}\quad \chi_L=L^{1/2}.            \tag{2}
   $$
   则对 $T=L^{-1/40}$，有
   $$
   \boxed{\qquad
      \Pr\left\{\sup_{0\le t\le T}\kappa_t\ge L^{1/15}
                  \quad\text{或}\quad
                  \int_0^T\kappa_t\,dt\ge\tfrac1{48}\log L\right\}
                         \longrightarrow1 .
   \qquad}                                                          \tag{3}
   $$
   因而以趋于一的概率，$\sup_{t\le T}\kappa_t\ge L^{1/40}\log L/48$。指数未优化。第二种磁化率条件可在趋向 $\beta_*$ 的一列起点无条件实现，见末节。固定温度未假定 (2) 时只主张第一项。
3. 当 $T=L^{-a}$，固定 $a>0$，对任意 $p>0$ 可取 $C_{a,p}<\infty$，使
   $$
    \|\nabla^* Y_t\|_\infty+\|Y_t\|_\infty
            \le C_{a,p}\sqrt{t\log(e/t)}\qquad(0<t\le T)             \tag{4}
   $$
   同时成立的概率至少为 $1-L^{-p}$。范数取实坐标的最大值。场的空间和恒为零。故 (3) 中可同时要求 (4)，(1) 右侧减去 $L^{-p}$ 后亦可。若 $\beta_*<\beta_{\rm ord}$，(3) 的逆温度可全部限制在严格低于 $\beta_{\rm ord}$ 的同一正紧区间。

## 滤波恒等式

记 $\mathcal F_t=\sigma(Y_u:0\le u\le t)$，$G=\nabla s$。设
$$
                   B_t=Y_t-\int_0^t\langle G\rangle_u\,du .
$$
在记录的过滤下 $B$ 是连续鞅，括号矩阵为 $t I$。事实上条件于 $\mathcal F_s$ 后，$Y_t-Y_s$ 的均值为 $(t-s)\langle G\rangle_s$，而积分增量的条件均值相同。括号不受有界变差部分影响。对任意固定的有界自旋读数 $F$，
$$
  d\langle F\rangle_t=\operatorname{Cov}_t(F,G)\cdot dB_t .            \tag{5}
$$
这是条件期望鞅。对应的光滑函数是初态权乘
$\exp(Y_t\cdot G-t|G|^2/2)$ 后的归一化平均，对 $Y_t$ 的梯度为所列协方差。Itô 公式及鞅性给出 (5)。因此若 $q_t=\operatorname{Var}_t F$，
$$
 \begin{aligned}
 dq_t&=\operatorname{Cov}_t((F-\langle F\rangle_t)^2,G)\cdot dB_t
                        -r_t\,dt,\\
 r_t&=|\operatorname{Cov}_t(F,G)|^2\le\kappa_t q_t .                 \tag{6}
 \end{aligned}
$$
末步对任意单位边函数用 Cauchy–Schwarz 再取上确界。下文可在有限图上使用任意有界停止时，所有相关系数均一致有界，界可依赖 $L$。

## 零模的停止

先取 $F=V^{-1/2}\sum_x X_x$，$X$ 为一个固定轴的坐标。则 $q_0=\chi_L/N$。对
$$
 A_t=\int_0^t r_u/q_u\,du
$$
用 (6)，$e^{A_t}q_t$ 为鞅。有限场下自旋律有全支撑，故 $q_u>0$。取 $\tau$ 为 $A_t$ 首次到达 $b$ 的时刻与 $T$ 之小者，令 $D=\{A_T\ge b\}$。则
$$
 q_0=\mathbb E[e^{A_\tau}q_\tau]\le e^b
          \left(\mathbb E[F^2\mathbf1_D]+\mathbb E q_T\right).
$$
这里 $D$ 在停止时可测，且 $q_\tau\le\mathbb E[F^2\mid\mathcal F_\tau]$。由[梯度恢复的后验上界 (7)](recovery.md#梯度高斯记录与后验磁化率)，$\mathbb E q_T\le C T^{-5}$。在 (1) 的条件下，取 $c$ 充分小就有 $\mathbb E[F^2\mathbf1_D]\ge e^{-b}q_0/2$。由零场[次高斯界](../continuity/endpoint.md#方差单位和场)，令 $p=\Pr(D)$，积分尾概率
$$
 \mathbb E[F^2\mathbf1_D]
 \le\int_0^\infty \min(p,2e^{-u/(2q_0)})\,du
 =2q_0 p(1+\log(2/p)).
$$
这给出 $p\ge c'e^{-b}/(1+b)$。因 $A_t\le\int_0^t\kappa_u\,du$，(1) 得证。事实上它对零模的特定比值 $r_t/q_t$ 也成立。固定不可和温度的取法用[每个充分大偶盒的磁化率下界](doubling.md)。只用 (1) 就有下列必要条件，当 $T\downarrow0$ 且 $T^5\chi_L\to\infty$，
$$
                    \mathbb E\exp\left(\int_0^T\kappa_t\,dt\right)
                                      \longrightarrow\infty .
$$
这是将 (1) 在 $0\le b\le\log(c T^5\chi_L)$ 上乘 $e^b$ 积分。

## 平移块使鞅误差集中

为证 (3)，取 $R=\lfloor L^{1/6}\rfloor$，$B=[-R,R]^3\cap\mathbb Z^3$，
$$
 F_x=|B|^{-1/2}\sum_{i\in B+x}X_i,\qquad
 Q_t=V^{-1}\sum_x\operatorname{Var}_t F_x,\qquad
 U=V^{-1}\sum_x F_x^2 .
$$
有
$$
 Q_0\ge c R,\qquad
 \operatorname{Var}U\le C R^6\chi_L/V,\qquad
 \mathbb E Q_T\le C T^{-5}.                                        \tag{7}
$$
第三式仍由局部恢复得到。对第一式，若半径 $r\le R$ 有[严格的切面收缩](../continuity/cut.md#切面)，系数至多 $1/2$，则周期盒二点至多 $2^{-\lfloor d/(r+1)\rfloor}$，其中 $d$ 是最短周期最大范数，故 $\chi_L\le C(r+1)^3$。在 $\chi_L=L^{1/2}$ 时将 $r$ 限制到 $r\le c_1R$，取 $c_1$ 足够小即与此上界矛盾。在 (2) 第一种情形亦然。故到 $c_1 R$ 为止每一层的点积和都有统一正下界。这些位移各有至少 $c|B|$ 对块内点可以实现，证明第一式。

对 (7) 第二式，展开两个平方和。每对二次坐标词的协方差由[两窗分解 (1)](factor.md)控制在四个跨组二点之和的固定倍。对相对位移求和，固定块中四个标号，每个跨组二点都给出 $\chi_L/N$。共有 $|B|^4$ 种标号，系数 $|B|^{-2}$，即得所述界。这里必须使用零场原始律。没有对每个后验要求同一个比较。

置 $\mu_t=(\langle F_x\rangle_t)_x$，$F=(F_x)_x$。按 (6) 求和，有
$$
 Q_t=Q_0+\mathcal M_t-\int_0^t D_u\,du,\qquad
                   0\le D_t\le \kappa_t Q_t ,
$$
其中连续鞅的括号密度满足
$$
 \frac d{dt}[\mathcal M]_t
 \le 2\kappa_t
       \left(\operatorname{Var}_t U+
              4V^{-2}\|\mu_t\|^2\|\operatorname{Cov}_t F\|_{\rm op}\right).
                                                                         \tag{8}
$$
确实鞅系数为 $\operatorname{Cov}_t(U-2V^{-1}\mu_t\cdot F,G)$，对其用 Cauchy 即得。这里 $\|\mu_t\|^2\le V|B|$。还需一个确定性的离散估计
$$
 \|\operatorname{Cov}_t F\|_{\rm op}
      \le C |B|\left(L^2\kappa_t+
                           \operatorname{Var}_t(V^{-1/2}\sum X_i)\right).
                                                                         \tag{9}
$$
块求和是 $\ell^2$ 范数至多 $\sqrt{|B|}$ 的卷积算子。任一单位范数的标量自旋测试分成常数部分和零均值部分，后者可写成 $\nabla^*v$，$\|v\|_2\le CL$，用周期 Laplace 的最小正特征值 $\ge cL^{-2}$ 即知。常数部分用零模方差，两项合并给 (9)。

取 $H=L^{1/15}$，在 $\kappa_t$ 首次到 $H$ 时停止，最迟停在 $T$，记停止时为 $\sigma$。因为条件方差的期望不超过原方差，(7)–(9) 给
$$
   \mathbb E\sup_{t\le\sigma}|\mathcal M_t|^2
      \le C T H R^6\frac{L^2 H+\chi_L}{V}.                          \tag{10}
$$
这里用连续鞅二阶极大不等式。由 (2) 及所取指数，右侧至多 $C L^{2/15-1/40}$，因而
$$
                   \sup_{t\le\sigma}|\mathcal M_t|
                      =o_{\mathbb P}\!\left(R L^{-1/48}\right).
$$

若直至 $T$ 未碰到 $H$，则把 $\kappa_t Q_t-D_t\ge0$ 放到右边，用积分因子得到
$$
 Q_T\ge Q_0\exp(-\textstyle\int_0^T\kappa_t\,dt)
                          -2\sup_{u\le T}|\mathcal M_u|.
$$
具体地，乘指数因子后的鞅积分对连续有限变差的随机因子作分部积分，恢复原权后，误差由末端鞅绝对值与鞅上确界之和控制。若还没有达到 (3) 的积分阈值，则除概率趋零的事件外，$Q_T\ge cR L^{-1/48}/2$。这与 (7) 的 $\mathbb E Q_T\le C L^{1/8}$ 及 $1/6-1/48>1/8$ 矛盾，准确地说，该事件的概率趋于零。这就证明了 (3)。

## 弱场范围和起点

(4) 只用 $Y_t$ 的原始定义。在每个 $t\in[2^{-k-1}T,2^{-k}T]$ 上，对至多 $3NV$ 个实布朗运动用长度 $2^{-k}T$ 的极大尾界，失败概率至多
$$
              C N V\exp[-c C_{a,p}^2\log(e2^k/T)] .
$$
漂移逐坐标至多 $2t$，散度逐点只相加六项。取常数充分大再求和即得。

取 $0<\alpha_0<\beta_*$，在 $[\alpha_0,\beta_*]$ 选 $\chi_L(\alpha_L)=L^{1/2}$ 的最小解。左端磁化率一致有界，右端由[偶盒下界](doubling.md)大于 $L^{1/2}$，有限体积连续性给解存在。在任何严格处于 $\beta_*$ 左边的正紧区间上，磁化率一致有界，见[局部一致的切面收缩](../phase-diagram/susceptibility.md)。因此 $\alpha_L\to\beta_*$，无需假定磁化率单调。在两阈值分开的假设下，从 $\alpha_L$ 到 $\alpha_L+L^{-1/40}$ 落在某一固定无序紧区间。这没有断言整个路径都在 $\beta_*$ 的右边。

本页将无序内区的稳定性问题化为典型小场路径上的梯度响应。证明 (3) 的机制允许很短而很高的峰，也允许整个时间积分增长。目前尚未在无序温区控制这两种可能性。
