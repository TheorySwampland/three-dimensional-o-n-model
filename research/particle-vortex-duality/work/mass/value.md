# 从任意分量周期的无零盘到单极质量的经典下界

**研究推导，待复核。** 用[周期分量多变量配分](gas.md#结论)和[二维经典变分数](classical.md#连续的变分数)。在零质量平方增量、物理电荷 $e$ 的 GG 深 Higgs 模型上，最细格距 $\epsilon=d5^{-N}$。记 $m_{b,N}$ 为无限体积点单极率除以 $\epsilon$，$m_b$ 为[连续的点质量](packet.md#结论)。

## 结论

对任意 $b\ne0$ 有
$$
 \boxed{\qquad
    \liminf_{e\downarrow0}e^2m_b(0)
         \ \ge\ \liminf_{e\downarrow0}e^2\liminf_{N\to\infty}m_{b,N}(0)
         \ \ge\ E_b .
        \qquad}                                                    \tag{1}
$$
并且对**全荷**有
$$
 \boxed{\quad
      \liminf_{e\downarrow0}e^2\inf_{b\ge1}m_b/b
           \ge \liminf_{e\downarrow0}e^2\liminf_{N\to\infty}
                                    \inf_{b\ge1}m_{b,N}/b
           \ge \gamma,\qquad
              \gamma=2\pi\min(\sqrt{2\kappa},1/2).
       \quad}                                                      \tag{2}
$$
固定 $\kappa,d$ 后先取每层热力学，再去格距，最后弱电荷。若 $0<\kappa\le1/8$，则
$$
 \begin{aligned}
   \lim_{e\downarrow0}e^2\inf_{b\ge1}m_b/b
      &= 2\pi\sqrt{2\kappa},\\
   \lim_{e\downarrow0}e^2\liminf_{N\to\infty}\inf_{b\ge1}m_{b,N}/b
      &=\lim_{e\downarrow0}e^2\limsup_{N\to\infty}\inf_{b\ge1}m_{b,N}/b
       =2\pi\sqrt{2\kappa}.                                       \tag{3}
 \end{aligned}
$$
上界用[大荷试探 (2)](tube.md#结论)，在每次上极限前先取一枚固定的 $b$ 作比较，最后送 $b\to\infty$。由[固定层恒源平台](../current/chemical.md#物理单位)及[起压判据](../current/fugacity.md)，(3) 也夹住任一物理压强聚点的恒定时间磁源零区半宽，乘 $e^2$ 后给相同极限。所说大荷是先对每个 $e$ 取单位荷代价的下确界；由次可加性，它等于荷数趋无穷时的斜率。式 (3) 不要求固定 $e$ 时格距极限与取下确界对换。

## 正概率中的周期

记 $n=5^NM$、$\mathcal L=n\epsilon$、$\mathsf K$ 为一轴的整周期。取任一非负、对称、次可加的 $v:\mathbb Z\to[0,\infty)$，$v(0)=0$，并设
$$
           v(j)\ge c_* |j|,\qquad v(j)\le I_{\epsilon,n}(j)
                                                  \quad(j\in\mathbb Z) .
$$
$c_*>0$，第二式只需在充分大容许环面。固定 $0<\beta<\alpha<1$，$\ell$ 足够大使[气体无零盘](gas.md#结论)成立。则
$$
  \boxed{\quad
       \mathbb E\left[\mathbf1_{\mathsf K\ne0}
                    \exp\{\beta\mathcal L v(\mathsf K)/e^2\}\right]
                             \le C M^3 e^{-c\mathcal L/e^2}.
         \quad}                                                    \tag{4}
$$
$c$ 可依赖 $c_*,\alpha-\beta$。这里未把带符号积分作为概率。

先只打开有限多个 $s_j$，$j\ne0$，其余置零，写
$$
          \frac{\mathcal Z(\mathbf s)}{\mathcal Z(\mathbf0)}
                    =\sum_{\mathbf p} a_{\mathbf p}
                                      \prod_{j\ne0}s_j^{p_j}.
$$
系数对以后添加变量相容。常数项为一。置 $L_j=\exp(\alpha\mathcal L v(j)/e^2)$。对任意 $|s_j|\le L_j$，多项式 $\mathcal Z(u\mathbf s)/\mathcal Z(\mathbf0)$ 在 $|u|\le1$ 内无零，且次数至多 $M^3$。对根分解取绝对值，故在 $|u|\le M^{-3}$ 时模至多 $\exp(1)$。按各变量 Cauchy 积分，
$$
         |a_{\mathbf p}|\le
            \exp(1)\prod_j(M^3/L_j)^{p_j} .
$$
因此当 $M$ 充分大时
$$
  \sum_{\mathbf p\ne0}|a_{\mathbf p}|
      e^{\beta\mathcal L v(\sum_j j p_j)/e^2}
       \le \exp(1)\!\left[
         \prod_{j\ne0}
           \frac{1}{1-M^3\exp(-(\alpha-\beta)\mathcal L v(j)/e^2)}
                            -1\right]
       \le C M^3 e^{-c\mathcal L/e^2}.                              \tag{5}
$$
乘积收敛只用线性下界。这里的 $\mathbf p$ 取一切有限支撑表，不需要先令 $e$ 随环面变小。

令 $s_j=e^{ij\theta}$，先在有限个变量上这样取值，再增加到全部非零 $j$。每个给定环面原无标记族为有限和，乘子模不超过一，故可用[分量可积性](../diagonal/tilt.md#在真空积分公式中插入)取极限。[周期恒等式 (1)](period.md#结论)把实际历史上的 $e^{i\theta\mathsf K}$ 换成各分量乘积。具体按[无标记的逐项换元](../diagonal/history.md#保留一步读数)保留这份有界函数，最细整数按主支上的差额重编号。给定保留表后，内部活动积分上的所有有权点皆有 (1)，故各因子可在取活动积分以前提出。所得正是改过 $\Phi_c$ 的积分，没有新增任何预留标记。于是
$$
       \mathbb E e^{i\theta\mathsf K}
                   =\mathcal Z((e^{ij\theta})_{j\ne0})/
                                \mathcal Z(\mathbf1) .
$$
(5) 控制分母除以 $\mathcal Z(\mathbf0)$ 后与一之差，因而其模至少 $1/2$。对上式取 Fourier 系数，$\mathsf K=k\ne0$ 时只见 $\sum j p_j=k$ 的非常数项。周期概率非负，将这些系数用 (5) 的绝对和支配即得 (4)。

## 加在每个截面上的非线性函数

若 $v$ 对给定层及全部充分大体积相同，则
$$
                        m_{b,N}\ge \beta\,v(b)/e^2 .               \tag{6}
$$
在每个截面加源 $\exp(h\,v(K_j))$，$K_j$ 为该张截面的实磁通周期，$0<h<\epsilon\beta/e^2$。时间站点反射保持，见[非线性截面源](capacity.md#只给非零截面加源)的同一理由。在固定距离 $r$ 的带荷对上作整数串移位，除原串换元的因子外，新增因子恰为
$$
             \exp\big(h[(n-r)v(\mathsf K)+r v(\mathsf K+b)]\big).
$$
由次可加性，上界为 $e^{h r v(b)}e^{hn v(\mathsf K)}$。以 $p>1$ 满足 $ph<\epsilon\beta/e^2$，用 (4)，故该因子在热力学极限趋于 $e^{h r v(b)}$ 于 $L^p$。原串比的固定次矩一致有界。按[两种符号的反射极值](tension.md#只需一条方向的绕数尾)及原格正谱，得格步率至少 $h v(b)$。令 $h$ 取到上端，即得 (6)。

用[截断加正斜率 (7)](classical.md#有界截断与额外斜率)的 $d_b$ 作 $v$，任给目标荷 $b$，先取 $B>E_b$ 再令 $\eta$ 充分小。对充分细的所有格距，(6) 同时适用。由[正时间差商](packet.md#温度和极限次序)把原层物理下界送给连续质量，再令 $\beta\uparrow1,\eta\downarrow0$，得到 (1)。若用[格点全荷界 (3)](classical.md#任意格点荷的共同线性界)的 $v(b)=\gamma|b|/(1+C\epsilon)$，得到 (2)。每个比例参数先固定，再取 充分小的 $e$，最后才将比例送至一。没有随 $N$ 改变原轨道或气体参数。
