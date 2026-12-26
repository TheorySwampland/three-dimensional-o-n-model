# 磁高斯在角向轨道上的切线

**条件定理，研究推导待复核。** 三维自由 XY 于 $\beta_\chi$ 取 [W](../normalization.md)。沿用[磁高斯二次误差](perturbation.md)的 $d,\ H=\mathsf M^2/4,\ Q=R^2,\ K=H+Q,\ v_t=Jg_t,\ \delta$。令 $v=v_1$，则
$$
              \|v\|=1,\qquad H[v]=d/2,\qquad Q[v]=d/2-\delta .
$$
先只用 W，不要求一次项的算子表示。

## 一阶曲率的精确缺口

以 $L=i[Q,H]$ 为[相位的一次项](../copy/harmonic.md#半径截断的基本式)，记 $\mathcal R(v)=\Im L(Hv,v)$。在 $x=\log r$ 下将一次高斯换成 $g(x)=e^{dx}g_1(e^x)$，写
$$
   \nu=1-d,\quad
   d\mu(\tau)=b_o(\tau)\big|\widehat{e^x g}(\tau)\big|^2d\tau,\quad
   b_o(\tau)=1-\|\mathfrak u(\tau+i)\|^2,
$$
$\mathfrak u$ 为[解析嵌入](../atlas/causal.md#有方向的嵌入)。于是 $\mu(\mathbb R)=\delta$，并有
$$
 \boxed{\qquad
       2(H[v]-\mathcal R(v))
                 =\int(\nu+\tau^2)\,d\mu(\tau) .
 \qquad}                                                           \tag{1}
$$
特别这个差在磁高斯上有方向，且
$$
        (1-d)\delta
         \ \le\ 2(H[v]-\mathcal R(v))
         \ \le\ (1-d+45/4)\delta .
$$
因此在此向量上反向曲率若至少为 $H[v]$，或甚至有
$2(H[v]-\mathcal R(v))\le(1-d)\delta$，便得全阶共形。没有得到整个希尔伯特空间上的反向不等式 $\mathcal R\le H$。

证明如下。一次半径及实际半径先分别读取
$$
           Q[Hv]-\Re\langle H^2v,Qv\rangle .
$$
对 $Q$ 本身这就是 $\mathcal R(v)$，由相位式和[图逼近](../copy/harmonic.md#用预解式保留曲率符号)得到，$v,Hv$ 有全部所需半径矩由一次谱序成立。将 $Q$ 换成 $R_1^2$ 时读数是 $H[v]$，由一次的质量导数形式直接展开。因此两者之差为
$$
       \mathcal E_1[H_1 g_1]
                       -\Re\mathcal E_1(H_1^2 g_1,g_1),
$$
$H_1$ 为一次质量平方除以四，$\mathcal E_1$ 为[一次半径差](perturbation.md#半径误差的能量范数)。而
$$
      \widehat{e^x\, e^{dx}g_t(e^x)}(\tau)
                          =t^{z}\widehat{e^x g}(\tau),\qquad
                     z=(1-d-i\tau)/2 .
$$
用 $H_1 g_t=-g_t'$ 在 $t=1$ 求两次温度导数，得到差的被积因子 $|z|^2-\Re(z(z-1))=(1-d+\tau^2)/2$，即 (1)。上界用[高斯加权二阶矩](../copy/oscillator.md#对一枚温度导数的控制)。若 $\delta>0$，$\mu$ 绝对连续，(1) 的下界严格。$\delta=0$ 时由[高斯取等](../copy/oscillator.md#高斯向量和半径误差)得共形。

## 一个实轨道的有向导数

另设有[有限相对角向界](../weakform/operator.md#两个结论)，于是有[能量图界](../weakform/energy.md)，即对某个 $K_0<\infty$，
$$
            e^{-K_0|t|}H \le H[Z_t\,\cdot\,]\le e^{K_0|t|}H .
$$
令 $\mathscr E(t)=H[Z_t v]$，则
$$
  \boxed{\quad
        \mathscr E'(0)=\int (1-d+\tau^2)\,d\mu(\tau).
        \quad}                                                     \tag{2}
$$
若不共形，能量沿负向在零附近严格低于 $d/2$。并且全部时刻都有
$$
     |\mathscr E(t)-d/2|\le C_d(e^{K_0|t|}-1)\delta                  \tag{3}
$$
由[差形式的二次误差](perturbation.md#两个温度中只给小的那个加权)即得，因为角向酉共轭不改 $Q$ 的相位两项。

为核对 (2)，用 $U_t=S_t Z_t$。由[径向一次项的导数](../copy/drift.md#径向一次项)，
$$
             \partial_t\langle Hv,U_t v\rangle\big|_{t=0}
                                              =iL(Hv,v).
$$
该式对当前两槽成立，可从有界半径的公式用 $V= \operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$ 的图逼近得到，因为 $U_t$ 在紧时间段上双向保持 $V$ 且图有界。按平方展开，
$$
   H[U_t v]-H[v]=2\Re\langle Hv,(U_t-1)v\rangle+H[(U_t-1)v].
$$
最后项为 $o(|t|)$。事实上令 $D_t=H[U_t\,\cdot\,]-H$，则 $|D_t|\le C|t|H$ 于 $|t|\le1$，并且
$$
          D_t[v]+D_{-t}[v]=D_t[v]-D_t[U_{-t}v]=o(|t|).
$$
用到 $U_t$ 的能量图强连续性，它由图弱连续性与范数上盖在零点取等得到。将平方展开在两方向相加，两个非负余项之和是 $o(|t|)$，故每项都是。于是 $H[U_t v]$ 在零处的导数为 $-2\mathcal R(v)$。因 $H[U_t v]=e^{-2t}\mathscr E(t)$，结合 (1) 即证。

## 任一长度的末点界与过去的一次读数

在上述角群条件下，若存在 $l>0$ 满足
$$
 \begin{aligned}
        H[Z_l w]&\le e^{2(1-d)l}H[w]\quad
                                  (w\in\operatorname{Dom}\sqrt H),\\
        \frac{\int_{-l}^0 e^{-2(1-d)r}\mathscr E(r)\,dr}
                   {\int_{-l}^0 e^{-2(1-d)r}\,dr}&\le d/2 ,
 \end{aligned}                                                      \tag{4}
$$
便有全阶磁共形。第一项只比较端点，第二项只测一枚磁高斯，允许 $K_0 l$ 任意大。若 $\delta>0$，第二项的严格形式已经在某个零点左邻域由 (2) 给出，但此处要求其积分覆盖第一项所用的同一长度。没有从 W 得出这两项。

证明是取
$$
       A[w]=\frac{\int_{-l}^0 e^{-2(1-d)r} H[Z_r w]\,dr}
                     {\int_{-l}^0 e^{-2(1-d)r}\,dr}.
$$
如[短时刻的参照能量](perturbation.md#一个短时刻)，$A$ 与 $H$ 一致可比，差形式与 $Q$ 交换，且 $A[U_s w]\le e^{-2ds}A[w]$ 对全部 $s\ge0$ 成立。由[实际高斯的必要条件 (9)](perturbation.md#实际的高斯试验)，若 $\delta>0$，不仅 (4) 第二项不能成立，实际上对每个实数 $u$ 都有
$$
            \frac{\int_{u-l}^u e^{-2(1-d)r}\mathscr E(r)\,dr}
                 {\int_{u-l}^u e^{-2(1-d)r}\,dr}
                  \ \ge\ d/2+(1-\alpha_d)\delta,
            \qquad \alpha_d=\frac{d\,(2.21)^2}{(1+d/2)^2}<1 .
$$
确实上述参照能量可把区间换成任一这样的区间，长度不变，滑动积分仍递减。故 (4) 迫使 $\delta=0$。
