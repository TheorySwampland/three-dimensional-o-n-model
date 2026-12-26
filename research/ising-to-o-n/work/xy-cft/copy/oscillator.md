# 只在一枚磁点上测正振子的谱底

**条件定理，研究推导待复核。** 在三维零场自由 XY、$\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。用[一次空间的质量坐标](../atlas/causal.md)，在去掉 $p,Y$ 后的重数空间 $\mathcal K$ 上置
$$
   d=\Delta-\tfrac12\in(0,\tfrac14),\qquad
   R=\widehat R,\qquad H_*=\mathsf M^2/4,\qquad
   Q_*=R^2,\qquad K_*=H_*+Q_* .
$$
$K_*$ 按闭形式相加。其形式域稠密，可用 $R$ 上光滑有界支撑截断及[质量的有限传播](../modular/pencil.md#局部相位的精确系数)。这里 $R$ 为**外楔交**半径。第一磁分量在 $\mathcal K$ 的一次空间是 $L^2(\mathbb R_+,m^{2d-1}dm)$ 的等距像，$m$ 代表物理质量。在此记其嵌入为 $I$，$I$ 交织质量算子。以 $\gamma$ 表 $m$ 坐标恒等于一的广义向量经 $I$ 的像。它是 $\operatorname{Dom}(1+H_*)^{1/2}$ 上的连续读数，因为
$$
             \int_0^\infty \frac{m^{2d-1}}{1+m^2/4}\,dm<\infty .
$$
这正是一枚磁点的真空标签，保留 $p,Y$ 时再乘 $p$ 上的常数及 $Y$ 上的点质量。对有界谱集 $E$ 用 $K_*$ 记 $\mathbf1_E(K_*)\gamma$ 是有意义的，因为 $H_*\le K_*$。

## 结论

若
$$
                   \boxed{\quad
                \mathbf1_{[0,d)}(K_*)\gamma=0 ,
                         \quad}                                     \tag{1}
$$
则全部磁矩共形。等价地，若磁场不共形，存在 $0\le b<d$ 使对一切 $t>0$ 有
$$
                \langle\gamma,e^{-tK_*}\gamma\rangle
                                      \ge c\,e^{-bt}
$$
且 $c>0$。这里“等价”指两种充分条件的逆否关系和正谱 Laplace 表示，并未断言全磁共形会使任意外楔交都等于内磁代数。未在 XY 证明 (1)。

只需 (1) 的原因是，若不共形，有一枚高斯向量的能量严格低于 $d$。还须排除这枚高斯能看到低谱而磁点本身看不到低谱的情形。下面的定量步骤使用 $d<1/4$。

## 高斯向量和半径误差

采用[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)，从质量 $m$ 转到半径 $r$，把一次嵌入记作 $J$，一次半径 $R_1$ 乘 $r$。在 $x=\log r$ 的 Lebesgue 坐标取
$$
     g_t(x)=c_d\, t^{-d} e^{dx}\exp(-e^{2x}/t),\qquad t>0 .
$$
选 $c_d>0$ 使 $\|g_1\|=1$。则 $Jg_t$ 是 $e^{-tH_*}\gamma$ 乘同一正常数，$\|g_t\|=t^{-d/2}$，且
$$
             H_*Jg_t=-J g'_t,\qquad
             R_1^2g_t=t^2g'_t+dt\,g_t .
$$
这里撇号为对 $t$ 求导。记
$$
 \begin{aligned}
         T f&=J R_1^2 f-Q_*Jf,\\
      \mathcal E[f]&=\|R_1 f\|^2-\|R J f\|^2,\qquad
       \delta=\mathcal E[g_1] .
 \end{aligned}
$$
由[半径的同阈值比较](../atlas/causal.md#三种半径)，$\mathcal E\ge0$，且 $\|Q_*J f\|\le\|R_1^2 f\|$，这是分别对二次和四次矩作尾积分。展开范数即有
$$
              \|Tf\|^2\le 2\Re\mathcal E(R_1^2f,f) .               \tag{2}
$$
所取测试均有所有半径矩。用 $g_t$ 的两个等式得
$$
              K_*Jg_t=(t^2-1)Jg'_t+dtJg_t-Tg_t,\qquad
              \langle Jg_1,K_*Jg_1\rangle=d-\delta .                \tag{3}
$$
确实 $Jg_t$ 在两个算子域中，属于形式和的算子域。

若不共形，则 $\delta>0$。由[外楔交的质量差](../atlas/causal.md#质量差与零半径)，
$$
        \mathcal E[f]=\int_{\mathbb R} b_o(s)
                              |\widehat{e^x f}(s)|^2\,ds,\qquad
           b_o(s)=1-\|u(s+i)\|^2 ,
$$
其中 $u$ 为上半平面的解析收缩向量。$b_o$ 处处正，否则由内点取等及[同一公式与逐频下界](../atlas/lower.md)已经共形。以下假定 $\delta>0$ 且磁场不共形。

## 对一枚温度导数的控制

有两个界，
$$
 \boxed{\qquad
    \|Tg_t\|\le\sqrt{1+d}\,\sqrt\delta\,t^{1-d/2},
    \qquad
    \|Tg'_t\|\le\tfrac{13}4\sqrt\delta\,t^{-d/2} .
        \qquad}                                                     \tag{4}
$$
由伸缩，只需在 $t=1$ 证明。写 $g=g_1,\ v=g'_1,\ \delta_1=\mathcal E[v]$。伸缩给 $\mathcal E[g_t]=t^{1-d}\delta$ 及 $\mathcal E[g'_t]=t^{-1-d}\delta_1$。在 $t=1$ 微分，合用 $R_1^2g=v+d g,\ R_1^2v=g''_1+(d+2)v+d g$ 与 (2)，得到
$$
        \|Tg\|^2\le(1+d)\delta,\qquad
        \|Tv\|^2\le(3+d)\delta_1+d(1-d)\delta .
$$

以下给出足够的 $\delta_1/\delta$ 上界。将 $|\widehat{e^x g}(s)|^2 ds$ 除以全质量得到偶概率 $w(ds)$。因
$$
       e^x v=\tfrac12(1-d-\partial_x)(e^x g),
$$
有
$$
        4\delta_1/\delta
             =(1-d)^2+\frac{\int s^2 b_o(s)w(ds)}{\int b_o(s)w(ds)}.
$$
解析收缩向量在 $s+i$ 处向自身的单位方向投影，用标量 Schwarz–Pick 得 $|b'_o(s)|\le b_o(s)$。若该向量为零则导数为零。由此 $e^{-s} b_o(s)$ 和 $e^{-s} b_o(-s)$ 在 $s\ge0$ 均不增。按 $e^s w(ds)$ 在正半轴作概率，递增的 $s^2$ 与上述和的协方差非正。因此
$$
   \frac{\int s^2 b_o(s)w(ds)}{\int b_o(s)w(ds)}
     \le \frac{\int_0^\infty s^2 e^s w(ds)}{\int_0^\infty e^s w(ds)}
     \le \frac{M''(1)}{M(1)-1/2},\qquad
       M(a)=\int e^{as}w(ds)=(\cos a)^{-1-d}\quad (|a|<\pi/2).
$$
最后的积分用 $e^x g(x)$ 在 $x-ia/2$ 上取平方范数，实轴换元即可。移动 Fourier 线时，整段内在右端有双指数衰减，左端有指数衰减。由 $0.54<\cos1<0.541$，
$$
  \frac{M''(1)}{M(1)-1/2}=
   \frac{(1+d)\sec^2 1+(1+d)^2\tan^2 1}{1-\tfrac12(\cos1)^{1+d}}
                             <\tfrac{45}4 .
$$
所以 $\delta_1\le(49/16)\delta$，代入即得 (4)。

## 沿低谱积分

令 $P=\mathbf1_{[0,d)}(K_*)$，$F(t)=P Jg_t$。由 (1) 得 $F(0+)=0$，因 $e^{-tH_*}\gamma\to\gamma$ 在 $H_*$ 的形式域对偶中强收敛，而 $P$ 的像到形式域有界。由 (3)，
$$
            (1-t^2)F'(t)=(dt-K_*)F(t)-PTg_t .
$$
在 $P$ 的像中令
$$
        W(t)=(1-t^2)^{d/2}e^{K_*\operatorname{artanh} t}
                               \qquad(0\le t<1) .
$$
有 $(1-t^2)^{d/2}\le W(t)\le(1+t)^d$。由 $PTg_1=(d-K_*) F(1)$，
$$
  \frac d{dt}\big(W(t)(F(t)-F(1))\big)
       =-\frac{d W(t)}{1+t}F(1)
          -\frac{W(t)}{1-t^2}PT(g_t-g_1).
$$
积分到一，左端的上边值为零。右侧第一项移到左侧，所得乘 $F(1)$ 的算子至少为 $1+d/2$，这是因为 $W(t)\ge1-t^2$。因此
$$
     (1+d/2)\|F(1)\|
          \le \int_0^1\frac{(1+t)^{d-1}}{1-t}
                                      \|T(g_t-g_1)\|\,dt
          \le 2.21\sqrt\delta .                                      \tag{5}
$$
为核对末项，在 $0<t\le1/2$ 用 (4) 第一式的两份以及 $1+t^{7/8}\le(17/16)(1+t)$。后一式由 $t^{7/8}-t$ 的最大值 $(7/8)^7/8<1/16$ 得到。用 $(1+t)^{1/4}\le1+t/4$ 积分，系数至多
$$
             \sqrt{5/4}\,(17/16)\left(\tfrac54\log2-\tfrac18\right)<0.89 .
$$
在 $1/2\le t<1$ 对 (4) 第二式积分，系数至多
$$
                  \tfrac12\,(13/4)\,2^{1/8}(3/2)^{-3/4}<1.32 .
$$

最后 (3) 给
$$
           \delta
              \le d\|F(1)\|^2
              \le \frac{d\cdot 2.21^2}{(1+d/2)^2}\delta
              <\delta ,
$$
其中 $0<d<1/4$。矛盾，得结论。证明只用外楔交的正振子。没有要求该正振子的底层离散，亦没有要求磁点看见全部低谱。
