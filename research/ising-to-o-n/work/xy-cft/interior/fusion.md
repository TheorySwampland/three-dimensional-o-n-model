# 真二荷体窗附带普通同号腿的镜面上界

**原格与极限推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。记
$$
  a_t^2=E_\infty z_0\bar z_{t e_1},\qquad
  b_t^2=E_\infty z_0^2\bar z_{t e_1}^2,\qquad
  \alpha=D_2-2\Delta,\qquad 1<2\Delta<D_2<3/2 .
$$
$a_t,b_t$ 的正规变化指数为 $-\Delta,-D_2$，见[真二荷识别](../pole/harmonic.md)和[严格上端](../endpoint/coincidence.md)。$p_k$ 是[同号磁团主幂](../multiplication/exponent.md)。这里始终先固定倍率，再令格步数趋于无穷。

## 一座附带普通腿的标记窗

写 $Q_t=[-t,t]^3\cap\mathbb Z^3$，
$$
       Y_t=\frac1{|Q_t|b_t}\sum_{x\in Q_t} z_x^2,\qquad
       Z_t=\frac1{|Q_t|a_t}\sum_{x\in 4te_1+Q_t} z_x,\qquad
       F_{j,t}=Y_t Z_t^j .
$$
$Y_t$ 中每项的两根腿严格同位。以 $\vartheta_h$ 表关于 $x_1=h$ 的空间反射。任意固定 $j\ge0$，对充分大的固定 $K$ 有
$$
  \boxed{\begin{aligned}
       \limsup_{t\to\infty}
          \big(E_\infty F_{j,t}
                   \vartheta_{\lfloor Kt\rfloor}\overline{F_{j,t}}\big)^{1/2}
                          &\le C_j K^{-p_{j+2}},\\
       \limsup_{t\to\infty}
          m_{\lfloor Kt\rfloor}(F_{j,t}) &\le C'_j K^{-p_{j+2}}.
  \end{aligned}}                                                    \tag{1}
