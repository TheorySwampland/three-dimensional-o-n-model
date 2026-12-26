# 在任一质量区间内截取伸缩不变的比较向量

**条件定理，研究推导待复核。** 同列 M 和 (S)，$1/2<\Delta<1$。从[自旋分离 (1)](harmonic.md#结论)及[单流远腿 (1)](far.md)出发。以下不先取无穷长区间的极限，不取应力四点、质量量隙或磁投影取等。$M$ 在谱积分内表示质量，$d\rho$ 是原流的[正质量谱](../bound/heating.md)。

## 结论

用[自旋一磁四点权](descendant.md#结论) $w_d$ 及[椭球有界支](ellipse.md#结论) $X_\nu$。取 $0<t<1/12$，记
$$
    \begin{aligned}
       \nu_d&=(d-1)(d-2),\\
       Y_d(t)&=3X_{\nu_d}(1+t)-3X_{\nu_d}(1+2t)+X_{\nu_d}(1+3t),\\
       W(t)&=\sum_{d\ge2} w_d Y_d(t)^2.
    \end{aligned}
$$
则 $0<W(t)<\infty$。任意 $0<A<B$，$T=\log(B/A)-1>0$，每个 $0<\sigma<3/2-\Delta$ 有
$$
     \boxed{\quad
          \left(1-C_\sigma t^{2+\sigma}
                   - C\frac{(1+|\log t|)t^{-2\Delta}}T\right)_+^2
                \le \frac{W(t)}T\int_A^B\frac{d\rho(M)}M .
                    \quad}                                         \tag{1}
$$
常数与区间位置、长度及 $t$ 无关。$W(t)$ 只用磁矩，常数还用单流上界。即使 $\Delta\ge3/4$ 仍可取足够小的固定 $t$，得每个足够长的质量区间中随对数长度线性增长的下界。未声称任意长度比都如此。

若 $\Delta<3/4$，取 $\mathcal W=\sum w_d$，则 (1) 有两个加强[长区间下界](average.md#结论)的后果。

* 若存在任一 $d>2$ 的自旋一初级双腿系数 $c_d\ne0$，则有 $\eta>0$ 使
  $$
            \int_A^B\frac{d\rho(M)}M
                   \ge (\mathcal W^{-1}+\eta)\log(B/A)-C'
                   \qquad(0<A<B).
  $$
  这个严格增益可由一枚所选 $c_d$、$\mathcal W$ 和 (1) 的常数确定。
* 不论是否存在上述系数，对 $T\ge2$ 有
  $$
            \int_A^B\frac{d\rho(M)}M
                   \ge \mathcal W^{-1}\log(B/A)
                      -C_\sigma T^{2\Delta/(2+\sigma+2\Delta)}
                                                       (1+\log T).
  $$
  误差幂严格小于 $1/2$。界本身不等价于 $d\rho$ 支配一份 Lebesgue 测度。

## 伸缩群和单位宽度的质量段

在磁对闭空间内读[原流真空点向量](normal.md#只用两磁腿的角上界)，记为 $v^i$，取实时间因子。只在正热时间 $h>0$ 或每个有限能带使用。为简洁省略分量。磁伸缩酉记 $S_r$，在真空点向量上令
$$
                 \alpha_s v=e^{2s}S_{e^s}^{-1}v .
$$
它在混合欧氏核上正给[对数伸缩](ellipse.md#结论)的被积函数。设 $M=(H^2-|\mathbf P|^2)^{1/2}$，则
$$
             \alpha_s(f(M)v)=f(e^{-s} M)\alpha_s v .
$$
若 $v$ 的质量谱为 $d\rho_v(M)$，则 $\alpha_s v$ 的谱为 $e^s d\rho_v(e^{-s}M)$，用[横向 Gram 式 (3)](weight.md#零空间上只有一条标量乘子)即可。这对正谱的线性组合也可先作极化。这里 $\rho_v\le\rho$，因为是从原流真空点向量连续两次正交投影得到，投影交织 Poincaré 作用。由 (S) 的法向点界，
$$
              \rho_{\alpha_s v}([0,b])\le C b
                              \quad(b>0)
$$
对任意 $s$ 一致，故没有零质量原子。

令 $J=[1-\log B,-\log A]$，$|J|=T$，$\chi$ 是 $[1,e]$ 的指标函数。取
$$
          w=\frac1T\int_J \alpha_s v\,ds,\qquad
          w^\sharp=\int_\mathbb R \alpha_l[\chi(M) w]\,dl .
                                                               \tag{2}
$$
第二式在每个正热时间绝对收敛。具体在质量 $m\in[e^l,e^{1+l}]$ 上对时间分量的谱积分，其动量权为
$$
         \int e^{-2h E}|p|^2\frac{d^2p}{(2\pi)^2\,2E}
             \le C h^{-3}(1+hm)^2 e^{-2hm},
                         \qquad E=\sqrt{m^2+|p|^2}.
$$
空间分量把 $|p|^2$ 换成 $E^2$ 也有相同上界。因此
$$
    \|e^{-hH}\chi(e^{-l} M)\alpha_s v\|
        \le C h^{-2}\omega(h e^l),\qquad
       \omega(x)=x^{1/2}(1+x)e^{-x}.
                                                               \tag{3}
$$
右端对 $dl$ 可积，单个 $l$ 处的指标端点选择不影响积分。可测性由伸缩群的强连续性、谱投影的 Borel 可测性和热缓冲得到。各正高度相容。(2) 后一式平移积分变量就知 $\alpha_s w^\sharp=w^\sharp$。比较向量还保留 Lorentz 协变、守恒及各反射，因为选的是**不变质量**，没有截取某个固定坐标的能量。本页不要求它来自一个局域场。

设 $d\rho_\sharp$ 表示 $w^\sharp$ 的谱。对固定 $M>0$，$\chi(e^{-l} M)$ 的 $l$ 支撑长度恰为一，所以在直接积分的每一纤维可对 (2) 用 Cauchy。等价地，先将每个向量压到一个紧动量集，与任意向量配对，在该向量上也放同一谱投影，其平方范数对 $l$ 积分恰为原平方范数。对 $w$ 的平均再用一次 Cauchy。因此
$$
  \begin{aligned}
          d\rho_\sharp(M)
             &\le \int_\mathbb R \chi(e^{-l} M)
                             e^l d\rho_w(e^{-l}M)\,dl \\
             &=\left(\int_1^e\frac{d\rho_w(m)}m\right)dM
              \le\left(\frac1T\int_A^B\frac{d\rho(M)}M\right)dM .
  \end{aligned}                                                     \tag{4}
$$
第一行对非负测试 $b$ 的积分为
$$
           \int_1^e d\rho_w(m)
                      \int_{\mathbb R}e^l b(e^l m)\,dl
            =\int_1^e\frac{d\rho_w(m)}m\int_0^\infty b(M)\,dM .
$$
最后一步用 $s\in J$ 时 $[e^{-s},e^{1-s}]\subset [A,B]$。以上比较可直接在任意紧正质量段及非零空间动量的时间分量作出，通过共同的正动量权还原质量测度。

## 端点平移的余项

由 $\int\chi(e^{-l}M)\,dl=1$，两向量之差在每个固定正高度为
$$
         w^\sharp-w=\int_{\mathbb R}\chi(e^{-l}M)(\alpha_l w-w)\,dl .
$$
括号内是平均区间 $J+l$ 与 $J$ 之差。对称差长度至多 $2|l|$。由 (3)，
$$
              \|e^{-hH}(w^\sharp-w)\|
                   \le \frac{C(1+|\log h|)}{T h^2}.                \tag{5}
$$
这里用 $\omega(e^b)$ 的一阶绝对矩有限。这个比较对每个质量段都成立，没有先对 $J$ 的起点取子列。

对 $u>1$，流在原点、双磁腿间距为一，按[分谱的平面分隔](ellipse.md#分谱时先排除中段)读取 $w,w^\sharp$ 的两份无散读数，作同样的流函数和角平均，记为 $L_w,L_\sharp$。两者的流函数都可在任意一条外轴取零。实际 $w$ 是局域单流的平均，使用实际通量即可。比较向量按同一分谱页的无穷远估计 (8) 两外轴等值。两者之差只在 $u>1$ 积分，不需要经过中间轴线。

设 $u=1+t$，$x=1-|v|\in[0,1]$。流点到两磁腿间线段的距离 $d$ 满足
$$
      c\sqrt{t(t+x)}\le d\le C\sqrt{t(t+x)} .
$$
当 $|uv|\le1$ 时垂足在段内，$d=\rho\asymp\sqrt{tx}$ 且 $x\gtrsim t$，否则 $d=(t+x)/2$ 且 $x\le t$。取使流点在高度 $d/2$ 的分隔平面。磁对反射范数至多 $C d^{-2\Delta}$，用逐色 Wick 即可。故两场之差至多 $C(1+|\log t|)d^{-2-2\Delta}/T$。沿椭圆从较近外端积分 $d\psi$，每个 $dv$ 的绝对费用另有
$$
                  \rho |\partial_v z|+\rho|\partial_v\rho|
                                  \le C\sqrt{t(t+x)} .
$$
于是
$$
   |L_w(1+t)-L_\sharp(1+t)|
     \le C\frac{1+|\log t|}T
                       t^{-1/2-\Delta}
                           \int_0^1(t+x)^{-1/2-\Delta}\,dx
     \le C\frac{1+|\log t|}T t^{-2\Delta}.                          \tag{6}
$$
最后使用 $\Delta>1/2$。仅按所有角度中最短的一条分隔距离估计会多损失两个幂。

## 用三枚相邻椭圆读出通量

[焦点球对称首项](far.md)及其导数对每份真实单流的任意伸缩成立。其后在[焦点扣除](far.md#椭球端点的二阶余量)对 $L$ 的估计只用 $r=1$ 时的空间微分，不要求总场已按伸缩协变。因此
$$
                     L_w(1)=1,\qquad
                     |L_w'''(1+t)|\le C_\sigma t^{\sigma-1} .
$$
一、二阶在端点有有限值。定义 $Q_t L=3L(1+t)-3L(1+2t)+L(1+3t)$，对二次多项式它给出 $L(1)$。结合 (6)，
$$
      |1-Q_t L_\sharp|
          \le C_\sigma t^{2+\sigma}
                +C (1+|\log t|) t^{-2\Delta}/T .                   \tag{7}
$$

对比较向量 $w^\sharp$，仅用[逐初级角谐波](harmonic.md)中局限于 $u>1$ 的部分。该部分只需要齐次、守恒和协变的真空向量及其正热时间二点上界，不要 Ward 和相对局域性。因此
$$
              Q_t L_\sharp=\sum_d a_{d,1}^\sharp Y_d(t).
$$
由[横向谱估计 (6)](average.md#一个横向频率)和 (4)，有
$$
              \sum_{d:\,w_d>0}\frac{|a_{d,1}^\sharp|^2}{w_d}
                    \le \frac1T\int_A^B\frac{d\rho(M)}M .
$$
$w_d=0$ 的项本就为零。$Y_d(t)$ 在 $d$ 上指数递减，因为[径向幂级数](ellipse.md#普通微分方程与端点)给 $0<X_{\nu_d}(1+kt)\le(1+kt)^{2-d}$。由[后裔估计 (1)](descendant.md#结论)，$W(t)$ 对 $\Delta<1$ 有限。Cauchy 与 (7) 给出 (1)。

## 取固定宽度及随区间变化的宽度

每个 $X_{\nu_d}(1+s)$ 是一份概率测度的 Laplace 变换。确实径向幂级数按在一处的值归一后，是 $(1+s)^{-b}$、$b\ge0$ 的正凸组合，每项用 Gamma 积分即可。因此 $Y_d(t)$ 是同一概率测度对 $1-(1-e^{-xt})^3$ 的积分，有 $0<Y_d(t)\le1$。由 (1) 先取足够小的 $t$ 再取 $T$ 足够大，知至少一份 $w_d>0$，故所有 $W(t)>0$。

若有 $d>2$ 的一枚 $w_d>0$，则
$$
           X_{\nu_d}(1+t)=1+\tfrac12\nu_d t\log t+c_d' t+o(t).
$$
这是因为 $(u^2-1)X''=\nu_d X$ 以及 $X(1+t)=1+O_d(t(1+|\log t|))$，二阶导扣去 $\nu_d/(2t)$ 后余项可积。于是
$$
          Y_d(t)=1+\tfrac32\nu_d t\log(3/4)+o(t).
$$
在 $\mathcal W$ 有限时，其余 $Y$ 全部至多一，故 $W(t)\le\mathcal W-c t$。对足够小的固定 $t$，$(1-C_\sigma t^{2+\sigma})^2/W(t)>1/\mathcal W$，由 (1) 展开平方并将有界长度的区间吸收在常数中，得到严格增益。一般情形只用 $W(t)\le\mathcal W$，对充分大 $T$ 取 $t=T^{-1/(2+\sigma+2\Delta)}$，即得第二条。这里没有假定逐点质量谱已有密度。
