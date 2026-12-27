# 齐次势核的半锥检验

**研究推导，待复核。** 三维，$1<\lambda<2$，$p=3-\lambda$。先只在连续势核
$$
            U(x)=\alpha|x|^{-\lambda},\qquad\alpha>0
$$
上计算。$Z$ 是从零出发、势核为 $U$ 的各向同性稳定过程，即[参考首铃](../frame/ring.md)的齐次情形。以自然对数计长度，球面用 $d\nu=d\Omega/(2\pi)$，全球质量为二。$W\ge0$ 是球面上的有界函数，此页用它表示角权。令
$$
 v(x)=\frac1{2\pi\alpha}|x|^{-p} W(x/|x|),\qquad
 v_L=v\,\mathbf1_{\{1<|x|<e^L\}},\qquad K_L=\sqrt{v_L}\, U\sqrt{v_L} .
$$
$U$ 放在算子中表示卷积。$t>0$，$\tau_L$ 是速率 $t v_L$ 的首个标记，若无则取无穷。

## 两项费用

在 $\mathbb R\times S^2$ 上用卷积核
$$
      k(d,\omega,\theta)=(2\cosh d-2\omega\cdot\theta)^{-\lambda/2}.
$$
令 $A_\xi$ 为该核对 $d$ 的 Fourier 变换（前向不放常数）乘左右各一份 $\sqrt W$，作球面算子。另令
$$
 \mathcal A_b=\sqrt W\,\left[\int_\mathbb R e^{(\lambda/2+b)d}
                              k(d)\,dd\right]\sqrt W .
$$
后一式先在 $-\lambda<b<0$ 定义，随后按下节延拓。固定 $0<\beta<1$。若每个 $0<b\le\beta$ 有
$$
                  \inf\sigma(\mathcal A_b)<-1/t ,
                                                                    \tag{1}
$$
则
$$
 \boxed{\qquad
  \Pr_0\{\tau_L=\infty\}
   +\mathbb E_0[e^{-L}|Z_{\tau_L}|\,;\ \tau_L<\infty]
                    \le C e^{-\beta L}.
        \qquad}                                                    \tag{2}
$$

用 $A_\xi$ 计算另一项。固定 $h>0$，令
$$
   C_4=\frac h{2\pi}\sum_{j\in\mathbb Z}\operatorname{tr} A_{jh}^4 ,
                 \qquad D\ge\|A_0\| .
$$
若 $t D<1$，则
$$
 \boxed{\begin{aligned}
       \|K_L\|&\le D,\qquad \operatorname{tr}K_L^4\le L C_4,\\
       -\tfrac12\log\det(I-t^4K_L^4)
             &\le L C_4\frac{-\log(1-t^4D^4)}{2D^4}.
 \end{aligned}}                                                    \tag{3}
$$
[半球估计](estimate.md)中 $t=1/5,\ \beta=1493/10000$，在 $\lambda=15/8$ 处右端的单位长度费用小于 $0.02321$。

## 球面乘子

去掉两份 $\sqrt W$ 后，$A_\xi$ 在 $l$ 阶球谐上的乘子为
$$
 \begin{aligned}
  C_\lambda&=\frac{\sqrt\pi\,\Gamma(p/2)}{2\Gamma(\lambda/2)},\qquad
  a_l=\frac{2l+\lambda}{4},\\
  \mu_l(\xi)&= C_\lambda\,
       \frac{\Gamma(a_l+\mathrm i\xi/2)\Gamma(a_l-\mathrm i\xi/2)}
            {\Gamma(a_l+p/2+\mathrm i\xi/2)\Gamma(a_l+p/2-\mathrm i\xi/2)} .
 \end{aligned}                                                     \tag{4}
$$
$\mathcal A_b$ 取 $\xi=\mathrm i(\lambda/2+b)$。为核对常数，对球谐 $Y_l$ 用
$$
  \mathcal F\big[|x|^{-u}Y_l(\widehat x)\big]\,(\zeta)
      =(-\mathrm i)^l 2^{3-u}\pi^{3/2}
          \frac{\Gamma((3+l-u)/2)}{\Gamma((l+u)/2)}
           |\zeta|^{u-3}Y_l(\widehat\zeta).
$$
在 $0<\Re u<3$，将 $|x|^{-u-l}$ 写成
$\Gamma((u+l)/2)^{-1}\int_0^\infty s^{(u+l)/2-1}e^{-s|x|^2}ds$，乘齐次调和多项式 $|x|^lY_l$。对高斯变换乘这份多项式的微分形式，迹项因调和性消去，换元 $|\zeta|^2/(4s)$ 即得。各式可先配快速下降测试积分。现在用核 $|x|^{-\lambda}/(2\pi)$ 卷积，取 $u=3-\lambda/2-\mathrm i\xi$，输出指数 $u-p$。这份卷积在非零点绝对收敛，频率乘法也可先将幂核的高斯积分截到紧区再放开。取变换常数之比给 (4)，径向按对数写即为上述 $k$ 的乘子。

