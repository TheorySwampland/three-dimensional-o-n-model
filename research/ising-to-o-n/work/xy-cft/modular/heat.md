# 用实高度上的一根自旋代替振荡转移

**研究推导，待复核。** 沿用[定频响应与偏迹](pole.md)的条件。以下把其中 $e^{iR h_a}(1-i h_a)^{-2}$ 的格距相关展开换成**固定连续权重**。在每个物理半径下，绝对误差和绝对积分界均可在取格距极限之前控制。仍需证明所得偏迹上界和内区实现。

## 一次固定逼近

记 $H$ 为极限时间生成元。对每个固定 $R>0$，取
$$
 f_R(t)=(t-R)_+e^{-(t-R)_+},
 \qquad
 p_R(v)=\frac{f_R(v/(1-v))}{(1-v)^2}\quad(0\le v<1),\quad p_R(1)=0 .
$$
$p_R$ 是实 Lipschitz 函数，两端取零，除一个点外光滑。令 $p_{R,N}$ 为其 $N$ 次 Bernstein 多项式，
$$
 p_{R,N}(v)=\sum_{j=0}^N p_R(j/N){N\choose j}v^j(1-v)^{N-j}.
$$
在正半轴记
$$
       f_{R,N}(t)=(1+t)^{-2}p_{R,N}\big(t/(1+t)\big),
$$
并在负半轴置零。有 $f_{R,N}\to f_R$ 于 $H^1(\mathbb R)$。确实，多项式一致收敛，导数是 $N$ 倍一阶相邻差的二项平均，受原 Lipschitz 常数控制，在每一光滑内点收敛。换元后函数受 $C_R(1+t)^{-2}$ 控制，导数受 $C_R(1+t)^{-3}$ 控制，且零延拓无跳跃。因时间轴谱为 $c E^{2\Delta-1}dE$，$1/2<\Delta<1$，得到
$$
      e^{-i\pi\Delta}X_0(f_{R,N})\longrightarrow
           e^{-i\pi\Delta}e^{iRH}(1-iH)^{-2}\phi^1(0,0)\Omega
                =y_R .                                                \tag{1}
$$

## 转到正热高度

将 $f_{R,N}$ 在正轴的有理表达延拓到第一象限，记
$$
                   w_{R,N}(u)=i e^{-i\pi\Delta} f_{R,N}(iu).
$$
对固定 $R,N$ 有 $|w_{R,N}(u)|\le C_{R,N}\min(u,u^{-2})$。唯一可能的极点 $-1$ 在象限外，原点为零，远处沿象限一致二次衰减。故闭合四分之一圆弧给每个 $E\ge0$ 的等式
$$
      e^{-i\pi\Delta}\widehat f_{R,N}(E)
                       =\int_0^\infty w_{R,N}(u)e^{-uE}du.             \tag{2}
$$
在原格点零面设
$$
    Z_{a,R,N}=\int_0^\infty w_{R,N}(u)
         \mathbb E\!\left[\frac{s^1_{(\lfloor u/a\rfloor,0)}}{b(a)}
                                      \ \middle|\ X_0^{\rm plane}\right]du ,
                                                                         \tag{3}
$$
其中 $X_0^{\rm plane}$ 是真时间零整层，$\lfloor u/a\rfloor$ 为第一坐标的格步数。条件期望即 $A^{\lfloor u/a\rfloor}S_a\Omega_a$。它的范数平方是 $2\lfloor u/a\rfloor$ 层距离的普通二点除以 $b(a)^2$，由[轴向二点与盒和的上界](../../infrared/scale.md)至多 $C(1+u^{-3})$。在 $u<a$ 时用 $b(a)^{-2}\lesssim a^{-3}$ 即可。故 (3) 在所有小格距上有同一个可积范数上盖。

对固定 $R,N$，(3) 在[正高度准备的强收敛意义](pole.md#用真实整层一步代替对数)下趋于 (1) 左侧。可先将 $u$ 截在正紧区间，按两高度相加的二点配对，用有限实高度和式近似。Gram 核在此区间上一致收敛，故有限和近似在格距下极限及上极限中都有效。上盖允许再放开区间。极限向量由 (2) 识别。这里固定物理逼近次数时完全不需格点转移的实时间演化。

## 一列可直接使用的检验

例如 $R=1,2,\ldots$，可在每个 $R$ 仅取一个 $N=N(R)$ 使 $\|f_{R,N}-f_R\|_{H^1}\le 1/R$，先只用实变量积分决定这个整数。由 (1)–(3)，若[局部酉实现](pole.md#局部偏迹条件)成立且
$$
 \liminf_{R\to\infty}\liminf_{a\downarrow0}
 \left\|\operatorname{Tr}_{B_{a,R}}
        \frac{|Z_{a,R,N(R)}\rangle\langle\Omega_a|
                      -|\Omega_a\rangle\langle Z_{a,R,N(R)}|}{2i}
       \right\|_1=0 ,
$$
则磁场极限共形。因偏迹在自伴迹类元上收缩，一枚向量的近似只付其范数误差，$O(1/R)$ 足够。$C_{R,N}$ 不需要随 $R$ 一致。逐 $R$ 也可以先按上面的可积上盖将 (3) 改成有限个固定正高度的单腿预测，容许另一个 $1/R$ 的极限误差。这项检验中的系数有符号，逐项取绝对值仍会损失所需相消。
