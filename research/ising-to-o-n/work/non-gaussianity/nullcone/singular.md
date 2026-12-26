# 倒根漂移与不再续主桥时多出的辅助桥

**研究推导，待复核。** [完整辅助桥的倒响应比](../returnpath/density.md)给倒数的条件均值一个区间。这里同时保留不再续主桥的测度，考察在续主桥时消失的那一部分。若条件均值接近下界，则这一部分中，绝大多数桥读完以后，原窗必须恢复高斯磁配分。

## 两份辅助桥测度

用[倒响应比中的一条辅助桥](../returnpath/density.md#一条辅助桥)的有限图列、初窗规范、报告 $\omega$ 与聚点。取两枚辅助端窗都等于 $f$。在主桥停下的当前图 $q$ 上，活动端 $i$ 到 $f$ 的响应为 $W=V_q(i,f)$，$a$ 是 $(V_q(f,f)-1)_+$ 的极限。用 $q'$ 指再扣完一条 $f\to f$ 的辅助桥，将
$$
    dU=d\mu_{ff}^{q},\qquad
      Z=V_{q'}(i,f)/W,\qquad dC=Z\,dU,\qquad
    F(s)=\langle e^{\sqrt{2s}X_f}\rangle_{q'},\qquad
                             p(s)=e^{-s}F(s)
$$
同时纳入联合聚点。函数按 $s$ 的整函数记录，$X$ 是含实际半径的 $\sqrt2s^1$。两份测度都乘同一份单独主桥的报告边缘。取限后仍用原记号，下式均为给定报告后的测度等式。

在 $a>0$ 上，令 $Y=1/Z$ 于 $C$ 下，设
$$
           d=\int Y\,dC-1,\qquad S=\{Z=0\}.
$$
则几乎处处有
$$
 \boxed{\begin{aligned}
           0\le d\le a,\qquad U(S)&=a-d,\\
                    \int_S p(s)\,dU&=a-d\qquad(s\ge0),\\
              U\{Z=0,\ F\ne e^{(\cdot)}\}&\le d .
 \end{aligned}}                                                       \tag{1}
$$
尤其若 $d<a/2$，就有至少 $a-2d$ 的 $U$ 质量在续主桥时消失，却在自身末图上有精确高斯极限配分。这里 $d/a$ 是倒根 $1/a$ 在读下一条完整辅助桥后增加的条件均值，因为在 $C$ 下新上冲量等于 $a Z$。未假设期望在未截断的 $Y$ 上收敛。

## 取限时的质量

主桥上的停时只计成功而未完成者。可先局部化到当前 $V_q(f,f)$ 有固定上界的报告。按[末图同窗磁矩](../unmarked/extra/weak.md#同窗磁矩)，$F(s)$ 及其任意固定次导数在复紧集上有任意固定阶的一致矩界。确实 $s$ 级数所有系数非负，在一枚较大的正实参数取配分即可支配各导数，配分的固定次幂又至多是更大参数的配分。$Z$ 在 $U$ 下的二阶矩由[任意弱探针](../overlap/relative.md#先不追求小量)一致控制，先将 $f$ 除以当前标准差，再恢复单位。于是 $dC=Z\,dU$ 的关系传到极限，$U,C$ 下都可保留所述函数，并对 $U$ 的积分求任意固定次导数。若不先局部化，也可用当前方差紧性逐层处理。

在有限图上，令 $P(s)=\langle e^{\sqrt{2s}X_f}\rangle_q$，则 $\int F(s)dU=\partial_s P(s)$，由开一枚普通桥的配对公式。另有 $\|C\|$ 等于主桥末图方差给定报告后的条件均值。用[当前图与再扣桥图的单根公式](../largefield/ratio.md#两图都有单根公式)，在极限中
$$
       \int p(s)\,dU=1+a+a s,\qquad
       \|C\|=1,\qquad p(s)=1+a Z s\quad(C\text{ 几乎处处}).
                                                                    \tag{2}
$$
因 $U|_{\{Z>0\}}=Y C$，从首式扣除这部分即为 (1) 的前两行，$d\ge0$ 已由[倒响应比较 (1)](../returnpath/density.md#一条辅助桥)给出。条件等式可先乘有界连续报告测试，再用可数个正参数及连续性同时获得。

## 奇异部分上的导数平方

把[反向实场比较 (5)](../returnpath/density.md#反向实场)中的 $B$ 取一。这次在左边保留整个 $U$，不用预先限制到 $Z>0$。有限图上 $R_s=F(s)/P(s)$，扣桥后的横向二点减一为 $p'(s)/p(s)$，撇号只指对 $s$ 求导。在报告聚点上用非负下极限或上一节的矩控制，代入 $P(s)\to e^s(1+a s)$ 后得到
$$
          \int \frac{p'(s)^2}{p(s)}\,dU
               \le \frac{a^2}{1+a s}
                       +\frac{a^2}{s(1+a s)^2},\qquad s>0 .
$$
从 $Z>0$ 的部分按 (2) 扣除，得到
$$
    I(s):=\int_S\frac{p'(s)^2}{p(s)}\,dU
      \le a^2\left[\frac1{1+a s}
              -\int\frac{dC}{Y+a s}\right]
                    +\frac{a^2}{s(1+a s)^2}.
$$
因 $Y$ 可积，乘 $s^2$ 后对括号两项之差用支配收敛，故
$$
                          \limsup_{s\to\infty}s^2 I(s)\le d .        \tag{3}
$$

## 只有高斯配分不用付一枚根

在 $U$ 下每份 $F$ 是负根乘积的局部一致极限，$F(0)=1$。因此
$$
       F(s)=e^{b s}\prod_l(1+\lambda_l s),\qquad
              b,\lambda_l\ge0,\qquad b+\sum_l\lambda_l<\infty .
$$
这由[单根证明](../spur/single.md#证明)中按根大小取极限的同一步得到，保留全部有正极限的根参数。取
$$
      J_s=\sum_l\left(\frac{s\lambda_l}{1+s\lambda_l}\right)^2
                                   =-s^2(\log p)''(s).
$$
在 $S$ 上平均 $p(s)$ 是常数，所以
$$
                          s^2 I(s)=\int_S p(s)J_s\,dU .             \tag{4}
$$
给定 $0<\delta<1$，在 $J_s<1-\delta$ 上有
$$
   \frac{p(s)^2}{p(2s)}
           =\prod_l\left(1-\frac{s^2\lambda_l^2}
                                    {(1+s\lambda_l)^2}\right)^{-1}
           \le\delta^{-1}.
$$
因此这部分 $p(s)$ 按 $U|_S$ 有一致二阶矩上界，故一致可积。含任一正根参数时，$J_s$ 最终至少为 $1-\delta$。无根时 $p(s)=e^{(b-1)s}$，$b>1$ 的部分由 (1) 第二行知质量为零。故
$$
       \lim_{s\to\infty}\int_{S\cap\{J_s<1-\delta\}} p(s)\,dU
                                 =U\{Z=0,\ p\equiv1\}.
$$
结合 (3)、(4) 和 $\int_S p(s)dU=U(S)$，再送 $\delta\downarrow0$，得到 (1) 最后一行。

这一估计区分了漂移的两种来源，但允许 $d=0$ 且 $U(S)=a$，此时 $S$ 上全为高斯配分。单用条件平均的高斯式，不能推得奇异质量为零。
