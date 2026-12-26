# 四点、六点和八点的原格转动精度

**研究推导，待复核。** 沿用[分离磁点](magnetic.md)的三维最近邻零场自由 XY，$\beta_\chi$，$R\le|x_i-x_j|\le C_0 R$。记
$$
     a_R=R^{-3}\sum_{Q_R} G,\qquad
     G(x)\lesssim (1+|x|)^{-1-\eta},\qquad 0<\eta<1/2.
$$
任意固定 $k\ge2$ 枚单点磁标签，实插值与上页相同。则对 $O\in O(3)$，
$$
 \boxed{\qquad
         \widetilde F(Ox)-\widetilde F(x)
            = O_{\epsilon,k,C_0}\left(
                 R^{-2-k/2-k\eta/4+\epsilon}\right)
                   \qquad(\epsilon>0).
      \qquad}                                                       \tag{1}
$$
同样适用于连通磁矩。任意固定阶 $j$ 导数在误差上再降 $j$ 次幂。特别由[全部半径下界](../growth.md)，对于 $k=4,6,8$，除以 $a_R^{k/2}$ 后仍分别是
$$
            O(R^{-1-\delta}),\qquad
            O(R^{-1/2-\delta}),\qquad O(R^{-\delta}) ,
$$
某个 $\delta>0$。第一项尤其小于位置取整一格的通常相对误差。此处是在连续插值上转动，未用最近格点替代实位置。

若另有非零全格距极限，记 $q=2\Delta\in(1,3/2)$，则可得更强的**相对**误差
$$
         O_{\epsilon,k,C_0}
                    \left(R^{-2+k(q-1)/4+\epsilon}\right)
                         \qquad\text{除以 }a_R^{k/2}\text{ 后}.        \tag{2}
$$
因此一直到十六点都有严格的幂次衰减。全格距前提只在 (2) 使用。

## 只保留两个切向动量的低频

