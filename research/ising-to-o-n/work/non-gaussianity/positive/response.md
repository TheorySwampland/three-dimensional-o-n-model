# 按粗格分别传递带额外读数的预测

**研究推导，待复核。** 在[分格的两份校正](subset.md)之外，还需传递带一个额外读数的单列。这里给出一份条件性结论。低次数试验用固定真面格子，较高次数的失败率可以另付。格子数可以远大于高次数失败率的倒数。证明在估计真实观察过程的二次变差时保留每格的概率质量，并且只对没有额外小概率因子的那部分使用高矩。

## 参数

采用[长段和短段](subset.md#长段和短段的参数)的先验、停止、半径与位置，特别 $n_0$ 表预先固定的长段参数，$n$ 为当前短段的参数。长段的归一化半径为 $v_0=n_0^{-\gamma}/4$。记
$$
    v_1=\sqrt{v_0},\qquad v_2=v_0^{1/4},\qquad
             M=\lceil n^d\rceil,\qquad m=\lceil n^\beta\rceil ,
$$
其中 $M$ 是短段内足以直接用长段控制高次余项的一道次数界，不是时间终点。取
$$
        \kappa<d<\min\big(1/(4A+4),\delta/100\big),
                 \qquad 0<\beta<\alpha<d.
$$
按上述选择也可以令 $m$ 为邻近的偶数。设 $a,b$ 为短段首末，$\mathcal S$ 是其中全部启用的位置集，法向跨度至多 $C R n^{-1+\epsilon_0}$，$0<\epsilon_0<1/4$。自由槽只落在 $\mathcal S$。

在已通过长段的起点条件时，给定 $\mathcal Y_a$。取不交的一批指示 $\eta$，可用整份原图 $\mathcal D$ 和 $\mathcal Y_a$。每份配一枚 $\mathcal Y$ 停时 $\tau_\eta$。令 $\sigma$ 为本段末与长段停止之较早者，要求 $\tau_\eta\in[a,\sigma]$，零长度段可不计。取一个事件 $H$，可以使用未来资料，要求
$$
   \Pr_\nu(H^c\mid\mathcal Y_a)\le e^{-n^\alpha},\qquad
   \#\{\eta\}\le \exp(o(M)),\qquad
           \eta\mathbf1_H\le \eta g_s
                                \quad (a\le s<\tau_\eta).           \tag{1}
$$
这里 $g_s$ 为[长段的递减保留过程](companion.md#保留过程)，最后的通过事件仍为 $G$。例如，把经过短段的低次数试验的所有格子作共同细分，$\eta$ 再乘进入本段时已知真过去的通过指示，$\tau_\eta$ 为相应低次数条件的首次删除，$H$ 要求高次数试验全部通过。若短段上有新启用的低次数试验，其相关格子须在 $a$ 时就属于该份原图划分。判断格子是否继续保留只用实际历史。

设至多 $\exp(Cm\log n)$ 个读数 $F$，为 $\mathcal D\vee\mathcal Y_a$ 可测。假定
$$
              |F|\mathbf1_H\le n^{C m},\qquad
                             E_a |F|^4\le n^{C m}.
$$
第一项可将大值截断作为 $H$ 的额外要求。$E_s$ 仍指未筛选观察后验，所有 $\mathcal W,W_j,\pi_s$ 与长段相同，特别中心始终按 $E_s^G$ 计算。

### 起点的两份估计

在至 $M$ 阶的直和上置
$$
         Y_l=\left(\frac{\sqrt{\rho_j}W_j(a)}
                                 {\sqrt{j!}\,v_l^j}\right)_{0\le j\le M}
                                                \qquad(l=1,2).
$$
若有尚未使用的终点概率指示，可以直接乘入，或先不计。假定有固定 $c>0$，同时对所有给定读数有
$$
 \boxed{\qquad
       \sum_\eta\|E_a[\eta Y_1Y_1^*]\|_4\le e^{n^\alpha/8},
              \qquad
       \sum_\eta\|E_a[\eta F Y_2]\|\le n^{-c m}.
           \qquad}                                                 \tag{2}
$$
首项为四阶 Schatten 范数，次项为向量范数。两式只涉及未给出 $H$ 的起始后验。它们都是附加输入。

则取 $n_0$ 相对这些固定参数充分大，$n$ 充分大，除给定起始资料以后概率至多 $\exp(-c' m\log n)$ 的实际历史，所有 $F$ 同时满足
$$
        \boxed{\qquad
          \sup_{a\le s\le\sigma}
             \sum_{\eta:\ \tau_\eta>s}
                   \left|E_s[\eta\mathbf1_H F]\right|\le n^{-cm/2}.
                 \qquad}                                          \tag{3}
$$
可在末时刻 $b$ 还计入到达 $b$ 时尚未被删去的格子。这里的 $\sigma$ 可取 $b$，只须所有长段条件直到 $b$ 都成立。若在末时刻要求同时检验别的事件，则只在相应事件成立时使用结论。

## 另一份似然的噪声

先在 $\nu^G$ 下给定 $\mathcal Y_a$，记由此得到的概率和期望为 $\Pr_*,\mathbb E_*$。对给定整份原图的通过事件 $H$ 而言，可像[观察漂移 (1)](change.md#在原概率与保留概率下观察)那样取 $v^H_s$，使
$$
         \mathbb E_\nu\left[\left.\mathbf1_H
                      \int_a^b |v_s^H|^2ds\right|\mathcal Y_a\right]
                              \le 2 e^{-n^\alpha}.
$$
确实若 $h_s=E_\nu[\mathbf1_H\mid\mathcal D,\mathcal Y_s]$，$dh_s=h_s v_s^H\cdot dB_s$ 用的是未筛选的观察噪声。对 $h\log h$ 作 Itô 公式，右端只用 $-h_a\log h_a\le1-h_a$。对于 $H$ 还依赖 $b$ 以后的资料也成立。

定义每份 $\eta$ 的形式级数
$$
           U_s(z)=\frac{E_s[\eta\mathbf1_H F\mathcal W_s(z)]}{\pi_s},
             \qquad
           X_s(z)=\frac{E_s[\eta\mathbf1_H v_s^H F\mathcal W_s(z)]}
                               {\pi_s}.
$$
它们只观察到 $\tau_\eta$。在此时间内，
$$
 \begin{aligned}
          N(z)&=\sqrt\lambda\,\nabla U+X
                        -(\bar v+D_1+D_2+R_3)U,\\
          dU&=N\cdot dW-
                    \left[R\cdot(N+R_3 U)
                          +\tfrac12(R_2^2-R_3^2)U\right]ds .
 \end{aligned}                                                      \tag{4}
$$

所有 $R_i,D_i,\bar v,W$ 保留[长段矩阵方程](companion.md#两侧各一份校正)的原义。确实分子的原图似然中除了观测似然还有 $h_s$，故其噪声多出 $v_s^H$。分母仍是通过 $G$ 的似然，按[正泛函微分的证明](companion.md#正泛函的微分)计算，得到 (4)。特别，$U(0)$ 并不必等于常数。$\eta$ 在 $a$ 后对给定原图的滤过已经确定；此处没有对 $\tau_\eta$ 以后的资料作条件化。

### 按原图格子合计

对导数的整个直和，在每阶乘上
$$
             d_j''=\frac{\sqrt{\rho_j}}{\sqrt{j!}\,v_2^j}
                        \qquad(0\le j\le J)
$$
并使用[各自的终点](phase.md#每一份表自己的终点)。令
$$
        e_\eta^2=\int_a^{\tau_\eta}
               \frac{E_s[\eta\mathbf1_H |v_s^H|^2]}{\pi_s}\,ds .
$$
由贝叶斯公式及不交性，
$$
     \sum_\eta\mathbb E_* e_\eta^2
                 \le 4 e^{-n^\alpha}.
$$
记 $x_\eta$ 为 $X$ 按上述单位、活动终点及整个观察行的积分平方和开根，$c_\eta$ 取[分格矩阵 (1)](subset.md#长段和短段的参数)的定义，则
$$
                     x_\eta\le n^{C m}c_\eta^{1/2} e_\eta.
$$

确实先对每个观察行的单位向量方向用条件 Cauchy。在平方的第一因子保留 $\eta\mathbf1_H |v_s^H|^2/\pi_s$。第二因子去掉有界的 $F^2$，然后用 (1) 以及 $v_1\le v_2$，至多付 $c_\eta$。按观察行相加即可。由[格子合计](subset.md#对许多格子求和)及 (2)，再用 Cauchy，
$$
     \boxed{\quad
        \sum_\eta\mathbb E_* x_\eta
          \le n^{C m}
               \left(\sum_\eta\mathbb E_* e_\eta^2\right)^{1/2}
               \left(\sum_\eta\mathbb E_* c_\eta\right)^{1/2}
          \le e^{-n^\alpha/3}.
           \quad}                                                  \tag{5}
$$
这里用到 $m\log n=o(n^\alpha)$。没有把分格数乘在 (5) 的右端。

## 起始误差和很高的次数

取 $U$ 在 $a$ 的加权向量范数为 $z_\eta$。对 $\tau_\eta=a$ 的份可以置零，此后的计算只需保留 $\tau_\eta>a$ 的份。对于 $j\le M$，由 (2) 直接控制 $U$ 中把 $\mathbf1_H$ 换成一的项。误差按上文的条件 Cauchy，对各份求和至多
$$
     2\left(E_a[\mathbf1_{H^c}F^2]\right)^{1/2}
             \left(\sum_\eta\|E_a[\eta Y_1Y_1^*]\|_4\right)^{1/2}.
$$

由四阶假设和 (1)，这至多为 $e^{-n^\alpha/8}$。对 $j>M$ 直接保留 $\mathbf1_H$，使用 $|F|\le n^{Cm}$ 于该事件。事实上在所有 $s<\tau_\eta$，当前向量的外积都满足
$$
        (P_s U_s)(P_s U_s)^*
             \preccurlyeq C n^{2C m}\,\Theta
                             P_s A_s P_s\,\Theta,\qquad
               \Theta|_j=(v_0/v_2)^j.                              \tag{6}
$$
这里 $A_s$ 是**长段**的冻结矩阵，$U_s$ 在左侧用 $d_j''$ 加权。确实用 (1) 及条件 Cauchy，第一份质量至多为 $1/\pi_s\le2$，第二份正矩阵直接用 $g_s$ 计权。利用长段的 $c_\ast$，在 $j>M$ 的直和上取得 $C n^{C m}2^{-M}$ 的向量上界。因而
$$
                     \sum_\eta z_\eta\le 3 n^{-c m}.               \tag{7}
$$
(6) 也用于 $\tau_\eta$ 的端点值。此时从左边取极限，$U$ 作为观察鞅与连续系数的组合是连续的，终点指标取仍未过期的部分。

## 各格的逐路径控制

给固定格子，在 $a\le t\le\tau_\eta$ 上用 $U^f_t$ 表冻结向量，即各元在 $t\wedge r$ 取值，$r$ 为该元终点，已乘 $d_j''$。由 (4)，
$$
                 U^f_t=U^f_a+\mathcal M_t+\mathcal F_t ,
$$
其中 $\mathcal M$ 为连续鞅，$\mathcal F$ 为漂移积分。

以 $[\cdot]$ 表 Hilbert 空间鞅的标量平方函数的平方，取
$$
      \mathcal A_t=\sup_{a\le s\le t}\|U_s^f\|+[\mathcal M]_t^{1/2},
                  \qquad
      \Phi_\eta=x_\eta+e^{-c_0 M}.
$$
$c_0>0$ 可取小的固定常数。固定任意充分小的 $\varepsilon>0$，令 $n_0$ 相应地充分大。存在另一份连续 Hilbert 空间鞅 $\mathcal N$ 及固定常数 $C$，使任意 $a\le t_0\le t\le\tau_\eta$ 有
$$
\boxed{
 \begin{aligned}
     \|\mathcal F_t-\mathcal F_{t_0}\|
       +\|\mathcal N_t-\mathcal N_{t_0}\|
                   &\le\varepsilon\mathcal A_t+C\Phi_\eta,\\
     \big([\mathcal M]_t-[\mathcal M]_{t_0}\big)^{1/2}
                   &\le C\big([\mathcal N]_t-[\mathcal N]_{t_0}\big)^{1/2}
                                     +\varepsilon\mathcal A_t+C\Phi_\eta .
 \end{aligned}}                                                     \tag{8}
$$
常数 $C$ 可取与 $\varepsilon$ 无关。下面证明这个逐路径断言。

### 低阶插入

按[单列的分裂](single.md#单列的微分)计算 $N-\sqrt\lambda\nabla U$ 的积分平方和及全部漂移的前缀费用。现在从零阶起都用同一个权 $d_j''$，故不再单独区分余下表为零阶的情形。两项费用在 $a$ 至 $t$ 的总量至多
$$
                         \varepsilon\mathcal A_t+C\Phi_\eta .       \tag{9}
$$

具体地，$X$ 用 $x_\eta$，零次系数 $\bar v$ 用[长段的总能量停止 (3)](single.md#各项的停止与费用)。其余噪声插入的是 $D_1,D_2,R_3$ 的 Hilbert–Schmidt 矩阵。

* 对添入一到六枚槽后最大名次不超过 $2M$ 的全部选择，不用距离条件。[对称化费用](insert.md#对称化阶数及终点)至多 $C M^3 v_2^{-6}$。每份低阶矩阵都至少有一枚自由位置在 $\mathcal S$ 内，故按[长段的弱标号停止](single.md#低阶插入及附加噪声)，每项至少有 $C n^{-(1-\epsilon_0)\delta/2}$ 的局部因子，原有的 $n_0^{-d_2}$ 仍保留。细分宽度不足一格时用 $1/R\le1/n$。$3d<(1-\epsilon_0)\delta/2$，所以合计可取任意小的系数。此处乘 $U$ 本身时使用 $\mathcal A_t$，前缀收缩中乘 $N$ 时使用 $[\mathcal M]_t^{1/2}$。
* 对更大的名次档 $r$，若余下向量是 $U$，它的阶数至少 $r-6$。当时各元只读仍未过期的值，由 (6)，其范数至多 $C n^{Cm}2^{-r+6}$。因此此处即使不用距离限制，只付 $C r^3 v_2^{-6}$ 也足够。大名次部分从 $M$ 以上开始，求和至多 $e^{-c_0 M}$。

* 当余下向量是 $N+R_3 U$，其行平方和开根至多 $C\mathcal A_t+C\Phi_\eta$，因为 $R_3U$ 是上面已经处理的一份噪声插入。此时对大名次使用[前缀收缩 (4)](creation.md#与一份已有的噪声矩阵收缩)的第一份估计。在 $q=r^{-A/2}$ 的分块上，低阶因子没有预定标号，可用一枚区间限制，至少得到 $q^{\delta/2}$，故[大名次的求和](insert.md#求和)可直接使用。只余原有的 $n_0^{-d_2}$ 等负幂乘 $v_2^{-6}$，可使费用充分小。

这些计算都是在所用的时间区间以前完成，故 (9) 可在任意 $t$ 检验。取前缀分解时仍有[按输出阶分别切段](single.md#常数项及分段增量)的性质。这里没有用 $\mathcal A_t$ 的先验矩。

### 两类行

按[矩阵的近行证明](controller.md#继续上升的行)，在继续上升的行，主导数的积分平方和开根至多 $C v_2\mathcal A_t$。这是对单列的计算，冻结值本身在 Hilbert 空间中，所以不需作列三角截断。

终止的行只有 $j>M$。仿照[固定未来表](single.md#继续上升和固定未来表)，把 $\mathcal M$ 在每个终止段与对应行组上的增量作正交直和，得到 $\mathcal N$。该鞅的平方函数控制这些行上的原噪声平方函数，最高阶的行终点至多多付 $\sqrt{\mathrm e}$。

对任意子段 $[t_0,t]$，每份增量可以改成两个仍未过期的端点值之差，再减同一子段上的漂移。端点值按 (6) 付 $C n^{C m} 2^{-j}$，按每阶至多 $Cj^{A+2}$ 个段合计至多 $e^{-c_0 M}$，可再减小 $c_0$。漂移已由 (9) 及其分段性质支付。于是 $\mathcal N$ 的任一增量和 $\mathcal F$ 的增量有 (8) 第一行的上界。结合近行及 (9) 也得第二行。需要时先在 (9) 取更小的系数。

## 初始高矩和余项的一阶矩

给定任一充分大的固定 $p$，在 (8) 中预先将 $\varepsilon$ 取充分小。记 $A_\eta=\mathcal A_{\tau_\eta}$。则
$$
      \boxed{\quad
         \mathbb E_*(A_\eta-y)_+
               \le C_p \left(z_\eta^p y^{1-p}
                                       +\mathbb E_*\Phi_\eta\right)
                    \qquad (y>0).
                    \quad}                                        \tag{10}
$$
这一估计只在 $z_\eta$ 上使用 $p$ 次幂，因而可将附加噪声的误差按 (5) 相加。

事实上取 $x\ge z_\eta$，在 $\mathcal A$ 首次达到 $x$ 时重新开始，记该时刻为 $\sigma_x$。在 $A_\eta>2x$ 且 $\Phi_\eta\le\varepsilon x$ 的轨迹上，考虑从 $\sigma_x$ 到首次达到 $2x$ 的时间。此前 $\mathcal N$ 的增量一直在半径 $C'\varepsilon x$ 的球内。

给定 $\sigma_x$ 时的资料，在 $\mathcal N$ 增量离开半径 $2C'\varepsilon x$ 的球时停止。由 Hilbert 空间的鞅等距，在要求的轨迹上，除去条件概率 $O(\varepsilon)$，其新增平方函数开根至多 $\sqrt\varepsilon x$。于是 (8) 第二行给出 $\mathcal M$ 新增平方函数开根至多 $C''\sqrt\varepsilon x$。再在这一平方函数达到两倍门槛时停止，用鞅极大不等式，除去条件概率 $O(\varepsilon)$，$\mathcal M$ 的最大增量至多 $x/4$。连同 (8) 的漂移及 $\mathcal A$ 定义中的上确界与平方根，$\mathcal A$ 无法从 $x$ 增至 $2x$。所有用于概率上界的鞅都在适应的门槛上停止，$\Phi_\eta$ 的大小只在最后检验。

故 $\varepsilon$ 充分小时，
$$
       \Pr_*(A_\eta>2x)
             \le 2^{-p-2}\Pr_*(A_\eta\ge x)
                        +\Pr_*(\Phi_\eta>\varepsilon x)
                                  \qquad(x\ge z_\eta).
$$
先对 $x\ge0$ 积分，补上 $x<z_\eta$ 的部分，得
$\mathbb E_* A_\eta\le C_p(z_\eta+\mathbb E_*\Phi_\eta)$。再对 $x\ge y\ge z_\eta$ 积分，若 $I(y)=\mathbb E_*(A_\eta-y)_+$，即有
$$
              I(2y)\le 2^{-p-1} I(y)+C_p\mathbb E_*\Phi_\eta.
$$
按二进迭代得到 (10)，初值为零时从任意正起点向下取极限。

### 合计

取 $t=n^{-c m/2}/2$，将 $t$ 在各份 $\eta$ 上按 $z_\eta$ 的比例分配，记为 $y_\eta$。若 $z_\eta=0$，直接按 (10) 的极限取 $y_\eta=0$。则由 (7) 和 (10)，
$$
     \mathbb E_*\left(\sum_\eta A_\eta-t\right)_+
          \le C_p t^{1-p}\left(\sum_\eta z_\eta\right)^p
                              + C_p\sum_\eta\mathbb E_*\Phi_\eta
          \le C_p t^{1-p}(3 n^{-cm})^p+ C_p e^{-n^\alpha/4}.
$$
用 Markov，右端除以 $t$ 后在固定的 $p$ 充分大时足以对全部读数求并。未提前停止时，$U_s(0)$ 的模至多是 $A_\eta$，再乘 $\pi_s\le1$，即得 (3)。事件只用观察资料到公共停时 $\sigma$，且 $\pi_\sigma\ge1/2$。由贝叶斯公式，从 $\Pr_*$ 回到原实际后验只须多付二倍。

本证明保留了按许多格子相加的形式。不过对[低次数失败仍保留小权的构造](../slow/soft.md)，可以使用更简单的情形，不需要这些格子。

## 只保留较高次数的试验

在[软保留权](../slow/soft.md#筛选的定义)下，可对短段的实际应用取消低次数试验的全部格子指标。这里给出 (1)–(3) 的相应版本。

令试验次数为 $j$，每个次数的试验数至多 $Cj^{D_0}$，失败概率上界为 $e^{-j^\omega}$，失败时保留权 $e^{-j^3}$。选择
$$
        0<\epsilon<\frac{d}{2(D_0+4)},\qquad
                  0<\beta<\alpha<\frac{\epsilon\omega}{4} .
$$
如有需要再缩小 $\alpha$ 使其小于 $d$。以 $g^{\rm h}_s$ 表只将 $j>n^\epsilon$ 的试验因子相乘所得的非增权。于是
$$
       g_s^{\rm h}\le D_n g_s,\qquad
           -dg_s^{\rm h}\le D_n(-dg_s),\qquad
            D_n=\exp(C n^{\epsilon(D_0+4)})=\exp(o(M)).             \tag{11}
$$
确实低次数部分始终不小于 $1/D_n$ 且非增，故在每个区间上，高次数部分的减少量乘 $1/D_n$ 不大于总权的减少量。包括各份在同一时刻发生跳动也成立。

只取一份已知 $\mathcal D,\mathcal Y_a$ 后确定的 $\eta$，可恒为一。对 $H$ 仍要求所给条件失败概率及读数的截断，但把 (1) 中的支配条件换为
$$
          \eta E_\nu[\mathbf1_H\mid\mathcal D,\mathcal Y_s]
                              \le \eta g_s^{\rm h}.
$$
这允许使用未在 $\mathcal D$ 中预先揭示的独立均匀变量。

例如，$H$ 可取高次数试验的终时通过事件，再与一切读数因子的截幅事件相交。仅由试验引起的未通过概率至多 $e^{-n^{\epsilon\omega/2}}$，故除去起始资料中同样的指数小概率，条件失败概率可取 $e^{-2n^\alpha}$。该试验可用长段的原有辅助种子，也可另抽种子。

此时只要 (2) 对这一份 $\eta$ 成立，(3) 仍成立。证明所需的变化仅有以下几处。

* 将[分格矩阵](subset.md)的分子从 $\eta g_s$ 换为 $\eta g_s^{\rm h}$，分母 $\pi_s$ 以及全部 $T_s,R_b,D_b,\bar v$ 不动。该页微分相同，纯筛选为 $\eta(-dg_s^{\rm h})$ 对应的项。起点的 $a_\eta$ 仍可用 $2E_a\eta$ 计算。大于 $M$ 的起点矩阵、远开行的支配矩阵和相应的纯筛选项由 (11) 只比原来的上界多付 $D_n$。这些项均有两份 $2^{-j}$，$j>M$，故原证明只须改小指数常数。特别该页 (1) 的线性估计不变。
* 在 (5) 的证明中使用这张新矩阵，因 (11) 以前的支配条件已经用 $g_s^{\rm h}$ 写出，所以此处不多付 $D_n$。这正是把高次数试验的失败率与低次数试验的权分开使用的地方。
* 在 (6) 中使用长段原有矩阵，右侧多乘 $D_n$。但凡使用 (6) 的地方，执行的都是 $M$ 以上的截断，$D_n$ 再次由 $2^{-M}$ 支付。

因此对于这份 $\eta$ 可从 $a$ 一直跟踪至 $b$，不需要在任一低次数试验的删除时刻中断。
