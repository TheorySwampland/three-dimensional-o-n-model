# 给定两块的配对次数后重抽真实半径

研究推导，待复核。取[固定真实半径](radius.md)的模型及 $\lambda$，任意 $N\ge3$，体积 $V$，$d=N-2$。记 $b_i=1-a_i$，$f=h/\sqrt2$，$X,Y$ 在活动块，$Z$ 在被动块。给定 $a$ 后，两个方向图独立。定义
$$
  x_i=\mathbb E[X_i\mid a],\qquad y_i=\mathbb E[Z_i\mid a],\qquad
  F=f\sum_i x_i,\qquad P=f\sum_i y_i,\qquad
  q_i=a_i b_i\,\partial_{a_i} F .
$$
$A_i,D_i$ 是活动块的二、三次角荷，均乘回实际半径。用 $\mathbb E$ 对 $a$ 及额外抽样平均。

## 两块记录和一项精确平方界

在给定 $a$ 的两个角配分上分别按普通键和场的幂展开，记活动块和被动块在 $j$ 处的半度数为 $m_j,n_j$，包括场腿。这里多分量图用实坐标展开，逐项在每一轴只允许偶次。另在每处加独立的 Poisson 记录，分别以 $t a_j,t b_j$ 为均值，其和为 $K_j$，其中 $t\ge0$ 是任意实数。记 $\mathcal R$ 为两份次数表和两份记录，允许保留每条边的各轴重数。令
$$
                  d_j=1+d/2+m_j+n_j+K_j .
$$
有
$$
 \boxed{\qquad
     \mathbb E\sum_j
          \frac{\big(\mathbb E[q_j\mid\mathcal R]\big)^2}{d_j}
               \le \frac14\,\operatorname{Var} F
               \le C V h M .
          \qquad}                                                     \tag{1}
$$
这里 $q_j$ 是在**真实半径**上计算的导数。特别地，不需要把它换成给定次数后改变先验的导数。

事实上给定 $\mathcal R$ 后，各点的 $a_j$ 独立且服从 $\operatorname{Beta}(\alpha_j,d_j-\alpha_j)$，其中 $\alpha_j=1+m_j$ 加本点第一份 Poisson 数。这是因为已取到的普通幂次在半径上只给单项式，而两个 Poisson 指数之积为常数。分部得
$$
     \mathbb E[q_j\mid\mathcal R]
                =\mathbb E[(d_j a_j-\alpha_j)F\mid\mathcal R].
$$
右侧各个中心读数彼此正交，方差为 $\alpha_j(d_j-\alpha_j)/(d_j+1)\le d_j/4$。Bessel 不等式和全方差给第一步。沿真实场方向的总自旋方差为 $V M'\le VM/h$，正交方向为 $VM/h$，用条件 Jensen 即得第二步。

## 重抽时高响应的保留概率

