# 假设中间温区内的整片边观测

取三维最近邻单位圆铁磁的自由立方盒热力学极限。假定存在
$$
                 \beta_\chi<a<b<\beta_m.
$$
取足够小的常数 $\epsilon>0$，使 $[a-\epsilon,b+\epsilon]$ 仍在该开区间内。下文 $\beta\in[a,b]$，普通边强度为 $\beta$，纵场 $h\ge0$ 直接加入指数。写 $G_\beta(x-y)$ 为零场点积，$M_\beta(h)$ 为齐次正场磁化。推导待复核。

## 结果

下文构造一种固定的非平凡局部观测。给定全部自旋，各普通边独立给出记录，记录只根据这条边上的点积抽取。记录的全体分布记为 $\mathbb P$。对下列两种源 $A$ 分别用 $C_A$ 和 $c_A$ 表示读数及期望。

* 零场中取 $C_A=\cos(\theta_x-\theta_y)$，$c_A=G_\beta(x-y)$。
* 齐次正场中取 $C_A=\cos\theta_x$，$c_A=M_\beta(h)$。

在任意一组记录 $\mathcal F$ 上，有概率
$$
        \frac{d\mathbb P^A}{d\mathbb P}\Big|_{\mathcal F}
                       = \frac{\mathbb E[C_A\mid\mathcal F]}{c_A}.
$$
$C_A$ 自身可以变号，这里只用了观测后的条件均值非负。记 $D_\mathcal F$ 为 $\mathbb P^A$ 相对 $\mathbb P$ 在这些记录上的相对熵。以下区域中都允许**同时**读出全部边，包括无限多条。距离取格点最大范数，一条边到给定点集取两个端点的距离最小值。

* 零场，$R=|x-y|_\infty\ge2$，取 $0<\delta<1/2$，$\mathcal F$ 读距 $\{x,y\}$ 至少 $R^{1/2+\delta}$ 的普通边，则
$$
                 \boxed{\quad
     \int_a^b D_\mathcal F\,d\beta
                       \le C R^{-\delta}\log(2R).
                 \quad}                                            \tag{1}
$$
* 齐次正场，$0<h\le1/2$，取 $0<\delta\le4/15$，$\mathcal F$ 读距 $x$ 至少 $h^{-2/15-\delta}$ 的普通边，则
$$
                 \boxed{\quad
     \int_a^b D_\mathcal F\,d\beta
                     \le C h^\delta\log(2/h).
                 \quad}                                            \tag{2}
$$

因此对每一组预先指定的二进尺度零场端点，或正场 $h=2^{-n}$，几乎每个 $\beta$ 上，归一化条件均值依 $\mathbb P$ 的一阶绝对矩趋于一。还可在对应各组记录下作最大不等式，见末节。这两条结论并未识别给定**无噪声**边点积时的条件均值。

## 截停的径向观测

在每条边 $e=ij$ 上，独立取从零出发的二维标准布朗运动 $W_t$，在首次到达半径 $\epsilon$ 或时间 $\epsilon$ 时停止，以较早者为准。以 $\rho$ 记
$$
               (\tau,r)=(\text{停止时间},|W_\tau|)
$$
的分布。实际记录给定自旋后相对于 $\rho$ 的密度为
$$
        B_e(\tau,r)=e^{-\tau(1+C_e)}
                     I_0\big(r\sqrt{2(1+C_e)}\big),\qquad
             C_e=\cos(\theta_i-\theta_j).
                                                                         \tag{3}
