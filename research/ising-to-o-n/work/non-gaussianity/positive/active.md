# 在每个位置自己的报告时段比较筛选前后的开关

**研究推导，待复核。** 对三维最近邻球面模型 $N=3,4$ 的[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，这里给出[快纪录的磁四阶亏损](finish.md#命题)的较短推导。只在一份固定比例的测量薄层上使用[矩阵和单列的共同停止](single.md#结论)。顺序时钟的伴随估计允许测试依赖未来噪声的读数，因此可以在真正启用每个位置时，直接把两枚开关的预测变化转回实际后验。这一路不需要短段起点、额外高斯读数或按每一法向档作稀疏位置抽样。

## 结论及依赖

先取热力学极限，记 $z=s^1+\mathrm i s^2$，
$b_R^2=\mathbb E_\mu[z_{Re_1}^2\bar z_0^2]$。存在 $\epsilon_*>0$，使对 $1<\rho\le1+\epsilon_*$、$C_0<\infty$、任一非零非负光滑紧支体积窗 $\varphi$，有
$$
 \boxed{\qquad
     \liminf_{R\to\infty}
        \left(1-\tfrac13\mathbb E_\mu X_{f_R}^4\right)>0
       \quad\text{沿 } b_l\le C_0(R/l)^\rho b_R
                              \ (1\le l\le R)\text{ 的二进半径}.
         \qquad}                                                   \tag{1}
$$
$X=s^1$，$f_R$ 是 $\varphi(i/R)$ 除以单色标准差。若 $R^3 b_R$ 的上增长指数是二，就有无穷多这样的半径。

直接使用下列结果。

* [实心盒和同侧的磁窗](../discovery/front.md#逐面测量)、[两个开关及一份时钟](../cascade/switch.md)和[顺序时钟的伴随估计](../discovery/tilt/clock.md#伴随估计)。
* [整段的共同停止](single.md)，包括[条件漂移](change.md)、[两侧校正](companion.md)、[矩阵递进](controller.md)及其静态输入。保留权只需使用[原图的递减指示](companion.md#保留过程)。这里的初始条件、真面及终止处分别使用[初始低阶](../slow/start.md)、[终止处的合计](../slow/junction.md)及[空带的公共上界](../slow/cap.md)。
* 在一份额外读数上使用[低阶插入的收缩](insert.md)、[单列的分段费用](single.md#常数项及分段增量)及[随机终点](phase.md#每一份表自己的终点)。

以下只需选择一次 $n$ 为充分大的常数，随后让二进半径 $R$ 趋于无穷。所有关于 $n$ 的估计都要求在 $R\ge n$ 时一致，不用任何 $R$ 关于 $n$ 的上界。

## 时钟的对偶读数

考虑[两个开关](../cascade/switch.md#两个相反方向的开关)的联合先验 $\nu$，未给出开关。写 $E_t$ 为给定真实报告至 $t$ 的条件期望，$\lambda_i$ 为报告 $q_i$ 的速率，$C_{ij}(t)$ 为 $q_i,q_j$ 的后验协方差，始终逐项非负。每个位置只在自己的一单位时段内活跃，活动组为 $J_t$。设

$$
                    \lambda_i(t)\sum_j C_{ij}(t)\le C\tau ,
$$
和在整个测量集 $I$ 上。则对任意平方可积随机量 $F$，
$$
   \boxed{\quad
       \mathbb E_\nu\int\sum_{i\in J_t}\lambda_i(t)
                  |E_t[F(q_i-E_t q_i)]|^2\,dt
                              \le C\tau \mathbb E_\nu |F|^2.
          \quad}                                                   \tag{2}
$$
特别，$F$ 可以同时使用整张原图及全部未来观察。这里没有说这份任意 $F$ 的创新系数就是它与 $q_i$ 的协方差。

确实给定任一平方可积的可预测表 $x_i(t)$，令
$$
              V_x=\int\sum_{i\in J_t} x_i(t)\sqrt{\lambda_i(t)}
                                             (q_i-E_t q_i)\,dt.
$$
[伴随估计的证明](../discovery/tilt/clock.md#伴随估计)在 $w_i=1$ 时给出
$\mathbb E_\nu V_x^2\le C\tau\,\mathbb E_\nu\int\sum_i x_i(t)^2dt$。具体地，先在双积分中给定较晚时刻的资料，两个中心化信号的乘积在该步留下该时刻的条件协方差。再用 $2|ab|\le a^2+b^2$，将较早一项的协方差以超鞅性带回较早时刻。每一枚位置所分配的另一个时间积分至多为一。于是由时钟的行和限制得到这一上界。

只需写
$$
          \mathbb E_\nu F V_x=\mathbb E_\nu\int\sum_i
              x_i(t)\sqrt{\lambda_i(t)} E_t[F(q_i-E_t q_i)]\,dt
$$
并取对偶，即得 (2)。所用条件期望可取可预测版本，因在实际观察滤过下，任一固定终值的条件期望均有连续版本。

### 对照两个后验

取 $0\le T\le1$ 为开关之一，令 $G$ 为任一联合事件，$\pi_t=E_t\mathbf1_G$，写
$$
        c_i(t)=\operatorname{Cov}_t(T,q_i),\qquad
        c_i^G(t)=\operatorname{Cov}_t^G(T,q_i).
$$
第二项在条件于 $G$ 的后验上计算。记
$e_i(F)=E_t[F(q_i-E_t q_i)]$。则
$$
      \pi_t c_i^G(t)=c_i(t)-e_i(T\mathbf1_{G^c})
                                     +(E_t^G T)e_i(\mathbf1_{G^c}).
                                                                    \tag{3}
$$
这是直接展开协方差。因此 (2) 使右侧的两份误差在积分平方和的期望中总共至多付 $C\tau\nu(G^c)$。还可在等式两侧乘任一指示后使用该误差上界。比较的是 $\pi_t c_i^G$ 与 $c_i$，故不必估计 $1/\pi_t$ 乘原图协方差的积分。

初始时没有报告。若原先验协方差的行和至多 $CY$，其中 $Y=R^3b_R^2$，则同一对偶计算直接给
$$
            \sum_i |e_i(F)|^2\big|_{t=0}
                           \le CY\,\mathbb E_\nu F^2 .
$$

确实对任一单位方向的中心化线性量，用行和上界和 Cauchy 即可。初时的 (3) 从而给出
$$
       \sum_i |\pi_0 c_i^G(0)-c_i(0)|^2\le C Y\nu(G^c).             \tag{4}
$$

## 在保留概率下的动态

取[同侧磁窗](../discovery/front.md#逐面测量)并把其测量盒限制为第一坐标宽度可比 $R n^{-a}$ 的长方体 $I$，$a=1/2$，两个切向宽度仍可比 $R$。保留整个长方体，不需要内部空带。用[开关时钟 (2)](../cascade/switch.md#一份时钟)，例如取该处的 $p=1$。当前报告可预测，时钟分母一次均值一致有界。其 (1) 的初值及全盒行和不变，特别
$$
          c_i(0)\ge c_* b_R,\qquad
          \mathbb E_\nu\int_{i\in J_t}\lambda_i(t)\,dt
                               \ge c_* \tau/Y
                                         \quad(i\in I),            \tag{5}
$$
可缩小 $c_*>0$，它与 $n$ 无关。第二式用分母一次均值及 Jensen 即得。对归一化信号 $Q_i=q_i/\sqrt Y$ 的速率为 $\theta_i=Y\lambda_i\le\tau$。下文 $Q_i$ 只指这一信号。

在 $\nu$ 上使用[长段递进](single.md)，初始资料为空，两个开关均不预先给出。其所需的时钟条件由同一份[按块行和](../cascade/switch.md#一份时钟)满足，测量盒至磁窗的间隙为 $R$ 的固定正倍，故起点条件也已满足。

取所引页的停止概率阶数至少 $20$。令 $\sigma$ 为相应的公共停时，未触发时取为时段末。则在 $\sigma$ 前及停止时 $\pi_t\ge1/2$，$\nu(G^c)\le e^{-L^\beta}$，$\beta>0$ 固定。至 $t\wedge\sigma$ 的所有矩阵停止上界都是确定的，$\nu$ 下提前触发的总概率为 $O(n^{-20})$。本节在条件于 $G$ 的概率下计算，记外部期望为 $\mathbb E^G$。

设 $W_j$ 为[三阶校正的导数](companion.md#两侧各一份校正)，取
$$
       B_t(z)=E_t^G[T\,\mathcal W_t(z)],\qquad
            B_{j,t}=E_t^G[T W_j],\qquad
            B_{1,t}(i)=c_i^G(t)/\sqrt Y .
$$
固定半径 $u=n^{-\gamma}$，其余参数和 $v_0=u/4$ 均用[共同停止](single.md#结论)的选择。取加权冻结向量
$$
       Z_{j,t}(\mathbf x,r)
          =\frac{\sqrt{\rho_j(\mathbf x)}}
                         {\sqrt{j!}\,u^j}
                           B_{j,t\wedge r\wedge\sigma}(\mathbf x)
                                             \quad (0\le j\le J).
$$
各个槽表的终点变量 $r$ 用[随机终点](phase.md#每一份表自己的终点)的概率测度积分。令 $Z_t$ 为对应的整份直和向量。

下文证明对任意预定 $P_0>0$ 有
$$
        \boxed{\qquad
          \mathbb E^G\sup_t\|Z_t-Z_0\|^2
                              \le C_{P_0}(\tau+n^{-P_0}).
                \qquad}                                           \tag{6}
$$

### 当前矩阵支配

设 $P_t$ 为尚未过期的终点投影。$T$ 有界，故由[保留概率的二阶比较 (1)](companion.md#保留过程)及条件 Cauchy，有
$$
       (P_t Z_t)(P_t Z_t)^*
              \preccurlyeq \Theta P_t A_t P_t\Theta,\qquad
                     \Theta|_j=(v_0/u)^j .
$$
$A_t$ 为整段的加权 Gram 矩阵。故 $P_tZ_t$ 的外积有共同的 $S_4$ 有界支配，范数至多固定常数。在 $t=0$ 特别有 $\|Z_0\|\le C$。在[固定终止行](controller.md#有空带的子段)的每一份 $U_{j,b}$ 上还确定地有
$$
                       \|U_{j,b}Z_t\|
                            \le C 4^{-j} j^{-0.02j}
                                  \qquad (t\in b,\ t\le\sigma).    \tag{7}
$$

### 速率在低阶项中保留的幂

沿用[单列微分 (5)](single.md#单列的微分)，把其中的 $b$ 改为 $B$，补入
$$
                  \Xi(z)=E_t^G[\chi\,T\,\mathcal W_t(z)] .
$$
于是
$$
 \begin{aligned}
     h_B&=\sqrt\theta\,\nabla B+\Xi-(D_1+D_2+R_3)B,\\
     dB&=h_B\cdot dW-
                  \left[R\cdot(h_B+R_3 B)
                         +\tfrac12(R_2^2-R_3^2)B\right]dt .
 \end{aligned}
$$
$D_1,D_2,R_3$ 的含义与该处一致，$R$ 在这个公式里为 $R_1+R_2+R_3$。

$T$ 使用开关，即给出整个原图后就已知。[单列的误差 (4)](single.md#低阶插入及附加噪声)对 $\Xi$ 仍成立，因插入 $|T|\le1$ 不增大任意方向的条件二阶矩。对所有 $j$ 的归一化积分平方和开根合计至多 $C e^{-L^\beta/4}$。$D_1,D_2,D_3$ 的相应行矩阵也有这一小量乘区间弱标号费用。

对 $R_b$ 中 $\sqrt\theta\, K_{b+1}^G$ 的热项，保留下述更强的确定上界。若自由槽中指定一枚限在 $I'$，记 $c_0(I')=w(I')^{\delta/2}$，无标号时取一。
$$
 \begin{array}{ll}
   C\sqrt\tau\, n^{-d_2} c_0(I')& b=1,\ S_4,\\
   C\sqrt\tau\, n^{-d_3} c_0(I')& b=2,\ S_4,\\
   C\sqrt\tau\, n^{-d_4} c_0(I')& b=3,\ S_2 .
 \end{array}                                                       \tag{8}
$$
二次多项式中减去热零场核 $\sqrt\theta K_3^\mu$ 后，还能用 $S_2$。前两行直接在[相位行的截断](../slow/triangle.md#各时刻的冻结表)中把 $\sqrt{\theta_i}$ 的上界一换成 $\sqrt\tau$，再用[单列的低阶停止 (2)](single.md#结论)。第三行没有从总 $V_{I'}$ 门槛丢掉速率。确实 $K_4^G$ 等于不带 $T$ 时的四阶校正向量，使用[补上一枚活动位置](controller.md#继续上升的行)时也可保留 $\sqrt\tau$。

具体地，用所引单列归一化的四阶冻结向量提取当前行，按三枚未标号槽分摊，得到的上界至多为
$C\sqrt\tau\, n^{-d_4}\sqrt{4!}\,u^4 c_0(I')$。这给出 (8) 的最后一行。对静态三阶的分块估计也保留同一 $\sqrt\tau$，由[三阶静态部分](creation.md#三阶静态部分)可知。

### 对全部阶数求和

记
$$
 \begin{aligned}
     Z_t&=Z_0+M_t+F_t,\\
     A&=\sup_t\|Z_t\|,\qquad
     H=\left(\int_0^\sigma\sum_i\|h_{B,i}^{\,f}(t)\|^2dt\right)^{1/2},
 \end{aligned}
$$
上标 $f$ 表按 $Z$ 的权处理各阶导数并限制到 $r\ge t$，$M$ 为对应的 Hilbert 空间鞅，$F$ 为漂移。令 $\varepsilon=\sqrt\tau+n^{-P_0}$。有以下逐路径估计。

* 扣去 $\sqrt\theta\nabla B$ 后，$h_B$ 的积分平方和开根至多 $C_{P_0}\varepsilon$。
* 漂移 $F_t$ 的[分段增量费用](single.md#常数项及分段增量)至多 $C_{P_0}\varepsilon(1+H)$。特别它也支配 $\sup_t\|F_t\|$。

为避免在此处假定冻结向量已经有界，说明两项的证明。和[单列的插入](single.md#余下阶数为正)一样用[添槽及名次求和](insert.md#对称化阶数及终点)，只需无标号情形。

1. 对同侧添入的噪声，使用 (8) 的 $S_2$ 因子与当前向量 $P_t Z_t$。若在大名次上再作固定槽对的区间分块，低阶因子取单块最大，向量分块的 $\ell^8$ 费用由当前外积的公共支配给出。对于 $R_2^2,R_3^2$ 同侧乘积，直接用[两份添入 (5)](creation.md#两份低阶张量同时添入)，包括静态三阶的版本。这些项不含 $A$ 或 $H$。
2. 对 $R\cdot(h_B+R_3 B)$，使用[前缀收缩 (4)](creation.md#与一份已有的噪声矩阵收缩)，低阶矩阵可直接取单块最大，第二份向量的行平方和开根至多 $H+C_{P_0}\varepsilon$，因 $R_3 B$ 已按第一步估计。
3. 各阶包括零阶都使用相同的 $1/(\sqrt{j!}\,u^j)$ 权，故不需要额外乘 $n^{d_4}$。每个低阶因子在上述估计中都可用共同的 $C n^{-h/10}(\sqrt\tau+e^{-L^\beta/8})$，其中 $h$ 为[参数的最小余量](single.md#结论)，不是这里的鞅系数。乘上 $C L^3 u^{-6}$ 的费用后仍至多 $C_{P_0}\varepsilon$。这就是所述两项。按输出阶分别切段的性质由同一个前缀分解保持。

### 主导数

在[继续上升的行](controller.md#继续上升的行)，同样保留 $\sqrt\tau$，故主导数在这些行上的积分平方和开根至多
$$
                         C\sqrt\tau\,u A .
$$

对终止的行，[固定未来表的单列计算](single.md#继续上升和固定未来表)将每个终止段和阶数上的鞅增量投到 $U_{j,b}$ 内，按正交直和用鞅等距。其终值范数受每段两端的 $Z$ 及该段漂移支付。由 (7)，两端读数直接合计至多
$C\sum_{j\ge L} j^{A+2}4^{-j}\le C_{P_0} n^{-P_0}$。按段计的漂移总费用已在上一节给出。终止行为 $j=J$ 时，按一张面切成 $j$ 个小段，恢复该段其余终点只多付固定倍。因此
$$
            \|H\|_{L^2(\nu^G)}
                 \le C_{P_0}\varepsilon
                                (1+\|A\|_{L^2(\nu^G)}
                                      +\|H\|_{L^2(\nu^G)}).
$$
又由 Doob 及整段漂移界，
$$
     \left\|\sup_t\|Z_t-Z_0\|\right\|_{L^2(\nu^G)}
          \le 2\|H\|_{L^2(\nu^G)}
                   +C_{P_0}\varepsilon(1+\|H\|_{L^2(\nu^G)}).
$$
用 $\|Z_0\|\le C$，在 $n$ 大及 $\tau$ 小时合并吸收，得 (6)。在任一有限格盒上，活动行总数和最高次数有限，中心、读数的矩及停止后的附加漂移能量均有界，亦可先作局部化。

## 归回真实激活时刻

一枚槽自身的连续终点分布在活动时段上的密度至少 $\mathrm e^{-1}$。故读出 (6) 的一次项即有
$$
    \mathbb E^G\int_0^\sigma
         \sum_{i\in J_t}\frac{|c_i^G(t)-c_i^G(0)|^2}{Y}\,dt
                        \le C_{P_0} u^2(\tau+n^{-P_0}).
$$
左端在 $\nu$ 下至多增加两倍，因为被积量是当前资料可见的，且在停前 $\pi_t\ge1/2$。用 $\lambda_i\le\tau/Y$ 和 (2)–(4)，得到
$$
     \boxed{\quad
       \mathbb E_\nu\int_0^\sigma\sum_{i\in J_t}
              \lambda_i(t)
               \left|c_i(t)-\frac{\pi_t}{\pi_0}c_i(0)\right|^2dt
       \le C_{P_0}\tau\big(\tau+n^{-P_0}+\nu(G^c)\big).
             \quad}                                                \tag{9}
$$
具体分解为 $c_i(t)-\pi_t c_i^G(t)$、$\pi_t(c_i^G(t)-c_i^G(0))$ 及
$(\pi_t/\pi_0)(\pi_0 c_i^G(0)-c_i(0))$。第三项使用每枚位置至多活动一个单位，第一项由伴随估计直接处理。该计算同时适用于两枚开关，所有停时及 $G$ 完全相同。

由 (5) 及提前停止概率，取 $n$ 充分大，
$$
       \mathbb E_\nu\int_0^\sigma\sum_{i\in J_t}\lambda_i(t)\,dt
                           \ge c\,|I|\tau/Y .
$$
两份开关协方差各自的比较量 $(\pi_t/\pi_0)c_i(0)$ 均至少为 $c_* b_R/2$。若两份 (9) 的点态误差均不超过 $c_* b_R/4$，则 $c_{Pi}(t)c_{Qi}(t)\ge c_*^2 b_R^2/16$。在其它情形，乘积仍非负，而误差平方之和至少为 $c_*^2 b_R^2/16$。另一方面，开关间的协方差非负，其总漂移由[初始磁亏损](../cascade/switch.md#两个相反方向的开关)支付。写 $D=de(1-\mathbb E_\mu X_f^4/3)$，合并即得
$$
 \begin{aligned}
    C D
      &\ge \mathbb E_\nu\int_0^\sigma\sum_{i\in J_t}
                       \lambda_i(t)c_{Pi}(t)c_{Qi}(t)\,dt\\
      &\ge c \tau n^{-a}
               - C_{P_0}\tau(\tau+n^{-P_0}+\nu(G^c)).
 \end{aligned}
$$
第二行用 $|I|\gtrsim R^3 n^{-a}$。先取 $P_0=10$，再固定 $n$ 充分大，最后固定一个足够小的正 $\tau$，便有与 $R$ 无关的正下界。用[同侧盒的缩放与受控子窗](../discovery/front.md#逐面测量)转到 $\varphi$，证明 (1)。这仍是一项指定二荷纪录上的研究推导。