先在前两根格轴的投影中取[分开换序](splice.md)的构形，第三轴坐标为任意整数。固定
$$
       0<\sigma<\sigma'<b<1/2,\qquad
                0<\tau<\min\{b-\sigma',\sigma\}.
$$
实角为 $\theta$，同转复角 $\theta+\mathrm i y$。时间按第一格轴排序，截止按 $\sigma'$ 选到第 $M$ 档。这里要估计的高度仅为
$$
             \sigma\log R-h\le |y|\le\sigma\log R+h,\quad
                 \operatorname{dist}(\theta,\{\text{换序点}\})
                                                \ge1/\log R
$$
且 $h$ 为所引文中的小常数。每个时间间隔在实角上至少为 $c R/\log R$。令
$$
        d_1=R^{-1+b},\qquad d_2=R^{-1+\tau}.
$$
在每段乘子的谱上可另限 $|p|\le d_1,\ |p'|\le d_2$，误差为任意负幂。确实 $|p|\le CE$，且由[完整低能锥](diagonal.md#角流与自旋)，有
$$
         E\cosh y+p\sinh y
                     \ \gtrsim\ E e^{-|y|}+|p'| .
$$
这使所去掉的每段算子至多为
$\exp[-c\min(R^{b-\sigma},R^\tau)/\log R]$。

取实偶 $\chi\in C_c^\infty(\mathbb R)$，在 $[-2,2]$ 为一。令 $w_d$ 是 $\chi(p/d)$ 在 $[-\pi,\pi]$ 上的 Fourier 系数。则
$$
          |w_d(n)|\le C_m d(1+d|n|)^{-m},\qquad
               \sum_n |w_d(n)|\le C .
$$
在每枚标签的真实位置放置磁平均
$$
      W=\sum_{n,l}
              w_{d_1}(n)w_{d_2}(l)\,
                   s^a_{\,n e_2+l e_3}
$$
按该标签颜色 $a$ 选取。保留上述动量带时，这个替换**精确**不改连乘式。确实两侧谱的动量差在各自的 $[-2d_j,2d_j]$，两侧同移单点乘子所引入的 Fourier 因子为一。可先将平移算子按动量谱分成小格，格中用一点代替全格。对每一枚固定平移在算子范数下收敛，绝对可和性允许去掉分格。外端未接乘子的另一侧是真空，动量为零。此论证也允许每枚标签的第三轴整数位移留在相应乘子内。

将两个系数限于 $|n|\le R^\tau/d_1,\ |l|\le R^\tau/d_2$，仍记为 $W$，误差为任意负幂。此时每个 $W$ 是[加宽直线](line.md#直线加宽)上的有界乘子，因为 $R^\tau/d_1=o(R^{1-\sigma'})$。然后把各段新加的两项切向动量限制撤去，代价仍为任意负幂。原来的 $E\le b_M$ 不撤。

## 以真空概率截断高虚角乘子

原格上的单个 $W$ 满足
$$
            \mathbb E |W|^{2m}
                     \le (2m-1)!!\,V^m,\qquad
                       V=C d_2 d_1^\eta .                           \tag{3}
$$
这是[逐颜色 Wick](../../os/cluster.md)对系数取绝对值。事实上固定第一枚点之后，第二枚点先沿第三轴求和，所得上界为 $C d_2(1+|n-n_0|)^{-\eta}$。再与 $|w_{d_1}|$ 求和，在相对距离 $d_1^{-1}$ 内用系数上确界，之外用总和，即得 $C d_2 d_1^\eta$。

令 $W_0=W\mathbf1_{\{|W|\le R^\tau\sqrt V\}}$。在实格上
$\mathbb E |W-W_0|\le C e^{-cR^{2\tau}}$，由 (3) 取 $m=\lfloor c' R^{2\tau}\rfloor$。由[稀有事件的转角延拓 (1)](line.md#一枚小读数)，连乘式中每次将一枚 $W$ 换成 $W_0$ 的费用都是任意负幂。为满足该文的范数约定，可先除以固定的系数绝对和上界。虚高上限在这里由 $\sigma$ 和 $\sigma'$ 之间的任一数给出，足以包括边上宽度 $h$。待全部换完后，按乘子和层带的算子范数直接得
$$
               |F(\theta+\mathrm i y)|
                  \le C_k R^{k\tau} V^{k/2}+C_N R^{-N} .
$$
这里 $F$ 指共同截止连乘式。未把一个复角读数当作正概率。真正的正概率只在 (3) 之后的实格截断使用。

在[角频率公式 (2)](splice.md#高频求和)中，将顶边停在 $\sigma\log R$，整个证明仍使用按 $\sigma'$ 选定的同一截止。确实底边还原和换序线的误差已经在较大高度得到，最后的 Fourier 移线可提前停在任何较小的高度。于是
$$
     \big|\widetilde F(O_\theta x)-\widetilde F(x)\big|
           \le C_k R^{-4\sigma+k\tau} V^{k/2}+C_N R^{-N}.
$$
取 $\sigma,\sigma',b$ 充分接近 $1/2$，$\tau$ 充分小，得到所需 (1)，先把 $\epsilon$ 取成一半。这里 $O_\theta$ 为前两轴转动。对第三坐标插值，再用[多次同时换序的实外推](magnetic.md#同时换序与重合投影)补齐所有投影退化，损失可小于所留的 $\epsilon/2$。其余各轴、固定阶导数和连通磁矩也按同一证明，外块使用 Wick 时每根有 $O(R^{-(1+\eta)/2})$，足以保持 (1)。

在[全格距假设](../normalization.md)下，轴值为指数 $-q$ 的正规变化函数，且 $a_R=R^{-q+o(1)}$，由[严格范围](../endpoint/strict.md)可取任意 $\eta<q-1$。在 (1) 中取 $\eta$ 充分接近 $q-1$，再除以 $a_R^{k/2}$，得到 (2)。