$$
这里 $I_0(t)=\int e^{t\cos\phi}\,d\phi/(2\pi)$。由有界停时的指数鞅，相对于 $\rho$ 的积分是一。确实用 $s_i+s_j$ 作参数，$|s_i+s_j|^2=2(1+C_e)$，停止方向在给定时间、半径后仍均匀。同一补偿见[两段路径](../../embedding/defect.md#两段路径的补偿)及[固定时间的径向观测](../../ising-ii/rigid.md#一个精确的观测通道)。这里同时限制了时间和半径。$B_e$ 及其倒数有固定上界，记录非平凡，例如在 $r=\epsilon$ 的支撑段上改变 $\tau$ 时，两次密度之比对 $C_e$ 严格单调。

给定此记录等于将原键改为 $\beta-\tau$，另经一个新圆自旋加上两条强度均为 $r$ 的边，并乘一个无关常数。对原图上的任意余弦荷读数，给出任何多条有限记录后，条件均值均夹在全图常数耦合 $\beta-\epsilon$ 和 $\beta+\epsilon$ 的读数间。下界舍去全部旁路。上界将每条旁路的中间点与一端用趋于无穷的铁磁边合并，旁路只留下至多 $\epsilon$ 的直接增量。比较均用 Ginibre，正场作为通向共同鬼点的非负边不作改变。给定无限组记录时按单调增加的有限信息取条件期望极限，亦有上述界。

$\rho$ 支撑在 $\{r=\epsilon\}$ 与 $\{\tau=\epsilon\}$ 两段上，它们的并在“$\tau$ 减小、$r$ 增大”的顺序下为全序。每条记录向上改变，对应图上的两类边都只会增强。所有有限组记录在 $\mathbb P$ 下正关联。事实上相对于 $\rho$ 的乘积，其联合密度等于改图配分比乘各边的 $e^{-\tau}$。两处记录分别向上改变，对数配分函数的混合差非负，等于对两组新强度作积分的键能协方差之和。因而密度满足格条件，得到正关联。亦可用归纳直接验证。固定最后一个变量后仍有格条件，且提高该变量时其余变量的条件密度比递增。由归纳，各递增函数的条件均值也递增，对最后一个全序变量再用一维正关联即可。所有这些结论可先在有限自由图上使用。

## 单次新增记录

先在有限连通自由图上计算，允许把正场写成鬼点边，记 $A=x-y$，其中 $y$ 可为鬼点。设本次要给出 $e=ij$，它还未被观测。记已经给出的一组记录为 $\mathcal H$，改图上的均值用 $\langle\cdot\rangle_*$ 表示，令
$$
      c_*=\langle C_A\rangle_*,\qquad
      b_*(e)=\operatorname{Cov}_*(C_A,C_e)/c_* .
$$
给出 $e$ 后的新源均值为 $c_*'$。在 $\mathbb P$ 下，条件于 $\mathcal H$，新旧比值 $L_e=c_*'/c_*$ 的均值是一；它是新记录在 $\mathbb P^A$ 与 $\mathbb P$ 下的条件密度比。

第一项估计只看下降的一侧，
$$
                  (1-L_e)_+\le C_\epsilon b_*(e).                    \tag{4}
$$
舍去旁路后至少留直接键 $\beta-\epsilon$。沿原键减去 $s$，$0\le s\le\epsilon$，对源均值的损失由键能协方差积分。在减弱前的协方差乘上 $e^{2s}$ 就是减弱后协方差的上界，见[非负系数比较](../../infrared/sharpness/extension.md#有限降耦合下的相等传递)。这只用同一键处的改动，其余观测图保持不动。由此得 (4)。

第二项估计不含 $b_*$。用原图全体普通键分别取 $\beta+\epsilon$ 与 $\beta-\epsilon$ 的点积核 $F_+,F_-$，保持场不变，普通点与鬼点的核按磁化读。令
$$
  \Theta_e=\min\!\left(1,\
       \frac{F_+(x,i)F_+(y,j)+F_+(x,j)F_+(y,i)}{F_-(x,y)}\right).
$$
则
$$
                        |L_e-1|\le C\Theta_e .                      \tag{5}
$$
确实先用上下两种直接键 $\beta\pm\epsilon$ 比较此次增加记录前后的均值，其余观测仍不变。变化至多为该区间上协方差的积分。由[能量精确比较](../../embedding/energy.md#精确比较)和[四端配对](../../switch/identity.md#四个外腿)，协方差至多为
$$
   \tfrac12\langle\cos(\theta_x+\theta_y-\theta_i-\theta_j)\rangle
           \le\tfrac12\big[F_+(x,i)F_+(y,j)+F_+(x,j)F_+(y,i)\big].
$$
又有 $c_*\ge F_-(x,y)$。常数上界直接由只改一条直接键时带荷和真空配分的局部比值得到。具体可用[有界电荷换位](../../embedding/energy.md#有界电荷的局部换位)给带荷对数配分关于此键的导数上界，全部强度在固定正紧区间内。亦可在不需常数截断时略去 $\Theta_e$ 中的 $1$。

由条件均值为一及 $\log t\le t-1$，
$$
 \begin{aligned}
      \mathbb E[L_e\log L_e\mid\mathcal H]
       &\le \mathbb E[(L_e-1)^2\mid\mathcal H]\\
       &\le 2C\Theta_e\,\mathbb E[(1-L_e)_+\mid\mathcal H]
        \le C'\Theta_e b_*(e).
 \end{aligned}                                                       \tag{6}
$$
不要求在增强一侧把 $b_*$ 逐图保持住。均值一使得只在减弱一侧使用 (4) 已足够。

## 荷源下取平均

记 $b(e)=\operatorname{Cov}(C_A,C_e)/c_A$ 为未作任何观测的相应量。对每个预先给定的已读边集，有
$$
                   \mathbb E^A b_*(e)\le b(e).                     \tag{7}
$$
确实按 $\mathcal H$ 上的密度 $c_*/c_A$ 换测度，有
$$
 c_A\mathbb E^A b_*(e)
     =\mathbb E\operatorname{Cov}_*(C_A,C_e)
     =\operatorname{Cov}(C_A,C_e)-
                   \operatorname{Cov}(c_*,\langle C_e\rangle_*).
$$
最后一项非负，两份读数都是已给出记录的递增函数。这里的正关联用在真空记录律，并未假设任意带荷流的格条件。

对任意确定的有限边组 $D$，按固定次序揭示，记所得记录为 $\mathcal F_D$。由相对熵链式法则，(6) 的条件值须对**源记录律**的已有记录作平均，正好可用 (7)。于是
$$
              \boxed{\qquad
         D_{\mathcal F_D}\le C\sum_{e\in D}\Theta_e b(e).
              \qquad}                                               \tag{8}
$$
该式先于任何温度积分成立。因记录有限，条件密度由实际局部积分给出，分母离零。固定两端或固定正场后可取自由盒极限得到同一式。对可数边集用有限穷竭。相对于 $\mathbb P$ 的密度是以 $1/c_A$ 为上界的非负鞅，故相对熵也按有界收敛取极限。这里没有要求一次性定义改变无穷多键后某个非均匀图的唯一状态。

## 温度积分

对任意固定的两端或正场，有限图上将 $\log c_A$ 沿 $\beta$ 微分，得全体普通边 $b(e)$ 之和。用非负性、自由穷竭和 Fatou，
$$
          \int_a^b \sum_e b(e)\,d\beta
                       \le \log\frac{c_A(b)}{c_A(a)} .               \tag{9}
$$

零场时，由[倒数和的逐点下界](../../infrared/inverse.md#结论)及[滑动红外界](../../infrared/sharpness/extension.md#结论)，
$$
       F_-(x,y)\ge c R^{-3/2},\qquad
       F_+(u,v)\le C/(1+|u-v|_\infty).
$$
对 (1) 中的边，乘积中总有一个距离至少 $(R-1)/2$，另一个至少 $R^{1/2+\delta}$，故 $\Theta_e\le C R^{-\delta}$。代入 (8)、(9) 得 (1)。

正场时，[磁化下界](../../lee/transverse.md#结果)、[五次方上界](../field.md#结论)与[截断上界](../coherence.md#正场二点的平移)给出
$$
 \begin{aligned}
   M_{\beta-\epsilon}(h)&\ge c h^{1/3},\qquad
   M_{\beta+\epsilon}(h)\le C h^{1/5},\\
   F_+(x,i)&\le M_{\beta+\epsilon}(h)^2+C/(1+|x-i|_\infty).
 \end{aligned}
$$
故对 (2) 中的边，
$$
       \Theta_e\le C h^{-2/15}
                  (h^{2/5}+h^{2/15+\delta})\le C' h^\delta .
$$
再用 (8)、(9) 得 (2)。

## 整个观测过程

设 $\mathcal H_i$ 是按任意规则逐次给出所述远区记录所得的递增信息，规则可以利用已给出的记录，但只读这一固定远区内的边。记 $L_i=\mathbb E(C_A\mid\mathcal H_i)/c_A$，则对每个 $u>0$ 有
$$
       \mathbb P\{\sup_i |L_i-1|>u\}
                       \le \frac{\sqrt{2D_\mathcal F}}u .
$$
这是对最终密度减一使用鞅最大不等式，再用 Pinsker。沿前述二进尺度，(1)、(2) 给出右端对尺度求和后关于温度仍可积。对每个固定的 $\delta$ 和预先指定的端点列，因而几乎每个温度上的最终密度在 $L^1$ 趋于一，同一组记录的任何逐步读取也有上述最大控制。

这一方法允许任意多条边的非退化有界记录。它依赖改图仍处于假设温带，未把远区记录换成指定边强的任意削弱；尤其不能据此给出沿[普通单臂](../../embedding/association/last-exit.md)删迹后的逐样本估计。这里尚未排除中间温区。