对 $-\lambda<\Re b<1$，从 $e^{\lambda d/2}k(d)$ 扣除 $\mathbf1_{d>0}$ 倍的常数核。余核乘 $e^{bd}$ 后在两端指数可积，扣项的变换补回 $-1/b$ 倍的常数核。原点附近的球面算子范数一致有界，因为 $\lambda<2$，先按球面行和即可。这样得到紧算子的亚纯延拓，紧性可由删去小角邻域再取范数极限看出。实 $0<b<1$ 时 (4) 只有 $l=0$ 为负，因此乘回两份 $\sqrt W$ 后负谱至多一维。

## 不截外端的首铃

直接为 $v\mathbf1_{\{|x|>1\}}$ 放标记。速率有界，虽总标记数不必可积，仍可定义第一次响铃。令 $s=\log|x|$，以 $p_1(s,\omega)\sqrt{W(\omega)}\,ds\,d\nu$ 表首铃位置的子概率，取 $s>0$，在零权处令 $p_1=0$。全部标记的强度测度是 $tW\,ds\,d\nu$，故 $0\le p_1\le t\sqrt W$。由第一次响铃后重启，若
$$
            J(d)=\sqrt W\,e^{\lambda d/2}k(d)\sqrt W ,
$$
则对 $s>0$ 有
$$
            p_1(s)+t\int_0^\infty J(s-u)p_1(u)\,du=t\sqrt W .
                                                                    \tag{5}
$$
这里 $e^{\lambda d/2}k$ 是从半径 $e^u$ 出发到半径 $e^s$ 的势核与从零出发的势核之比。

首铃总质量等于一。将 (5) 与 $\sqrt W$ 配对，$s\to\infty$ 时积分项在不含 $t$ 的单位趋于 $\int W\,d\nu$ 乘首铃总质量。对固定 $u$ 是核的极限，余下用 $\sup_{d,\theta}\int W(\omega)e^{\lambda d/2} k(d,\omega,\theta)\,d\nu(\omega)<\infty$ 支配。若首铃总质量不足一，首铃的径向密度最终有严格正底，矛盾。

在 $-\lambda< b<0$ 作变换 $\widehat p_1(b)=\int_0^\infty e^{bs}p_1(s)\,ds$。将 $s$ 的卷积积分补到全轴，
$$
       (I+t\mathcal A_b)\widehat p_1(b)
          =-\frac{t}{b}\sqrt W+
              t\int_{s<0<u}e^{bs}J(s-u)p_1(u)\,du\,ds .            \tag{6}
$$
末项在 $\Re b>-\lambda$ 全纯，因 $p_1$ 在球面二阶范数一致有界，$J(d)$ 在负无穷有 $O(e^{\lambda d})$ 估计。

在 $0<b\le\beta$，(1) 及至多一个负特征值保证左边算子可逆。零点附近先去掉 $l=0$ 的秩一项，其余算子加恒等阵在零点正定，故邻域中可逆。加回秩一项的公式给亚纯逆。于是 (6) 给标量
$\langle\sqrt W,\widehat p_1(b)\rangle$
沿实轴直到 $\beta$ 及其邻域的解析延拓，零点的极点因左极限有限而可去。

该标量是非负测度的指数矩，所以在 $\beta$ 的积分本身有限。具体地，若首个收敛边界 $b_*\le\beta$，在此点有解析圆盘。从左边任一充分近点展开，级数半径超过到 $b_*$ 的距离，系数由非负积分给出，单调收敛即矛盾。

以相同的标记取回 $v_L$。无限实验的首铃若在 $s\le L$，两实验的首次位置相同。否则在 (2) 左边的总贡献至多为该事件的概率。用
$\min(1,e^{s-L})\le e^{\beta(s-L)}$
及刚得的指数矩便得 (2)。这一步避免在有限区间的外端对有号余核作单边截断。

## 四次迹

将 $L^2(dx)$ 酉变到 $ds\,d\nu$，乘子为 $\sqrt{2\pi}e^{3s/2}$。$K_L$ 即核 $\sqrt W k\sqrt W$ 对长度 $L$ 的压缩。全轴范数至多 $\|A_0\|$，因实频的球面核逐项由零频控制。

将四次迹的四个径向变量固定其一后放开其余三个，按核非负，每单位长度的积分不超过周期 $2\pi/h$ 下把 $k$ 作周期化后的四次迹除以周期。确实三个自由变量各自按周期分块，在周期乘积中这只保留绕数为零的项。周期化算子分频率的块正是 $A_{jh}$。四次迹的核公式也可直接对平方后的核作二阶范数，用非负积分及截断恢复。级数有限性由[尾项估计](estimate.md#两个无穷尾)给出，亦可在任一固定 $1<\lambda<2$ 用同样的幂计。最后对每枚非负特征值 $0\le a\le D$ 用
$-\log(1-t^4a^4)\le -(a/D)^4\log(1-t^4D^4)$
即得 (3)。
