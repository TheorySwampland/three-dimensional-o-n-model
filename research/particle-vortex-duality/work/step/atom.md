# 一般荷表何时可以逐点定标

**研究推导，待复核。** 对点数可增大的真实格点表，将[分离单荷的行列式公式](../determinant/field.md#结论)推广到有可数原子和非原子部分的极限。用一条仅检查小球内绝对荷量的 Dini 条件。任意正阶的非对角 Riesz 能一致有界都足够。由此可把整表除数中的标量行列式换成原紫外逐点乘子，Maxwell 的非对角项另算。文末给出只假定弱收敛时的反例。

## 荷量和局部集中

格距 $\epsilon=d5^{-N}$，$N,L\to\infty$，相对速度任意。令 $q=\sum_i n_i\delta_{p_i}$ 为中性整数表，先把同一对偶格点的整数荷合并，删去零荷。记
$$
    z_i=x(p_i)/L,\qquad b_i=n_i/L^2,\qquad w_i=|b_i|,\qquad
    \rho_L=\sum_i b_i\delta_{z_i}\rightharpoonup\rho,\qquad
    \sum_i w_i\le K .
$$
$x(p_i)$ 是实际物理位置。所有 $z_i$ 在同一紧集内，记号 $L$ 包含 $N$ 的变化。用欧氏距离，令
$$
 \begin{aligned}
   M_i(r)&=\sum_{j:\,|z_i-z_j|\le r}w_j,\\
   \omega_L(r)&=\sum_i w_i\big(\sqrt{M_i(r)}-\sqrt{w_i}\big),\\
   D_L(r)&=\sum_{i\ne j:\,|z_i-z_j|\le r}w_iw_j .
 \end{aligned}
$$
本页的局部条件为
$$
     \boxed{\qquad
       \lim_{\eta\downarrow0}\limsup_{N,L\to\infty}
             \int_0^\eta\omega_L(r)\,\frac{dr}{r}=0 .
     \qquad}                                                         \tag{1}
$$
积分按给定序列。因为
$$
     D_L(r)\le 2\sqrt K\,\omega_L(r),\qquad
     \omega_L(r)\le\sqrt{K D_L(r)},
$$
可改用 $\sqrt{D_L(r)}$ 的同一充分条件。特别地，若有 $\beta>0$ 使 $\sum_{i\ne j}w_iw_j|z_i-z_j|^{-\beta}$ 一致有界，则 $D_L(r)\le C r^\beta$，故有 (1)。只要求点间部分，不限制单点权是否趋于零。

## 行列式结论

记 $\mathcal D(q)$ 为[无限格无质量复标量行列式](../lattice/determinant.md#结论)，$\Delta_n,b[n]$ 为[单荷指数和格点有限常数](../determinant/bridge.md#单荷回路)，$\lambda=\eta(3/2)/\sqrt{4\pi}$，此处 $\eta$ 表 Dirichlet eta 函数。取
$$
    V(y)=\int\frac{y-x}{4\pi|y-x|^3}\,d\rho(x),\qquad
    \mathcal A=\{x:\rho(\{x\})\ne0\},\qquad
    a_x=\rho(\{x\}),\qquad V_x(y)=\frac{a_x(y-x)}{4\pi|y-x|^3}.
$$
允许 $\mathcal A$ 可数稠密。定义
$$
 \begin{aligned}
   P(\rho)&=\int_{\mathbb R^3}
      \left[|V(y)|^{3/2}
           -\sum_{x\in\mathcal A}\mathbf1_{|y-x|\le1}|V_x(y)|^{3/2}\right]dy,\\
   c(b)&=-|b|^{3/2}\int_{\mathbb R^3}
          W_1\!\left(\frac{u}{4\pi|u|^3}\right)\log(|b||u|^2)\,du ,
 \end{aligned}                                                       \tag{2}
$$
用[布朗桥面积密度](../determinant/field.md#结论) $W_t$，$c(0)=0$。在 (1) 下，第一式的括号在几乎处处为有限数，作为整体绝对可积，$\sum_x|c(a_x)|<\infty$。有
$$
 \boxed{\quad
   \lim_{N,L\to\infty}\frac1{L^3}
         \left[\mathcal D(q)-
                 \sum_i\big(\Delta_{n_i}\log(1/\epsilon)+b[n_i]\big)\right]
               =\lambda P(\rho)+\sum_{x\in\mathcal A} c(a_x).
 \quad}                                                              \tag{3}
$$
若只有有限个互离原子且无非原子部分，$P(\rho)$ 正是按球扣除的原[有限部分](../determinant/field.md#结论)。当原子稠密时，逐点指示之和的读法仍有意义。不能把同半径的球先取并再删去。


## 一对相位的两种界

对长度 $l$ 的简单随机游走 $S$，从根 $z$ 发出，记第 $i$ 个格点单极的闭路相位为 $u_i\in U(1)$。用
$$
     b_l(Q;z)=E_z\!\left[\mathbf1_{S_l=z}
                    \left(1-\operatorname{Re}\prod_{i\in Q} u_i\right)\right],
                \qquad A_l(Q)=\sum_z b_l(Q;z).
$$
$Q$ 是任意部分指标集，不要求中性。空集取零，单元素记作 $i$，全体记作 $q$。相位由任一整数填面的真实 Coulomb 通量给出。$l$ 为奇数时均取零。以下的常数记 $C_0,C_1,\ldots$，其中不含点数。

对 $d_i(z)=1+d_{\rm lat}(z,p_i)$，有
$$
 \begin{aligned}
 E_z[\mathbf1_{S_l=z}|u_i-1|^2]
       &\le C_0 l^{-3/2}\min\left(1,\frac{l^2|n_i|^2}{d_i(z)^4}\right).
 \end{aligned}                                                       \tag{4}
$$
给出保留空间衰减的证明。若 $d_i(z)\le C_1\sqrt l$，因 $|n_i|\ge1$，直接用回返概率。否则在以根为中心、半径 $c\,d_i(z)$ 的立方内，细实面闭，设 $F_*=|n_i|/d_i(z)^2$。面值及其一阶格差分分别至多 $C_2 F_*$ 及 $C_2F_*/d_i(z)$。以根为基点用[坐标累加](../lattice/string.md#每一回路长度的相位损失)取势。在相对根的位移 $v$ 处，键值至多 $C_3(1+|v|)F_*$，一阶格差分至多 $C_3F_*$。这是因为每个和的长度至多 $C_3(1+|v|)$，一阶差分或者作用到求和端点，或者作用于面值。

在正反两个半程分别停在出较小立方时。自由步进的条件漂移逐步至多 $C_4 F_*$，用反向步之差。鞅差二阶矩在第 $k$ 步的期望至多 $C_4(1+k)F_*^2$，由自由运动位移二阶矩。半程实积分的二阶矩至多 $C_4 l^2 F_*^2$，乘另一半 $C_4 l^{-3/2}$ 的转移上界即可。出盒桥直接用 $4$ 及两半程的指数尾 $C_4 l^{-3/2}\exp(-c\,d_i(z)^2/l)$。合并回返概率得 (4)。

于是有两个同时成立的界
$$
 \boxed{\quad
    \sum_z E_z[\mathbf1_{S_l=z}|u_i-1||u_j-1|]
      \le C_5\min\left\{\frac{\sqrt l\,|n_i n_j|}
                            {1+d_{\rm lat}(p_i,p_j)},
                             \sqrt{|n_i|}\,|n_j|\right\}.
 \quad}                                                              \tag{5}
$$
第一界逐根用 Cauchy–Schwarz 和 (4)。两只平方反比核的卷积至多 $C_6/(1+d_{\rm lat}(p_i,p_j))$，在两极各自半距以内、余下的两倍距离以内和外侧倍增壳分别求和即可。第二界令 $R=\sqrt{l|n_i|}$，在 $d_i\le R$ 的根上第一端用常数，第二端用 $l|n_j|/d_j^2$。后一个核在任意 $C_6 R^3$ 个根上的和至多 $C_7 l|n_j|R$。在 $d_i\asymp 2^k R$ 的外壳，第一端再多 $C_6\,2^{-2k}$，第二端的和只增大 $2^k$ 倍。仍须乘 $l^{-3/2}$，遂得第二界。


## 小球内和小球间的交叉项

令 $t_l=l\epsilon^2/3$。对任意宏观立方边长 $R>0$ 有
$$
 \boxed{\quad
   \frac1{L^3}\sum_z
     \left|b_l(q;z)-\sum_i b_l(i;z)\right|
       \le C_8\left[\omega_L(\sqrt3 R)+K^2\frac{\sqrt{t_l}}R\right].
 \quad}                                                              \tag{6}
$$
先用边长 $R$ 的半开立方铺宏观空间，把点按所属立方分组，仍以 $Q$ 表一组。取 $w_Q=\sum_{i\in Q}w_i$。非空组取其中一枚最大点 $i_*$，$r_Q=w_Q-w_{i_*}$。有
$$
             A_l(Q)\le C_9 L^3 w_Q^{3/2}.
$$
这就是[任意长度的真实格桥](../localcost/long.md#任意长度的真实格桥)中 (3) 首界，其证明按每个根到荷的距离及桥直径分组，在总绝对荷 $L^2w_Q$ 上给三半次界，未用中性。对组的剩余部分 $Q'=Q\setminus\{i_*\}$，由此式及单点界，
$$
              A_l(Q')+\sum_{j\in Q'}A_l(j)
                                 \le C_{10} L^3 r_Q^{3/2}.
$$
在 $\prod_{j\in Q'}u_j$ 上再乘 $u_{i_*}$，相位损失与两份之和的差至多 $|u_{i_*}-1|\,|\prod_{j\in Q'}u_j-1|$。用 $|\prod_{j\in Q'}u_j-1|\le\sum_{j\in Q'}|u_j-1|$ 以及 (5) 第二界，交叉项至多 $C_{10}L^3\sqrt{w_{i_*}}r_Q$。于是
$$
  L^{-3}\sum_z\left|b_l(Q;z)-\sum_{i\in Q}b_l(i;z)\right|
           \le C_{11}\sqrt{w_Q}\,r_Q
           \le 2C_{11}\sum_{i\in Q}w_i(\sqrt{w_Q}-\sqrt{w_i}).
$$
末步由 $\sum_iw_i^{3/2}\le w_Q\sqrt{w_{i_*}}$。对 $Q$ 求和恰被 $\omega_L(\sqrt3 R)$ 的固定倍控制。

对不同组，逐次乘入整组相位。由相同乘积不等式，只要对不同组的点对相加 (5) 第一界。把分块原点在一只 $R$ 立方中均匀平移，两点在不同组的概率至多 $C_{12}\min(1,|z_i-z_j|/R)$。又 $d_{\rm lat}(p_i,p_j)\ge c(L/\epsilon)|z_i-z_j|$，所以每对的平均费用除以 $L^3$ 后至多 $C_{13} w_iw_j\sqrt{t_l}/R$。第一批组内界对平移一致，故取平均得 (6)。此处平移只用于估计，不改变格点或取极限的方式。

取 $R=t_l^{1/4}$，按偶长度对 $t_l\le\eta$ 乘 $1/l$ 求和。$\omega_L$ 单调，故通过每个 $t_l$ 至 $2t_l$ 的倍增区间，或直接按 $[t_l,t_{l+2}]$ 积分，得到
$$
   \sum_{t_l\le\eta}\frac1{l L^3}
       \sum_z\left|b_l(q;z)-\sum_i b_l(i;z)\right|
       \le C_{14}\left[
         \int_0^{C_{14}\eta^{1/4}}\omega_L(r)\frac{dr}{r}
                                  +K^2\eta^{1/4}\right].
                                                                    \tag{7}
$$
在非对角 Coulomb 绝对能有界的情形，还可直接对全部点对使用 (5) 第一界，得到 $C_{15}\sqrt{\eta}\sum_{i\ne j}w_iw_j/|z_i-z_j|$。两式都保留先对根点取绝对值的精度。

## 极限的原子

由 (1) 与单调性，
$$
             \lim_{r\downarrow0}\limsup_{N,L\to\infty}D_L(r)=0 .
$$
沿任一子列把 $w_i$ 递减排序，补零到无穷列。再抽使每个指标的 $b_i,z_i$ 有极限 $\bar b_i,\bar z_i$，并令 $\sum_i w_i\delta_{z_i}\rightharpoonup\nu$。有 $\sum_i|\bar b_i|\le K$。具有非零极限的指标位置互异，否则 $D_L(r)$ 对所有 $r>0$ 都有同一正下界。

这些指标恰好给出 $\rho$ 的所有原子，质量为 $\bar b_i$。确实对任意点 $x$，取 $B_r(x)$，使球壁的 $\nu$ 质量为零。其总绝对荷的平方减球中各 $w_i^2$ 的和至多 $D_L(2r)$。取 $L,N\to\infty$，平方和的尾可用 $\sum_{i>k}w_i^2\le K^2/(k+1)$ 一致去掉，而球内总量有极限。再取 $r\downarrow0$ 得
$$
           \nu(\{x\})^2=\sum_{i:\,\bar z_i=x}|\bar b_i|^2 .
$$
右侧至多一枚非零项。用 $|\rho|\le\nu$，再对有非零项的位置先减去对应那一枚的有符号点荷，便得断言。尤其沿所取子列，
$$
   \sum_{i>k} w_i^{3/2}\le K^{3/2}/\sqrt{k+1},\qquad
   \lim\sum_i w_i^{3/2}=\sum_{x\in\mathcal A}|a_x|^{3/2} .
                                                                    \tag{8}
$$
这里允许非原子部分有正负抵消，未假设 $\nu=|\rho|$。


## 时间积分和空间扣除

由[单极桥公式 (2)](../determinant/bridge.md#单荷回路)取截止 $\sqrt3/\epsilon$，在 (3) 左边取极限之前有
$$
   \frac1{L^3}\left[\mathcal D(q)-
            \sum_i(\Delta_{n_i}\log(1/\epsilon)+b[n_i])\right]
     =\sum_{l\ {\rm 偶}}\frac{A_l(q)-\mathbf1_{t_l\le1}\sum_i A_l(i)}
                                   {l L^3}+O(K^{3/2}\epsilon^{2\sigma})
                                                                    \tag{9}
$$
其中 $\sigma>0$ 绝对。用 $\sum_i |n_i|^{3/2}\le L^3 K^{3/2}$，故不依赖点数。$\log\sqrt3$ 项与该公式中的 $-C_{n_i}\log3$ 精确消去。保留了全部有限格点的 $\Delta_{n_i}$。

在每个正时长 $t$ 及偶数步 $t_l\to t$ 下，把根 $z$ 的贡献 $b_l(q;z)/(2\epsilon^3)$ 在宏观格距 $\epsilon/L$ 下作分片常量延拓。它强 $L^1(\mathbb R^3)$ 趋于 $W_t(V(y))$。这是[取正时长的极限 (4)](../localcost/long.md#取正时长的极限)的逐根证明。在紧集上，除了任意小体积的根，任一固定物理邻域内的确定实面趋于对应常场，桥的局部极限给依测度收敛。回返概率给一致的 $C_t$ 上界，紧集外有可积的一致尾。对单枚 $i$ 有 $\bar b_i\ne0$ 时，按[单荷的逐根证明](../determinant/field.md#固定时长只见局部常场)同样强 $L^1$ 趋于 $W_t(V_{\bar z_i})$，此时无穷远可用 (4) 给 $C_t|y|^{-4}$ 尾。若 $\bar b_i=0$，则 $A_l(i)/L^3\le C_{16} w_i^{3/2}\to0$。按 (8)，把全部单枚项相加仍有强 $L^1$ 极限 $\sum_{x\in\mathcal A}W_t(V_x)$。

在时间紧段上用格宽 $2\epsilon^2/3$ 作阶梯延拓，$2/l$ 正是格宽除以 $t_l$。上述逐时刻的 $L^1$ 极限和[格桥全长界 (3)](../localcost/long.md#任意长度的真实格桥)给出相应的时间积分极限，可以先取空间差的绝对值。下端用 (7) 和 (1)，上端用 $A_l(q)/L^3\le C_{17}t_l^{-1/2}$。因此
$$
   \int_0^\infty\!\frac{dt}{t}\int_{\mathbb R^3}
       \left|W_t(V(y))-
         \mathbf1_{t\le1}\sum_{x\in\mathcal A}W_t(V_x(y))\right|dy<\infty ,
                                                                    \tag{10}
$$
且 (9) 的极限就是 (10) 去掉绝对值后的积分。

对于每个原子，将 $\mathbf1_{t\le1}$ 换成 $\mathbf1_{|y-x|\le1}$。按[时间减除换成空间减除](../determinant/field.md#时长减除换成空间减除)，这两枚指示之差乘该点 $W_t(V_x)$ 的绝对值积分为
$$
     |a_x|^{3/2}\int_{\mathbb R^3}
       W_1\!\left(\frac{u}{4\pi|u|^3}\right)
              \big|\log(|a_x||u|^2)\big|du
       \le C_{18}|a_x|^{3/2}(1+|\log |a_x||).
$$
总和有限，因 $\sum_x|a_x|\le K$。故换成空间指示后的 (10) 仍绝对可积。对于几乎每个 $y$，$\int W_t(V(y))\,dt/t=\lambda|V(y)|^{3/2}<\infty$，从而被减的非负和在相同时间测度下亦可积。先按时间积分，得 (2) 整体绝对可积。换指示时应加回的有符号积分恰为 $\sum_x c(a_x)$。这给 (3)，且不再依赖任何提取的子列。$\square$


## 真实配分的逐点乘子

取[一般面积阶荷表的实际磁通律](../localcost/limit.md#结论)的原 GG 处方、$t_N\to t$、正方偶周期热力学聚点、真实格磁通 $Y_L$ 和强缓增分布拓扑，记 $C=e^2/(4\pi^2)$，$c_N=C\epsilon$，$G=G_{\mathbb Z^3}$。在 (1) 下设
$$
 \begin{aligned}
    D^{\rm pt}_{N,L}
       &=\sum_i\left[\frac{n_i^2G(0)}{2c_N}
                          +\Delta_{n_i}\log(1/\epsilon)+b[n_i]\right],\\
    \Gamma_{N,L}
       &=\frac{1}{2c_N L^3}\sum_{i\ne j} n_i n_j G(p_i-p_j),\\
    \Xi^{\rm pt}_{N,L}
       &=\exp(D^{\rm pt}_{N,L})\,z_N(q)\operatorname{Law}_q(Y_L).
 \end{aligned}
$$
$z_N$ 是带荷裸配分除以真空配分。若 $\Gamma_{N,L}\to\Gamma$ 为有限数，则 $\Xi^{\rm pt}_{N,L}$ 有[整表公式 (3)](../localcost/limit.md#结论)的全部实 Schwartz 窗和强拓扑大偏差结论，速度 $L^3$，费用改为
$$
 \boxed{\quad
          \mathcal E^{\rm pt}_{\rho,t}(v)
           =\mathcal E^\#_{\rho,t}(v)
                    +\Gamma+\lambda P(\rho)+\sum_{x\in\mathcal A}c(a_x).
 \quad}                                                              \tag{11}
$$
这是因为整表乘子与逐点乘子的对数差除以 $L^3$ 恰为 $\Gamma_{N,L}$ 加 (3) 左边。特别地，若改用 $e^{L^3\Gamma_{N,L}}\Xi^{\rm pt}_{N,L}$，即先提出完整 Maxwell 能量，只对标量逐点定标，则无须 $\Gamma_{N,L}$ 收敛，并在 (11) 中取 $\Gamma=0$。两种读法对任意固定的原格实倾斜归一后给同一概率律。

一个使 $\Gamma$ 也由弱极限决定的条件为
$$
       \lim_{\eta\downarrow0}\limsup_{N,L\to\infty}
           \sum_{i\ne j:\,|z_i-z_j|\le\eta}
                     \frac{w_i w_j}{|z_i-z_j|}=0 .                  \tag{12}
$$
此时 (1) 自动成立，且
$$
              \Gamma=\frac1{8\pi C}
                  \iint_{x\ne y}\frac{d\rho(x)d\rho(y)}{|x-y|} .
                                                                    \tag{13}
$$
确实 (12) 和紧支总变差给非对角绝对能一致有界。固定切口后用 $G(p)=(4\pi|p|)^{-1}+O(|p|^{-2})$ 及测度乘积的弱收敛，得到切口版 (13)。去切口的原格误差按 $|G(p)|\le C_{19}/(1+|p|)$ 用 (12) 即可。对极限，取任一 $\sum_iw_i\delta_{z_i}$ 的弱聚点 $\nu$，$|\rho|\le\nu$，在远离对角的正连续截断上取极限，再从下逼近 $0<|x-y|<\eta$，故同一尾控对极限的绝对值也成立。这里积分严格去掉对角，不含任一自项。

若 (12) 成立且 $\rho$ **无原子**，费用进一步成为
$$
 \boxed{\qquad
   \mathcal E^{\rm pt}_{\rho,t}(v)=
       \begin{cases}
          \displaystyle\int_{\mathbb R^3}\! A(t,v(y))\,dy,
                   &v\in L^2,\quad \operatorname{div}v=\rho,\\
           +\infty,&\text{其余情形}.
       \end{cases}
 \qquad}                                                             \tag{14}
$$
此时 $P(\rho)=\int |V|^{3/2}$。由于绝对 Coulomb 能有限且对角为零测集，$V\in L^2$，$\|V\|_2^2/(2C)=\Gamma$。可用非负光滑径向逼近单位卷积 $\rho$，两份光滑 Coulomb 场的内积由分部积分等于对应双线性 Coulomb 能。卷积过的核在 $x\ne y$ 上由 $C_{20}/|x-y|$ 控制，取两份半径同时趋零得 $L^2$ Cauchy 及所述等式。由[整表费用的平方正交](../localcost/measure.md#费用)代回 (11) 即为 (14)。这时所有确定减除都是原单点紫外常数，无须具体点数、参考距离或附加场行列式。

若沿每个固定 $L$ 先取连续点，随后才送 $L$，上述结论也可按原[固定表的连续实现](absolute.md#逐点乘子和全表)作对角选择。每个 $L$ 的非零点数有限，位置互异，格点近似可选到所有点间距都在原距离的一半至两倍之间，于是 (1)、(12) 均保留。对 Maxwell 交叉项可逐表近似至任意给定误差。


## 两种微观残差

**Maxwell 非对角残差。** 取 $L=5^N$、$\epsilon=d/L$，两枚荷 $\pm L$ 在相邻对偶格点。于是 $\rho_L\rightharpoonup0$，非对角绝对 Coulomb 能有界，(1) 成立。但
$$
       \Gamma_{N,L}=-G(e_1)/(Cd)
$$
是非零常数。此处 (12) 失效，故不可以把 (11) 中的 $\Gamma$ 换成 $\rho=0$ 的 (13)。整表定标的对数质量在速度 $L^3$ 下仍为零。

**标量逐点残差。** 取整数 $L\to\infty$，使 $\log(1/\epsilon)/L\to\gamma>0$。在边长 $L$ 的物理正方形放 $L^2$ 个相距至少 $1/2$ 的中心，例如单位方格中心就近取细格点。各中心放 $+1$，正方形法向一个细格步处放 $-1$。仍有 $\rho_L\rightharpoonup0$，总变差除以 $L^2$ 为二。对 $\epsilon/L\le r\le1/(3L)$，
$$
         \omega_L(r)=2(\sqrt2-1)/L .
$$
故 (1) 失效。此时
$$
   \lim L^{-3}
    \left[\mathcal D(q)-\sum_i
              (\Delta_{n_i}\log(1/\epsilon)+b[n_i])\right]
                                    =-2\gamma\Delta_1 .
$$
事实上每条连接弦只用一枚键，令 $\mathfrak s$ 为其和。由[弦势的平方界及半桥鞅 (4)、(6)](../lattice/determinant.md#连接与远端回路)，
$$
       0\le\mathcal D(q)\le C_{21}(\mathfrak s,G\mathfrak s)
                         \le C_{22}(L^2+\epsilon L^4).
$$
第一步把无散实弦势的二次型配每步 $l^{-1/2}$ 后乘 $1/l$ 求和，第二步对不同中心使用 $|G|\le C_{23}\epsilon$。该上界除以 $L^3$ 后趋零。单点常数总和中只余所示 $\log(1/\epsilon)$ 的贡献。即使先准确扣掉完整 Maxwell 能，这张表的逐点标量乘子也会使单位体积对数质量增加 $2\gamma\Delta_1$。因此不能仅据弱极限与总变差有界断言 (3)，或断言带完整 Maxwell 项的逐点标量定标等同于整表定标。
