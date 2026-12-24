# 易轴有序起点的定量下界

研究推导，待复核。三维最近邻 XY。沿用[易轴起点](onset.md)的 $a=u+t$、$\alpha$ 和 $a_c(\beta,\alpha)$。取 $\beta<\beta_\chi$，记 $G$ 为该温度零场自由态的点积，$c(P)$ 为 Fourier 矩。定义
$$
 \chi=\sum_y G(o,y),\qquad
 B=\frac12\sum_{v,y} c(2v-o-y),\qquad
 \mu=-\lim_{n\to\infty}\frac1n\log G(o,n e_1),\qquad
 \xi=\max(2,1/\mu).
$$
本页 $\chi$ 是点积磁化率，$B$ 是三点和。[首次越界](../../../ising-to-o-n/work/infrared/scale.md)与有限磁化率给指数衰减，三角乘积给 $\mu$ 存在且 $G(o,x)\le\exp(-|x|_\infty/\xi)$。另用
$$
            Y_R^*=\sum_{v\in Q_R}
                    \langle z_o^2\bar z_v^2\rangle_{\beta_\chi,0}
$$
记**磁化率阈值本身**的二荷盒和。对实半径取上整。

## 结论

对纯单点易轴，
$$
  \boxed{\quad
       a_c(\beta,1)\ge B^{-1/2},\qquad
       m(\beta,u,0,h)/h\le\frac{\chi+u B}{2(1-u^2 B)}
              \quad(0\le u<B^{-1/2},\ h>0).
  \quad}                                                            \tag{1}
$$
更一般地，在 $\beta\uparrow\beta_\chi$ 时对全部比例一致有
$$
  \boxed{\qquad
       a_c(\beta,\alpha)
            \ge c_0\max\left\{
               B^{-1/2},\
               \frac{1}{(\log \xi)^C\sqrt{\xi^3 Y^*_\xi}}
                           \right\}.
  \qquad}                                                           \tag{2}
