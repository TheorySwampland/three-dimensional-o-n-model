# 任意支撑上实键改动后的角矩比

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$，逆温 $\beta$ 在正紧集，齐次场 $h\ge0$ 沿第一轴。以偶周期体极限为基准。零场不先选向。任取有限个正负角标签，写
$$
        F=\prod_i z_{x_i}\prod_j\bar z_{y_j},\qquad
        z=s^1+\mathrm i s^2,\qquad C_0=\langle F\rangle>0,\qquad
                     L=1+\log(1/C_0).
$$
在零场要求标签平衡。有场可取不平衡标签。常数可依赖标签数上限 $n$。对有限实键表 $t$ 取
$$
 Z(t)=\Big\langle e^{\sum t_e E_e^\circ}\Big\rangle,\qquad
 C_t=\frac1{Z(t)}\Big\langle F e^{\sum t_e E_e^\circ}\Big\rangle,
 \quad E_e^\circ=s_x\cdot s_y-\langle s_x\cdot s_y\rangle,\quad e=xy.
$$
设 $A$ 为下列任一费用的平方根，取 $C$ 一致，
$$
 \sum t_e^2\le A^2,\qquad
                 \log Z(u t)\le C u^2 A^2\quad(u\in\mathbb R).
                                                                    \tag{1}