以下取[弱场原幂同阶](pressure.md)的 $M=u^5,\ h\asymp u^{11},\ h(M-hM')\gtrsim u^{16}$。固定位置 $i$。存在充分小的 $c>0$ 与充分大的 $C$，使事件
$$
   I=\{c\le a_i\le 1-c,\ cu\le x_i\le Cu,\quad
             c u^4\le q_i\le C u^4,\quad c u^4\le A_i\le C u^4\}
$$
满足
$$
                 \mathbb E[y_i\mathbf1_I]\asymp u^{11}.
                                                                    \tag{2}
$$
以 $y_i\mathbf1_I$ 改权并归一，记概率为 $\mathbb P_* $。先按原核给定 $a$ 抽取 $\mathcal R$，再按通常的独立 Beta 核抽取 $a'$。对任意 $\eta>0$ 有
$$
 \boxed{\qquad
      \mathbb P_*\{y_i(a)\le u^{3+\eta},\
                                      q_i(a')\ge c u^4/2\}
                     \le C u^{\eta/2}\sqrt{1+t} .
             \qquad}                                                  \tag{3}
$$
所以在被动磁化不超过该门槛的部分，即使共同记录的精度趋于无穷，只要 $t=o(u^{-\eta})$，重抽后的响应保留概率仍趋零。这里说的是与该部分的联合概率，未预设这一部分本身的概率。

为证明 (2)，用 $X,Z$ 共同转动，有
$$
     2\,\mathbb E\sum_i x_i y_i \partial_{a_i} F
       =\mathbb E[F(F-P)]
       \ge -\operatorname{Cov}(F,P)
       = V h(M-hM')/4 .
$$
第一步是[两块分量的分部](convex.md#改变块的维数)，也可直接对只依赖 $a$ 的 $F$ 转动。最后用两块条件独立及沿场和横向的总方差。保持其余半径固定，星号表示把所在块在 $i$ 的平方半径单独置为一。由[单点角导数](../disorder/average.md#微分后的路径传播)，
$$
        0\le \partial_{a_i} F\le C A_i^*,\qquad
        x_i\le C a_i x_i^*,\qquad y_i\le C b_i y_i^* .
$$
其中角导数先用 $C A_i/a_i^2$，再在本点的正幂级数中提出 $a_i^2$。被动块的分子也有正幂级数且至少含一份 $b_i$。对任何这三种读数，在相应半径离零的部分均有与星号比较的反向界。可用[有限荷下的局部度数](../disorder/charge.md#有限荷下的局部度数)及其单实坐标版本。后者也可先固定其它坐标的绝对值，用 $Z$ 符号 Ising 的奇偶展开比较，再积分回去。改变一点只改变有界作用，故给定其它长度后 $a_i$ 的密度与 $\operatorname{Beta}(1,d/2)$ 一致可比。

按实配对，同号角荷和一枚 $Z$ 标签必须各连到场端。因此
$$
            \mathbb E[y_i A_i]\le M^3,\qquad
            \mathbb E[y_i D_i]\le M^4 .
$$
具体地，$X+\mathrm iY$ 和 $Z$ 的双线性内积为零，$Z$ 只有一枚，在配对图上把所有标签都换成沿真实场的同号荷，所留每条路只改变其场的投影。再由同号上界即可。这两式给出星号版本，右端只多常数。用 $x_i^* A_i^*\le (A_i^*)^{4/5}(D_i^*)^{1/5}$ 得
$\mathbb E[y_i^* x_i^* A_i^*]\lesssim u^{16}$，因而可先去掉本点两端很小的半径，保留转动下界的固定比例。然后在真实半径使用 $D_i\ge x_i A_i^2\ge x_i^5 A_i$ 和上述两式，依次去掉 $x_i/u$ 过小、过大及 $A_i/u^4$ 过大的部分，所付分别为 $O(c),O(C^{-4}),O(C^{-1})$ 倍 $u^{16}$。留下的部分 $A_i\ge x_i^4\gtrsim u^4$。再去掉 $q_i/u^4$ 过小的部分即可得到 (2)，各步可分别选固定常数，最后放宽为共同的 $c,C$。

令 $v=y_i\mathbf1_I\mathbf1_{\{y_i\le u^{3+\eta}\}}$。普通未改权的两次抽样给
$$
 \begin{aligned}
  \mathbb E[v(a) q_i(a')]
     &=\mathbb E\big[\mathbb E[v\mid\mathcal R]\,
                                \mathbb E[q_i\mid\mathcal R]\big]\\
     &\le C u^8(\mathbb E[d_i v^2])^{1/2}
      \le C u^{15+\eta/2}\sqrt{1+t}.
 \end{aligned}
$$
第二行先用 (1)、平移及 Cauchy。给定 $a$ 后，本点普通半度数的均值有统一上界，因为局部作用有界。$K_i$ 的均值为 $t$，而 $v^2\le u^{3+\eta}y_i\mathbf1_I$。这就给出了末步。除以 (2) 的质量及响应门槛即得 (3)。

## 整行角导数的另一种必要条件

若沿子列 $\mathbb P_*\{y_i\le u^{3+\eta}\}\ge c_1>0$，则
$$
   \boxed{\qquad
       \mathbb E\sum_j a_j b_j |\partial_{a_j} q_i|^2
                                     \gtrsim u^{16-2\eta}.
                 \qquad}                                             \tag{4}
$$
事实上在 (3) 取 $t=c_2u^{-\eta}$，$c_2>0$ 固定充分小。由 (2) 及所选部分的 $y_i$ 上界，回到普通抽样后，$|q_i(a)-q_i(a')|\ge c u^4/2$ 至少有 $c_3 u^{8-\eta}$ 的概率。因此
$$
             2\mathbb E\operatorname{Var}(q_i\mid\mathcal R)
              =\mathbb E(q_i(a)-q_i(a'))^2\gtrsim u^{16-\eta}.
$$
给定记录后的 Beta 乘积满足
$$
    \operatorname{Var}(q_i\mid\mathcal R)
           \le\mathbb E\left[
               \sum_j \frac{a_j b_j}{d_j}|\partial_{a_j} q_i|^2
                                    \ \middle|\ \mathcal R\right].
$$
单坐标分部的算子 $a(1-a)\partial^2+(\alpha-d a)\partial$ 在次数 $k$ 上的对角元为 $-k(k+d-1)$，对称性给正交多项式的谱，故谱隙为 $d$。在各坐标张量化即可，上述有限图读数在闭立方上光滑，可用多项式连同一次导数逼近。给定 $a$ 后 $K_j$ 仍为参数 $t$ 的 Poisson 数，所以 $\mathbb E[d_j^{-1}\mid a]\le (1-e^{-t})/t$。代入即得 (4)。

在三、四分量时，若[真实被动权的熵](radius.md#三四分量的两种可能)为 $o(M\log(1/u))$，则每个固定 $0<\eta<2$ 均有 $\mathbb P_*\{y_i\le u^{3+\eta}\}\to1$。确实 $\bar W_i$ 至少为 $2t_0 y_i$，其普通熵使 $\mathbb E[y_i\mathbf1_{y_i>u^{3+\eta}}]=o(M)$。高值函数随活动半径不增，事件 $x_i\ge cu$ 递增且概率至多 $C u^6$，用反向 FKG 和 (2) 得到所述结论。此时 (4) 对所有这些 $\eta$ 成立。还未排除真实被动磁化的高值，也没有得到与 (4) 冲突的整行上界。