$$
$m_R(F)=E^{\rm free}_{Q_{4R}}|E[F\mid\partial Q_R]|$。同一上界适用于完整邻域中的任意铁磁续接，只须保持[若干分离盒 (1)](../screen/period.md#单镜范数给周期二点及任意远端铁磁续接的上界)的几何。所得指数是可见磁团的 $p_{j+2}$。直接把同位的两腿当成两枚普通腿使用[同号宽度比较](../twoleg/width.md)，会多出无界的 $a_t^2/b_t$。

## 近对在体积上求和

以下连续场 $Z$ 取复二点 $|x-y|_2^{-2\Delta}$，$Y$ 按[真二荷 (1)–(2)](../pole/harmonic.md#结论)定标。$Q$ 是连续单位立方体 $[-1,1]^3$。取非负光滑概率密度 $\varphi$ 支在单位球内，$\varphi_{\epsilon,x}(y)=\epsilon^{-3}\varphi((y-x)/\epsilon)$。写
$$
  W_\epsilon(x)=
    c_\varphi^{-1}\epsilon^{-\alpha} Z(\varphi_{\epsilon,x})^2,
  \qquad c_\varphi=\sqrt{c_2}\iint |u-v|_2^\alpha
                                       \varphi(u)\varphi(v)\,du\,dv ,
  \qquad
  Y_\epsilon^{\rm av}=\frac1{|Q|}\int_Q W_\epsilon(x)\,dx .
$$
$c_2>0$ 是真二荷识别中的常数。先证对每个有限 $p\ge1$，
$$
       \sup_{0<\epsilon<1/10}\|Y_\epsilon^{\rm av}\|_p
             +\sup_{t\ge1}\|Y_t\|_{p,\infty}<\infty .               \tag{2}
$$
后一项指全格真空的 $p$ 阶范数。

取偶整数 $m\ge2$。展开 $m$ 个带任意共轭选择的 $W_\epsilon(x_i)$，中心 $x_i\in Q$。令
$$
          r_i=\min\{1,\ \min_{k\ne i}|x_i-x_k|_\infty\}.
$$
对 $r_i\ge C_0\epsilon$ 的各点，以格步数 $t$ 实现原格近对，给出以 $[tx_i]$ 为心、半径 $\lfloor t r_i/8\rfloor$ 的真壳。$C_0$ 取固定充分大，这些壳互离，也同其余小窗分离。由[两根的真预测 (1)](../witten/pair.md#结论)，对一座窗内的每对标签，条件预测的 $m$ 阶范数上界为
$$
            C_m\,\frac{a_h^2}{b_h}\, b_{\lfloor t r_i/16\rfloor},
             \qquad h=1\vee\text{两标签最大模间距}.
$$
可先在第一枚标签为心的内壳上预测，再向外取条件期望。$h\le 3\epsilon t$ 时 $a_h^2/b_h\lesssim a_{\lfloor\epsilon t\rfloor}^2/b_{\lfloor\epsilon t\rfloor}$，因该比值有正的正规变化指数。乘上 $\epsilon^{-\alpha}/a_t^2$，先固定各距离和 $\epsilon$ 送 $t\to\infty$，上极限至多 $C_m r_i^{-D_2}$。对 $r_i<C_0\epsilon$ 的位置只用全格 Wick 及二点可积，原窗归一后的 $m$ 阶范数上极限至多 $C_m\epsilon^{-D_2}$。由给壳后的条件独立和 Hölder，W 的固定窗矩收敛给出
$$
            \left|E\prod_{i=1}^m W_\epsilon(x_i)^{\pm}\right|
                             \le C_m\prod_i r_i^{-D_2},             \tag{3}
$$
其中负号表示共轭。等点只在零体积集合内。

说明可积性。把各 $r_i^{-D_2}$ 上盖为 $1+\sum_{k\ne i}|x_i-x_k|_\infty^{-D_2}$。展开中每点至多一条出边，先积分没有入边的叶点，所付一致有界。余下是若干有向圈，二点圈用 $2D_2<3$，更长的圈先在一点用 Cauchy 对两条邻边积分，余下是链。故 (3) 可积。对 $Y_t$ 本身同样使用 (3) 的原格版本，位置用 $i/t$，$r_i$ 下截在 $1/t$，取 $D_2<\rho<3/2$ 代替 $D_2$。当 $t r_i$ 有界时只须用 $1/b_t\lesssim t^\rho$，否则用同位预测及正规变化。上述积分换成规范化格点和，界仍一致，得 (2)。

## 把所有近对放到同一个伸缩展开

写 $Z_U$ 为 $4e_1+Q$ 上的普通复磁平均。令 $F_\epsilon=Y_\epsilon^{\rm av}Z_U^j$，$k=j+2$。由 (2) 及复 Wick，$F_\epsilon$ 在任一固定 $L^p$ 中一致有界。它只用固定有界区域中的磁场。先问
$$
                  E[F_\epsilon\vartheta_K\overline F_\eta]
$$
关于 $K$ 的衰减。两端点裂的宽度 $\epsilon,\eta$ 可任意且互不相关。

记 $D_a$ 为真磁场的伸缩作用，即在点式中把 $Z(x)$ 换成 $a^\Delta Z(ax)$。取 $b=256$，固定充分大的整镜距 $d$。按[两个端独立伸缩](../multiplication/lower.md#两端独立伸缩)的做法，考虑
$$
    H_{n,m}=E[(D_{b^{-n}} F_\epsilon)
                    \vartheta_d\overline{D_{b^{-m}}F_\eta}]
                         \qquad(n,m\ge0).
$$
可先以固定倍率把两端的支撑缩入单位球并相应调整 $d$。固定 $\epsilon,\eta>0$ 时，两端分别是 $k$ 枚同号普通腿的非负平均乘固定常数。在第一个端点单独缩小时，由平面反射 Cauchy、[同号位置上界 (1)](../twoleg/width.md#一根内腿)和[磁团的双向常数 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)，有
$$
                 H_{n,m}\le C_{\epsilon,\eta,j} b^{-n p_k}.
$$
这里只需把各自的同号标签放到固定稍大的窗上作上界，再用该窗的镜面范数。也可直接把 $F_\epsilon$ 的有界联合位置密度按 $\epsilon$ 付费，上盖为一座较大立方体上 $k$ 个独立均匀标签。对应的原格比较先取每个固定几何的极限。交换两端也成立。此处的常数仍可能随点裂宽度发散。

在 $2<p<\infty$ 的真场双线性算子范数中用[离散伸缩展开 (1)](../separated/spectrum.md#直接插值行列式)。对任意小的余项指数 $\delta$，各端分别只用有限多个公共根和公共次数。固定另一端后，模大于 $b^{-p_k}$ 的项及模恰为 $b^{-p_k}$ 而次数为正的项都由上面的单端界排除。不同相位用有限 Vandermonde 矩阵分离。这个排除只在各 $\epsilon,\eta$ 固定时做，留下系数的界以及余项的界则由 (2) 在所有 $\epsilon,\eta,n,m$ 上统一。按[多端移位消根 (7)](../smoothing/hankel.md#多个彼此分离的小端)即有
$$
                  |H_{n,m}|\le C_j b^{-(n+m)p_k}.                  \tag{4}
$$
具体地，取 $\delta<b^{-2p_k}$，在 $n$ 方向以保留下的公共根构成移位多项式作差。误差由 $C\delta^n$ 控制，且在 $m$ 方向仍有上述统一单端界 $C b^{-m p_k}$。在 $m$ 方向也作差，两重差至多为 $C\min(\delta^n,\delta^m)$，可按两指标的几何平均上盖。分别解回递推时，用单端界处理有限初项；模恰为 $b^{-p_k}$ 的根都是单根，故无次数损失。取 $m=n$ 并作整体伸缩，得 $K=d b^n$ 时所需的平方幂。$\epsilon=\eta$ 时由平面转移的范数单调性补齐一切实倍率，两端不同再取 Cauchy。

## 送到真同位标记

对于每个固定充分大的 $K$ 有
$$
   \lim_{t\to\infty}
          E_\infty[F_{j,t}\vartheta_{\lfloor Kt\rfloor}
                                               \overline{F_{j,t}}]
       =\lim_{\eta\downarrow0}\lim_{\epsilon\downarrow0}
                    E[F_\epsilon\vartheta_K\overline{F_\eta}].       \tag{5}
$$
说明极限和平均。每端的真二荷与普通窗在第一轴上有固定间隙。普通窗内的同号标签可以相近。将真二荷或点裂对预测到自身固定小比例的壳，左右两团的普通窗也各有分离的壳。真二荷用[同位预测](../witten/pair.md#结论)付 $C b_t$，普通窗的 $j$ 枚各付 $C a_t$，因给出壳后的同号矩由[全正预测](../crown.md#正场中的实际配对)及普通一臂上盖。点裂对若是两枚定点，乘 $\epsilon^{-\alpha}/a_t^2$ 后按 (3) 前的证明在极限中付固定常数。故可按所有所用位置作支配收敛，忽略同号标签相等的连续零集。左端在相离位置由[一、二荷全列](../pole/harmonic.md#结论)收敛。

对右端先送左边的一对。真二荷识别中的反射空间等式适用，因为可在该窗与 $4e_1+Q$ 间取分离面，其余所有标签在另一侧。两枚点的实际间距给出因子 $\sqrt{c_2}|u-v|_2^\alpha$，对 $\varphi(u)\varphi(v)$ 平均正好消去 $c_\varphi$。再从另一端取分离面，同样送第二对。这就证明 (5)。由 (4) 得 (1) 第一行。

第二行沿[单镜到整壳 (1)](../screen/period.md#单镜范数给周期二点及任意远端铁磁续接的上界)取起始半径 $8t$ 和任意幂 $A>p_k$。起始壳预测的一阶范数一致有界，例如展开 $|F_{j,t}|^2$，每项为非负系数乘荷矩，故自由小盒上界可补至全格，再用 (2) 及复 Wick。$16t$ 至 $Kt$ 的镜距按二进分档，每档用最短镜面范数，先固定 $K$ 时只有有限档。第一行给出
$$
             \max_{16t\le h\le Kt}(h/(Kt))^A
                 \big(E_\infty F_{j,t}\vartheta_h
                          \overline{F_{j,t}}\big)^{1/2}
             \ \le\ C_j K^{-p_k}+o_K(1)
$$
其中 $o_K(1)$ 在固定 $K$ 时随 $t\to\infty$ 消失。这证明第二行。(1) 也允许 $K$ 在每条原格列上趋于一个预定固定的充分大倍率，按同一分档即可。未得 $K$ 随 $t$ 任意增大时的联合上界。