$$
在 (2) 第二个尺度以下，减小 $c_0$ 后纵向零场自由二点有指数率至少 $1/(4\xi)$。$B=o(\chi^2)$ 由[磁化率加权的零融合](../../../ising-to-o-n/work/xy-threshold/susceptibility.md#零融合系数时倒数导数消失)，故第一项已经包含[定性下界](onset.md#有序起点)。若 $Y_R^*\le R^{s+o(1)}$，则第二项给 $a_c\ge\xi^{-(3+s)/2-o(1)}$。未证明对应的上界或阈值重合。

## 纵向路径多出的指数

先在任意有限自由子图 $V$ 中取 $t=0$。在无场各向同性图上，从 $i$ 至 $b$ 的普通链测度记为 $W_{ib}$，质量为 $G_V(i,b)$。含终点的每次出现都有时间，$T_v$ 为全程在 $v$ 的总时间，$L=\sum_v T_v$，$r_v^2=1-T_v$。长度为 $n$ 的步列在各次时间上的密度为
$$
             \left(\prod_{k=1}^n \frac{J_{x_{k-1}x_k}}2\right)
                             \frac{Z_0(r)}{Z_0(\mathbf1)},
$$
见[普通链时间密度](../../../ising-to-o-n/work/os/vector/suffix.md#时间密度)。$Z_{u,h}(r)$ 表示把作用中每个自旋乘半径 $r$ 后的配分，用 $Z_0$ 表示 $u=h=0$。置
$$
           D_{u,h}(r)=
               \log \frac{Z_{u,h}(\mathbf1)}{Z_0(\mathbf1)}
                  -\log \frac{Z_{u,h}(r)}{Z_0(r)}\ge0.
$$
确实沿 $u,h$ 的同比例线段积分，每一点的 $X$ 和 $X^2$ 均值由 Ginibre 随半径不减，额外的半径系数也不减。

实配对中定义 $W^Y_{ib}$ 为 $Y_iY_b$ 的路径测度。另定义 $W^X_{ib}$ 为 $X_iX_b$ 中两外腿互接的部分，允许经过 $u$ 自环，不许各自通到场腿。把路径上的各次连续自环压缩到所在位置，时间合并，则
$$
       dW^Y_{ib}=\tfrac12 e^{-D_{u,h}(r)}dW_{ib},
       \qquad
       dW^X_{ib}=e^{uL}dW^Y_{ib}.                                   \tag{3}
$$
第一式由逐点单纯形积分。第二式中，一次停留若在中间插入 $k$ 次自环，已有 $k+1$ 次停留，其时间总和为 $s$ 时单纯形给 $s^k/k!$。各自环有两种方向，所增配对各付 $1/2$，编号选择消去展开阶乘，故总因子为 $(us)^k/k!$。配分比只看总时间，沿每次普通停留求和即得。起终点及零步链都适用。

$h=0$ 时 $W^X_{ib}$ 的质量就是纵向二点。$h>0$ 时从单外腿出发必通到一枚 $h$ 场腿，取出其编号得
$$
          m_i/h=\sum_b W^X_{ib}(1)
                       \le \tfrac12\sum_b W_{ib}(e^{uL}).           \tag{4}
$$

## 任意余图上的时间矩

允许普通图的初始耦合为 $J_{ij}=\beta p_i p_j$，$0<p\le1$。在相对的单位份额中重新计时间，用上标 $p$ 表示。对 $k\ge0,\sigma\ge0$ 记
$$
       Z_k(\sigma)=\sup_{V,p,i}
                 \sum_b e^{\sigma |i-b|_\infty} W^p_{ib}(L^k/k!).
$$
这里是时间矩，不是上节的自旋配分。若 $\sigma<1/\xi$，$Z_0(\sigma)$ 由 $G$ 的同一加权行和控制。有
$$
                 Z_{a+b+1}(\sigma)\le Z_a(\sigma)Z_b(\sigma)
                       \qquad(a,b\ge0).                             \tag{5}
$$
把左边的幂除阶乘写成 $a+b+1$ 个递增时间的积分，在第 $a+1$ 个时间切开，设当时位置为 $v$。在 $v$ 将当前停留分成两段，这次指定的时间与原停留时间换成两段长度的 Jacobian 为一。先积前段，它就是到 $v$ 的完整链，包含末段停留及 $a$ 个标记。若前段留下相对半径 $r$，在后段的每次出现处把时间改用所余 $r_w^2$ 的比例，得到初始半径 $pr$ 的新链，另有 $r_v r_{\rm end}\le1$。后段 $b$ 次时间标记的积分也只会减小，因为各份额同时缩短。配分比在中间的 $pr$ 处分开。距离权按三角不等式分给两段即得 (5)。这个证明也允许指定各时间标记的位置。

当 $k=1$ 时有更好的界
$$
                         Z_1(0)\le B .                              \tag{6}
$$
事实上在 $X_iX_b$ 的实配对中读 $U_v=\cos2\theta_v=1-2Y_v^2$。给定完整路径与时间，剩余真空的 $Y_v^2$ 均值为 $1/2$，实际插入还要乘 $1-T_v$。故 $W^p_{ib}(T_v)=c^p(2v-i-b)/2$，也可见[完整链的振幅公式](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)。余图右边的矩由 Ginibre 不超过全格未削弱的值。直接求和得 (6)。配合 $Z_0(0)\le\chi$ 及 (5) 得
$$
                     Z_{2k}(0)\le B^k\chi,\qquad
                     Z_{2k+1}(0)\le B^{k+1}.
$$
代入 (4) 并送自由极限即证 (1)。

## 多个标记只在一个盒中计时

为用[二荷盒和的全阶矩](../../../ising-to-o-n/work/large-charge/isolation.md)，取 $E=V\cap(i+Q_R)$，$L_E=\sum_{v\in E}T_v$，$U_E=\sum_{v\in E}\cos 2\theta_v$。对每个正整数 $k$，
$$
       \sum_{b\in E} W^p_{ib}(L_E^k)
           \le 2\left\langle X_i\left(\sum_{b\in E} X_b\right)
                                     U_E^k\right\rangle_p
           \le 2 |Q_R|
            \Big[(Ck)^C\sqrt{|Q_R|Y_R^*\log(2R)}\Big]^k.             \tag{7}
$$
第一步仍用完整链的振幅公式。此时在振幅律中 $U_E$ 对应 $L_E+\sum_{v\in E}(1-T_v)U'_v$，其中 $U'$ 来自给定链后的普通真空。后项各奇次矩为零，各偶次矩非负，所以 $k$ 次矩至少是 $L_E^k$。第二步用 Cauchy 对 $U_E$ 取 $2k$ 次矩，并将全部 Fourier 矩用 Ginibre 放大到 $\beta_\chi$ 全格。最后用所引二荷全阶矩 (2)，其中 $U_E$ 是该复盒和的实部，缺失格点的系数取零。

对 $Z_k(0)$ 的任一候选图，去掉 (7) 覆盖的部分后，至少一个指定时间或终点离 $i$ 超出 $R$。在每个标记处切开，用 (5) 的证明，依次访问 $x_1,\ldots,x_k$，终止在 $x_{k+1}$ 的质量至多为
$$
              \prod_{j=1}^{k+1}G(x_{j-1},x_j),\qquad x_0=i .
$$
若有位置出盒，全部相邻标记间距离之和超过 $R$。用 $G(o,x)\le e^{-|x|_\infty/\xi}$，这部分质量至多为
$$
                        e^{-R/(2\xi)}(C\xi^3)^{k+1}.                \tag{8}
$$
令 $q=\lceil\log \xi\rceil$，取 $k=2q$ 和 $R=\lceil C_1 \xi(q+1)^2\rceil$。固定足够大的 $C_1$，(8) 不超过一。又 $Y_R^*\le C(R/\xi)^3Y_\xi^*$，只需用位置比较及轴向不增。故由 (7)、(8)，
$$
       Z_{2q}(0)^{1/(2q+2)}
                \le C(\log\xi)^C\sqrt{\xi^3 Y_\xi^*}.
$$
现在用一次 Cauchy 保留指数距离权，
$$
     Z_q(1/(4\xi))
       \le \frac{\sqrt{(2q)!}}{q!}
                      \sqrt{Z_0(1/(2\xi)) Z_{2q}(0)} .
$$
因 $Z_0(1/(2\xi))\le C\xi^3$，上式的 $1/(q+1)$ 次幂仍有同一上界。由 (5) 以 $q+1$ 项分组，在
$$
             u\le\frac{c_0}{(\log\xi)^C\sqrt{\xi^3Y_\xi^*}}
$$
时 $\sum_k u^k Z_k(1/(4\xi))<\infty$，每组的余项由 (5) 的单次切开即有限。将 (3)、(4) 送自由极限，既得此尺度的磁化为零，也有纵向零场二点的加权行和有限。

最后对 $t>0$，用[纵横逐键比较](../axis/comparison.md#结论)，在有限图把增键 $t$ 降到零，同时将单点系数提高到 $u+C't$，单外腿与纵向二点均不会减小。常数只需在 $\beta_\chi$ 的正紧邻域控制。于是 (2) 及其指数界对所有比例成立。
