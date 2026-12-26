# 不用符号的双腿维数判据

**条件定理，研究推导待复核。** 采用[椭球余弦等式](cylinder.md)的磁共形子列 M 和 (S)，另取 $1/2<\Delta<3/4$。不假设应力张量、自旋一系数同号或根 Casimir 指数矩。记 $d,l$ 为反对称两磁腿可见的初级维数与自旋。以下给一条**纯磁谱的充分条件**，尚未在 XY 证明。

## 条件与结论

设存在 $\delta\ge2\Delta-1$、$\eta\ge0$ 满足 $\eta>2\Delta-5/4$，及一个固定正整数 $L$，使
$$
    \begin{array}{ll}
        l=1,\ d>2: & d\in 2+\delta+2\mathbb Z_{\ge0},\\
        l>L:        & d-l\in 1+\eta+2\mathbb Z_{\ge0}.
    \end{array}                                                     \tag{1}
$$
各列可以缺项。$1<l\le L$ 不限维数。也可只对所用平均中 $a_{d,l}\ne0$ 的指标要求 (1)，这个版本涉及原流。则
$$
                      \boxed{\qquad B_J>0.\qquad}                  \tag{2}
$$
更准确地，每一份满足条件的[对数伸缩平均](ellipse.md#结论)均有 $a_{2,1}=1$，$a_{d,1}=0$ 于 $d>2$，且 $l>L$ 的所有系数为零。若 $L=1$，这份平均的整个互离两磁三点就是[规范形状](normal.md#识别单键的三点)。这里未把平均的识别直接传给任一时刻的原流。

特别可取 $\eta=\delta=2\Delta-1$，即除 $(2,1)$ 及有界个自旋以外的相应维数落在 $2\Delta+l+2\mathbb Z_{\ge0}$ 上。若连 $(2,1)$ 也没有而其余满足 (1)，则与 M 和 (S) 给出的单位 Ward、局域流上界不相容。只知道维数渐近接近这样的数列尚不足以用本证明。

## 角系数的一致累计界

取归一的实自旋 $l$ 张量初级 $O^{d,l}(n)$，按单位方向 $n$ 取无迹对称幂并归一为
$$
       \langle O^{d,l}(n),O^{d,l}(m)\rangle=P_l(n\cdot m).
$$
这是球谐加法式，也可由固定 $m$ 的轴对称球谐在 $m$ 处为一确定。记 $c_{d,l}$ 为除掉磁二点后在该初级上的点裂系数，使 $rn/2,-rn/2$ 的首项为 $c_{d,l} r^d O^{d,l}(n)$。令 $C_{d,l}$ 为伸缩平均的流真空向量在该块的法向二点振幅，见[平均的代价 (3)](average.md#伸缩平均和投影的代价)，故 $\sum C_{d,l}\le C$。则
$$
        |a_{d,l}|\le C\, 2^d |c_{d,l}|\sqrt{C_{d,l}}\,
                                  \frac{d^{1/4}}l .                  \tag{3}
$$

确实在[首项 (4)](harmonic.md#先按初级分开)取 $N$ 为时间方向，$i$ 为切向，沿第 $i$ 轴对 $n$ 在 $N$ 处求方向导数。这时右侧给 $-d K_{d,l}/2$ 乘距离的 $-d-2$ 次幂，使用 $P'_l(1)=l(l+1)/2$。左侧是 $-4\pi c_{d,l}$ 乘一枚切向流与 $\partial_{n_i}O^{d,l}(N)$ 的二点。后者初级的该导数范数为 $\sqrt{l(l+1)/2}$，沿时间轴的反射平方对应此范数平方乘距离的 $-2d$ 次幂。

在正时间的能量谱上用 Cauchy，而非只在一个高度用它。两份自二点的时间谱密度分别为
$$
           C_{d,l}\frac{E^3}{\Gamma(4)},
             \qquad\frac{l(l+1)}2\frac{E^{2d-1}}{\Gamma(2d)} .
$$
这是相应 Laplace 变换的唯一性，先给真空点向量各留固定正热时间即可。对交叉谱取模，乘 $e^{-E}$ 积分，得到
$$
          |K_{d,l}|\le C |c_{d,l}|\sqrt{C_{d,l}}\,
                        \frac l d\frac{\Gamma(d+2)}{\sqrt{\Gamma(2d)}} .
$$
由 Gamma 倍乘及比值界，末比至多 $C 2^{-d}d^{7/4}$。再用[角系数定标](harmonic.md#排除其它角项)中 $H_{d-2}(1)\le C2^d d^{-1/2}$，即得 (3)。

逐色 Wick 在球内一对半径 $e^{-1/D}$ 的磁腿上直接给
$$
                  \sum_{d\le D,l}4^d c_{d,l}^2\le C D^{4\Delta}.
$$
这里不取角平均，反射平方单方向的最短距离为 $\asymp D^{-1}$。各初级的正交投影可同时保留，系数的 $e^{-2d/D}$ 在此范围有下界。由 (3)，对每个 $D\ge2$，
$$
             \boxed{\qquad
             \sum_{D\le d<2D,l} l |a_{d,l}|
                              \le C D^{2\Delta+1/4}.
                     \qquad}                                       \tag{4}
$$
自旋一单独还有[后裔估计](descendant.md#结论)及[绝对求和](average.md#绝对求和与取等)给出的
$$
      \sum_{d>D}|a_{d,1}|
          \le \left(\pi\sum_{d>D} C_{d,1}\sum_{d>D}w_d\right)^{1/2}
                          =o(D^{-(3/2-2\Delta)}).                   \tag{5}
$$
这里需要严格小量，在 $\delta=2\Delta-1$ 时会用到。

## 沿一族曲线读取空区

对 $|s|<1/4$，取 $v=s\cos t$。这条曲线在 $|t|<\pi/2$ 时满足[余弦等式 (2)](cylinder.md#结论)的条件。令 $\alpha=1/2+\eta+2n$，$n$ 为非负整数。则
$$
     \sum_{d,l} a_{d,l}\int_{-\pi/2}^{\pi/2}
                (\cos t)^\alpha\cos((d-3/2)t)P_l'(s\cos t)\,dt
         =\int_{-\pi/2}^{\pi/2}(\cos t)^\alpha\cos(t/2)\,dt .
                                                               \tag{6}
$$
先在端点删去宽 $\epsilon$ 的邻域，乘一枚在距端点 $2\epsilon$ 以上为一、第 $k$ 阶导数至多 $C_k\epsilon^{-k}$ 的光滑截断。此时先对 $B$ 加正实部阻尼再撤去即可。下面证明可逐项撤此截断。

将 $P'_l(s\cos t)$ 展成次数至多 $l-1$ 的 Fourier 多项式。其系数绝对和至多 $C l$。确实 $|x|\le1/4$ 时 $|P'_l(x)|\le C\sqrt l$，用 Parseval 及 Cauchy 即可。此点界可由
$$
          P_l(x)=\frac1\pi\int_0^\pi
               (x+\mathrm i\sqrt{1-x^2}\cos y)^l\,dy
$$
求导，括号的模至多 $e^{-c\sin^2 y}$，剩余积分至多 $C/\sqrt l$。积分公式由对 $l$ 求生成函数及余弦积分即得。频率 $|k|>l/2$ 的系数还至多 $C l^2 e^{-c l}$。将 $t$ 沿虚轴移小的固定 $h$，$\arccos(s\cos(t+\mathrm i h))$ 的虚部绝对值至多 $|h|/3$。这是因为实轴导数模至多 $1/\sqrt{15}<1/3$。用[正 Fourier 系数的生成函数](cylinder.md#一维变换)在此带上的上界 $C l^2 e^{l|h|/3}$ 即得。

$(\cos t)^\alpha$ 乘上述截断后的 Fourier 积分至多 $C_\alpha (1+|p|)^{-1-\alpha}$，一致于 $\epsilon$。在距端点 $r$ 的二进层上直接积分和作 $k>1+\alpha$ 次分部积分，取 $C_k r^{1+\alpha}\min(1,(|p|r)^{-k})$ 再求和。对 $|k|\le l/2$，$|d-3/2\pm k|\gtrsim d$，有界的 $d$ 另归常数。对高频部分，若 $d\ge 2l+4$ 仍有同一比较，否则用指数尾。故 (6) 中每个带截断的积分至多 $C_\alpha l d^{-1-\alpha}$。按 (4) 与 $1+\alpha>2\Delta+1/4$ 绝对可和，撤去阻尼与端点截断均合法。

## 逐层消去无界的自旋

记 $I_\alpha(q)=\int_{-\pi/2}^{\pi/2}(\cos t)^\alpha\cos(qt)\,dt$。则
$$
      I_\alpha(\alpha)=\pi 2^{-\alpha},\qquad
      I_\alpha(\alpha+2k)=0\qquad(k\ge1,\ k\text{ 为整数}).
$$
首式用 $(\cos t)^\alpha e^{\mathrm i\alpha t}=2^{-\alpha}(1+e^{2\mathrm i t})^\alpha$，先把指数项乘 $r<1$ 再积分。其次由对 $(\cos t)^{\alpha+1}\sin((q+1)t)$ 求导积分，得到 $(\alpha+q+2)I_\alpha(q+2)=(\alpha-q)I_\alpha(q)$。

按 (1) 将 $l>L$ 处的频率写成
$$
             d-3/2=l-1+1/2+\eta+2m,
                              \qquad m\ge0\text{ 整数}.
$$
在 (6) 中，$m>n$ 的项恒为零，因为与 $P'_l(s\cos t)$ 的任意 Fourier 频率相加减后都是 $\alpha$ 加一个严格正偶数。$m=n$ 时只有最大的 $l-1$ 次谐波留下，给出 $c_{\alpha,l} s^{l-1}$，$c_{\alpha,l}\ne0$。这由 $P'_l$ 的首项及 $I_\alpha(\alpha)\ne0$ 得到。

先取 $n=0$。$l\le L$ 的全部贡献是次数至多 $L-1$ 的多项式，因为有上一节的一致收敛。故 $m=0,l>L$ 的这些幂次组成的级数在 $|s|<1/4$ 恒等于一份低次多项式，所有相应的 $a_{d,l}$ 必为零。再逐次增加 $n$，$m<n,l>L$ 的系数已经消去，另两种位置按相同证明处理。因此 $l>L$ 的所有系数都为零。此处不要求较低自旋上也有同一个余项 $\eta$。

## 圆盘边值排除没有零层

既然只余有限多个角多项式，[余弦等式 (2)](cylinder.md#结论)在每个 $|t|<\pi/2$ 都可按 $P'_l(v)$ 比较各项。具体可在 $|v|<\cos t$ 内选固定的足够多点，有限矩阵求逆就给各角系数的边值。$P'_1=1$，从而
$$
           \sum_d a_{d,1}\cos((d-3/2)t)=\cos(t/2)
                                \qquad(|t|<\pi/2).                 \tag{7}
$$
即使不对高自旋作 (1) 的要求，只要 (7) 由其它方法成立，以下证明仍适用。

令 $a_0=a_{2,1}$，没有该项时取零。$b_n=a_{2+\delta+2n,1}$，空缺取零。写 $\gamma=3/2-2\Delta\in(0,1/2)$，由 (5)，
$$
               f(w)=\sum_{n\ge0}b_n w^n
$$
在闭单位圆盘连续，且 $f(-1+r)-f(-1)=o(r^\gamma)$。确实用 $|1-(1-r)^n|\le\min(nr,1)$，按二进段求和即可。置 $p=1/2+\delta\ge1-\gamma$，$c=1-a_0$。令 $H(w)=(1+w)^p f(w)$，幂在圆盘内取正实轴上的正支。取 $\theta=-2t$，(7) 给
$$
           \Re H(e^{\mathrm i\theta})
               =c(2\cos(\theta/2))^p\cos(\theta/4)
                                        \qquad(-\pi<\theta<\pi).
                                                               \tag{8}
$$
假设 $c\ne0$。若 $p\ge1$，Poisson 积分在 $w=-1+r$ 的绝对值至少为 $c' r$，$p=1$ 时至少为 $c'r\log(1/r)$。这是因为 (8) 通体同号，距端点角距 $u$ 时 Poisson 核为 $\asymp r/(r^2+u^2)$。这与 $|H(-1+r)|\le C r^p$ 矛盾。

若 $1/2<p<1$，减去 $c_0(1+w)^p$，其中
$$
                 c_0=c\frac{\cos(\pi/4)}{\cos(p\pi/2)} .
$$
所得实部的边值等于 $(2\cos(\theta/2))^p$ 乘
$c\cos(\theta/4)-c_0\cos(p\theta/2)$。后一项在两个端点为零，内部均非零同号。确实 $\cos(\theta/4)/\cos(p\theta/2)$ 随 $|\theta|$ 严格增加。故此边值在端点为 $O(u^{p+1})$，Poisson 积分除以 $r$ 后由支配收敛趋向非零常数 $C_0$。$H$ 在实轴为实，因而
$$
                   f(-1+r)=c_0+C_0 r^{1-p}+o(r^{1-p}).
$$
与 $1-p\le\gamma$ 和 (5) 的严格小量矛盾。两种情况均得 $c=0$。此时 $H$ 在圆内实部为零且实轴为实，故恒零。于是 $a_0=1$ 且 $b_n=0$ 对全部 $n$ 成立。由[零层的识别](casimir.md#非负算子和零空间)得 (2)。本证明只给谱条件下的蕴涵，没有将普遍的磁初级谱压到 (1) 的数列上。