$$
例如[实表的三个平方和 (2)](../thresholdshell/contrast.md#实方向上的估计)给
$$
 A^2=\sum t_e^2+\sum_{l,x}a_{l,x}^2+K_h(\beta)\sum g_x^2,\qquad
 \tfrac1{12}\sum_{e\subset x+[0,1]^3}t_e=g_x+\operatorname{div}a(x).
$$
也可令 $A^2$ 为局部方向差的系数平方和乘常数。允许 $\beta=\beta_*$，不假定那里 $K_0$ 有限。

## 结论

若所有 $\beta+t_e$ 在给定的正紧集内，则
$$
           \boxed{\left|\log \frac{C_t}{C_0}\right|
                             \le C_n(A\sqrt L+A^2).}                \tag{2}
$$
若在复方向 $s t$ 上取 $|s| A\sqrt L\le c_n$，则 $Z(st)$ 与分子均不为零，$|C_{st}/C_0-1|\le 1/2$。在原点可取
$$
          |\partial_s^j\log C_{st}|_{s=0}
                     \le j!\,(C_n A\sqrt L)^j,\qquad j\ge1 .        \tag{3}
$$
多方向按极化同样成立，费用取各自 $A$ 的乘积并增大指数中的常数。这里 $L$ 只读初态角矩，不依赖改键盒体积。

## 让观测后的一阶矩保持有界

给定自旋，对所改的边独立取 $k_e\sim{\rm Poisson}(\beta(1+E_e))$，$E_e=s_x\cdot s_y$。写 $P$ 为计数律，$Q(B)=\langle F\mathbf1_{\{k\in B\}}\rangle/C_0$。按[一枚磁腿的泊松观测 (3)](../thermal/entropy.md#使带一枚磁腿的读数成为概率)的同一消边法，$0\le Q\le P/C_0$。确实给定计数后留下多项式 $(1+E_e)^{k_e}$。在余作用及多项式展开中，每一处球面矩作实配对，外腿的复向量内积只有零和二，与实场方向的内积是一。因此分子所有项非负。此处在实球面上直接展开外场。

置
$$
 b_e=\log(1+t_e/\beta),\quad X=\sum_e b_e(k_e-\mathbb E_P k_e),
 \quad Q_v=e^{v X}Q/\mathbb E_Q e^{v X},\qquad 0\le v\le1.
$$
有一致的 $\sup_e\mathbb E_{Q_v} k_e\le C_n$。说明正场时的细节。普通边强变为 $\beta e^{v b_e}$，每个计数分成一份独立均值为该边强的泊松数和一份实际点积展开重数。零场时由[指定配对的重数界 (1)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)即可。正场有任意多枚同色场腿，若直接把它们计入指定配对个数就会失去常数。下面在场方向和平面内的另一根轴上做条件估计。

对每个 $v$，在全图的第一、第二轴平面取极坐标，给定平面以外的分量，留下非负耦合与非负场的 XY。角腿只带半径及角相位。计算插入 $E_e$ 的未归一矩时，平面外的点积项按绝对值至多付原未归一矩，因为条件角矩非负。平面内项是 $r_i r_j\cos(\theta_i-\theta_j)$。在条件 XY 上把场接到同一鬼点，在鬼点补至多 $n$ 枚角标签，使其平衡。此时是真正的零场圆周图，鬼点半径为一。用上述指定配对重数界于普通边 $e$，强度 $J_e r_i r_j$ 可至零。插入这项的比乘 $J_e$ 正是边重数的条件有源均值，至多付 $C_n$。对半径为零且原标签含零因子的情况两边同为零。合并并积分即得所需的一阶矩界。形式上左边是 $J_e(1+\langle F E_e\rangle_J/\langle F\rangle_J)$，故无需估计高阶场腿的数目。有限表取体极限时所有所用指数矩均收敛，因计数均值逐边有界。

## 截断系数再用熵

若概率 $R\ll P$ 满足 $\sup_e\mathbb E_R k_e\le C_n$，则
$$
        |\mathbb E_R X|\le C_n\big(A\sqrt{1+D(R\|P)}+A^2\big).
                                                                    \tag{4}
$$
给定 $\lambda\ge1$，将 $|b_e|>1/\lambda$ 的重项去掉得 $X'$，这部分对 $R$ 均值的代价至多 $C_n\lambda\sum b_e^2\lesssim_n\lambda A^2$。其余在 $P$ 下先积分泊松数。除去 $O(\lambda^2\sum b_e^2)$ 的一致误差，指数 $\pm\lambda X'$ 成为 $\pm\lambda\sum_{\rm 轻}\beta b_e E_e^\circ$。补回重项并把 $\beta b_e$ 换回 $t_e$，因 $\sum|\beta b_e-t_e|\lesssim\sum t_e^2$，逐表代价仍至多 $C\lambda^2 A^2$。因此 (1) 给 $\log\mathbb E_P e^{\pm\lambda X'}\lesssim\lambda^2 A^2$。用熵不等式再取 $\lambda=\max(1,\sqrt{1+D(R\|P)}/A)$ 即得 (4)，$A=0$ 直接成立。

先用 $D(Q\|P)\le L$ 给 $|\mathbb E_Q X|\lesssim_n A\sqrt L+A^2$。对 $Q_v$ 用 Jensen，
$$
 D(Q_v\|P)\le L+v\mathbb E_{Q_v}X-\log\mathbb E_Q e^{vX}
              \le L+|\mathbb E_{Q_v}X|+C_n(A\sqrt L+A^2).
$$
再代入 (4) 并吸收平方根项，得到整个区间 $|\mathbb E_{Q_v}X|\lesssim_n A\sqrt L+A^2$。对 $v$ 积分即控制 $\log\mathbb E_Q e^X$ 的绝对值。另一方面
$$
   \log\mathbb E_P e^X=\log Z(t)+
                 \sum_e(t_e-\beta b_e)(1+\langle E_e\rangle)
                    =O(A^2),\qquad
   C_t/C_0=\mathbb E_Q e^X/\mathbb E_P e^X .
$$
这就证明 (2)。

## 复参数

在 $|s|A$ 充分小时，由 (1) 的两侧指数矩得 $|Z(st)-1|\le C |s|^2 A^2$，因为已经中心化。分子按普通键的幂级数取绝对值，上界是把每条复键强换成模的实分子，中心化常数另按实部计算。相对键 $\beta+\operatorname{Re}(s)t_e$，这种替换的总强度至多 $C |s|^2\sum t_e^2$。沿这些实变动积分分子的对数导数，用前述有源单边估计，代价至多 $C_n|s|^2 A^2$。再用 (2) 在 $\operatorname{Re}(s)t$ 上的结论及 (1)，即知 $|C_{st}/C_0|$ 在 $|s| A\sqrt L\le c$ 一致有界。Cauchy 缩盘便得 (3) 及两项无零性。
