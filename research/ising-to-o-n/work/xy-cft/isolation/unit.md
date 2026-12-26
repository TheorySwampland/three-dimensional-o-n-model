# 两个伸缩不动场始终使用各自的单位格报告

**条件推导，待复核。** 取三维自由 XY 的两个伸缩协变场 $P,Q$，在同一个连续磁场单位下，二点均为
$$
             \mathbb E_S\phi^a(x)\phi^b(y)=
                  C_S\delta_{ab}|x-y|^{-2\Delta_S},
                   \qquad S=P,Q .
$$
在固定基场附近取 $C_S$ 有一致正上下界，$1/2<\Delta_S<1$。这些参数的连续性由两份不同尺度的正窗二点得到。场可使用[固定余弦单位](../exit/noisy.md#全部探针先取有界)，不必先对齐 $C_S$。以下第一部分不需共形或有限谱。

在单位格用积分一的[四阶再生窗](../exit/noisy.md#再生与噪声) $\psi$ 及独立标准高斯 $\xi_i$，取
$$
          Y_i^S=\phi_S(\psi(\,\cdot-i))+\xi_i,\qquad i\in\mathbb Z^3 .
$$
记两份在 $[-m,m]^3$ 的联合律 Hellinger 距离为 $H_m$，使用[平方根的约定](hellinger.md)。固定任意 $a>0$，令
$$
                  d_*=\sup_{m\ge1}m^{-a}H_m .
$$

## 一只固定盒已经控制两种单位

存在只依赖窗形状和参数范围的整数 $m_0$，使
$$
       |\Delta_Q-\Delta_P|+|C_Q-C_P|
                   \le C H_{m_0}\le C' d_* .                       \tag{1}
$$
事实上取两处格距离 $R,2R$，读同一分量的两个不同格点的协方差。无论窗是否变号，噪声不贡献该量，系数为 $C_S k_{\Delta_S}(R)$，其中
$$
          k_\Delta(R)=\iint\psi(u)\psi(v)|Re_1+u-v|^{-2\Delta}\,du\,dv .
$$
因 $\int\psi=1$ 和紧支撑，$R^{2\Delta}k_\Delta(R)=1+O(R^{-1})$，对 $\Delta$ 的一阶导数也为 $O(R^{-1})$。故固定充分大的整数 $R$，两处 $k$ 都为正且
$$
          \partial_\Delta\log(k_\Delta(2R)/k_\Delta(R))
                                =-2\log 2+O(R^{-1})
$$
离零有隙。两份协方差之差至多 $C H_{2R}$，由
$$
     |\mathbb E_p F-\mathbb E_q F|
               \le H(p,q)(\|F\|_{L^2(p)}+\|F\|_{L^2(q)})
$$
及固定窗四阶矩界。取对数比先得 $\Delta$ 的估计，代回任一协方差得 $C_S$ 的估计。

## 全部固定磁窗的粗误差

对任一固定支撑球和固定 $C^4$ 范数界，记 $E_f=\exp(\mathrm i\Phi(f))$，测试允许复数。令
$N_S(E_f)=\mathrm i\mathbb E_S[\Phi(f) E_f]$。有
$$
     |\delta_Q E_f|+|N_Q(E_f)-N_P(E_f)|
                   \le C d_*^{4/(a+4)} .                            \tag{2}
$$
具体地，在物理格宽 $1/m$ 读取 $|i|\le C_0 m$ 的报告，按各自的 $\Delta_S$ 归一，得到的两份离散表恰是上述**单位格**联合律。取向量系数
$$
                 \lambda_{i,S}=m^{\Delta_S-3} f(i/m).
$$
记 $F_S(Y)=\exp(\mathrm i\sum_i\lambda_{i,S}\cdot Y_i+
\frac12\sum_i\lambda_{i,S}\cdot\lambda_{i,S})$，双线性点积。先积噪声，所得真场读数是四阶再生后的指数窗。其期望误差 $O(m^{-4})$，对 $f$ 的整体振幅微分也一样。可在固定复振幅圆盘上使用再生估计与 Wick 界，再取 Cauchy 系数。真实表上的 $F_S$ 在该圆盘中均有一致二阶矩界。

比较两份期望时先在同一表上把 $\lambda_{i,Q}$ 换为 $\lambda_{i,P}$。它们只差共同因子 $m^{\Delta_Q-\Delta_P}$。当 $d_*\log m$ 足够小时，由 (1) 及振幅的统一矩界，这一步费用为 $O(d_*\log m)$。随后同一函数的双表比较费用至多 $C H_{\lceil C_0m\rceil}$。取 $m$ 与 $d_*^{-1/(a+4)}$ 同阶，即得 (2)。若 $d_*=0$，先由 (1) 确定单位相同，再任意送 $m\to\infty$ 就有全部固定磁窗相同。因此 $d_*$ 能识别场律。其连续性由各固定有限表的高斯卷积连续以及 $m^{-a}$ 给出的一致尾控得到。

## 消除短表中的共同缩放偏差

设 $\epsilon=d_*^{1/K}$。在[格胞比较](short.md)中，对两份信号都用 $\epsilon^{\Delta_P}$，但把 $Q$ 暂换为
$$
       Q'=\operatorname{Law}\big(\epsilon^{\Delta_Q-\Delta_P}\phi_Q\big).
$$
于是格宽 $\epsilon$ 的离散信号各自恰好回到原来单位格的分布：
$$
       \epsilon^{\Delta_P}\phi_{Q'}(\psi_{i,\epsilon})
                  =_{\rm law}\phi_Q(\psi(\,\cdot-i)).
$$
等式对整张表同时成立，旋转和格移也一样。因此短盒的 Hellinger 输入可直接用 $H_M\le d_* M^a$，长前史的误差也可在各自原来的单位格上计算。若短前史含在半径 $M$ 盒内，按[条件核与联合律的比较](short.md#短盒联合律足够)即可使用。取 $\kappa$ 充分小及 $\sigma=\kappa a$ 可满足[参数条件 (1)](short.md#输入)。

对[有限插值余项](../exit/far.md#增加严格收缩的坐标) $R_F$，$N_P(R_F)=0$。令 $\theta=(\Delta_Q-\Delta_P)\log\epsilon$，则 $|\theta|\le C d_*|\log d_*|$。用 (2) 及振幅二阶矩界得
$$
    |(\mathbb E_{Q'}-\mathbb E_Q)R_F|
       \le C\big(|\theta|d_*^{4/(a+4)}+\theta^2\big)
       = O(d_*^{1+\alpha})                                         \tag{3}
$$
其中可取任意 $0<\alpha<4/(a+4)$，固定支撑和 $C^4$ 界内一致。单位调整的线性主项在插值余项上消失。故在 $d_*$ 取代 $D$ 的短表推导中，有限插值余量可按原来的 $Q$ 陈述。

最后一项区别很重要。(2) 只先给固定窗对 $d_*$ 的次线性上界。若目标是把 $d_*$ 反向控制在有限个真实读数之下，还须排除最大差只在随 $Q$ 扩大的有噪盒上取得。(3) 只处理磁单位，不包含这个反向估计。
