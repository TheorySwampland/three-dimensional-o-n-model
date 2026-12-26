# 首根在半盒接缝上分出的一次公平选择

研究推导，待复核。固定任意有限 $N\ge2$，取三维偶周期立方盒，边长 $L\ge4$，逆温 $\beta>0$。沿第一轴平分为镜像的两半，记自旋和为 $S_+,S_-$，接缝为连接两半的 $2L^2$ 条键。取第一、第二内坐标张成的平面，$e$ 为第一内轴。令
$$
     F_r(c)=\left\langle
         \exp\{\mathrm i r(e\cdot S_++e'\cdot S_-)\}\right\rangle ,
              \qquad e\cdot e'=c,\qquad |e'|=1 ,
$$
其中 $-1\le c\le1$，期望为真实零场周期律。写 $r_*$ 为 $F_r(1)$ 的第一正零点。

## 接缝的正概率

对 $0\le r\le r_*$，令 $W=F_r(-1)$。有 $W>0$，且有一份非负联合律，读数为全部接缝边的普通副本数 $n$ 及第一、二内轴平面上的总荷 $Q\in\mathbb Z$，使
$$
  \boxed{\qquad
       |Q|\le n,\quad Q\equiv n\pmod2,\qquad
       \mathbb E e^{\mathrm i t Q}=F_r(-\cos t)/W .
         \qquad}                                                    \tag{1}
$$
固定两半内部的温度 $\beta$ 和虚场 $r$，将接缝上全部键的强度乘 $\lambda>0$ 时，这份律只乘 $\lambda^n$ 再归一。

具体地，对跨缝键展开普通点积指数。给定每条边的副本数 $n_e$，在正半盒做未归一化积分，插入 $\exp(\mathrm i r e\cdot S_+)$，并给每份副本在正端插一枚自旋，保留全部坐标指标作为张量。取 $e'=-R_t e$，其中 $R_t$ 是该平面转角 $t$。另一半积分由反射和内部旋转给出共轭张量的转动。两端收缩是正半张量对 $R_t^{\otimes n}$ 的矩阵系数，乘 $\prod_e\beta^{n_e}/n_e!$ 再除无场配分。该系数在荷 $Q$ 上的权就是对应投影的模平方，旋转方向的约定只会使 $Q$ 反号。由平面外分量反号对称，能出现的平面外指标总数是偶数，故有 (1) 的奇偶约束。各项绝对和有任意指数矩。若 $W=0$，一切张量都为零，连 $F_r(1)$ 及其对 $r$ 的一次导数都为零，违背[首根简单](../../../ising-to-o-n/work/phase-diagram/simple.md)。

## 余弦根和独立差

对 $0\le r\le r_*$，存在可求和的列 $\lambda_j\in(0,1/2]$，允许空列，使
$$
  \boxed{\qquad
       \frac{F_r(c)}{F_r(-1)}
             =\prod_j[1-\lambda_j(1+c)] .
        \qquad}                                                     \tag{2}
$$
$r<r_*$ 时所有 $\lambda_j<1/2$。$r=r_*$ 时恰有一个等于 $1/2$，放在首位。因此 $Q$ 有独立和表示
$$
             Q\ \stackrel{\rm law}=\ \sum_j (B_j-B'_j),
       \qquad \Pr(B_j=1)=\Pr(B'_j=1)=p_j
              =\tfrac{1-\sqrt{1-2\lambda_j}}2 .
$$
右侧全是独立的 Bernoulli 变量。此表示先只给 $Q$ 的边缘律，下面不会用它指定真实 $n$ 的联合律。

先证余弦根全实。令 $\zeta_i=s_i^1+\mathrm i s_i^2$，取[两荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数) $R(p,q)$，逼近作用加 $\sum_i(p_i\zeta_i+q_i\bar\zeta_i)$ 后的配分比。用该处各向同性边的逼近，使其关于交换两套荷源对称，因单点因子及每一条无偏向边的微分都有此对称。每项的两套次数相等。取足够大的共同整数 $d$，则
$$
          H(p,v)=\left(\prod_i v_i^d\right) R(p,1/v)
$$
是实齐次稳定多项式，系数非负。以下对 $0<r<r_*$ 固定。令 $a=-r^2/4$，$X=(a\mathbf1,\mathbf1)$，$\sigma_i=1,-1$ 标记两半，$Y=(a\sigma,\sigma)$。充分靠后的逼近上，$X$ 在含正正交象限的双曲锥内。事实上 $R(x\mathbf1,\mathbf1)$ 在 $a\le x\le0$ 一致趋于 $F_{2\sqrt{-x}}(1)>0$，故有一条不经过零点的实路径。由[双曲方向沿分支移动](../../../ising-to-o-n/work/continuity/cone-heat.md#三个实根事实)，$H(X+tY)$ 关于 $t$ 实根。

该多项式为偶。对 $\xi_i=1+t\sigma_i$，有 $1/\xi_i=(1-t\sigma_i)/(1-t^2)$，交换两套荷源再按平衡缩放即可，前面的清分母因子是 $(1-t^2)^{dV/2}$，$V=L^3$。故
$$
     H(X+tY)=H(X)\prod_{j=1}^{dV/2}(1-b_j^2t^2)
$$
可取实 $b_j$，次数不足补零。于是
$$
 \frac{H(X\cos u+\mathrm iY\sin u)}{H(X)}
             =\prod_j(\cos^2 u+b_j^2\sin^2 u)
$$
是 $c=\cos(2u)$ 的实根多项式，在 $-1<c<1$ 严格正，且在该区间外的非实平面也无零点。左边取 $\xi_i=e^{\mathrm i\sigma_i u}$，清分母因子为一，再用全局荷平衡把系数变成 $\mathrm i r e^{\pm\mathrm i \sigma_i u}/2$，正是 $F_r(c)/F_r(1)$ 的逼近。这里对任意复 $c$ 可取 $|\operatorname{Re}u|\le\pi,\ e^{|\operatorname{Im}u|}\le C\sqrt{1+|c|}$，所以收敛在 $c$ 的复紧集上一致。Hurwitz 定理给出极限在 $\mathbb C\setminus((-\infty,-1]\cup[1,\infty))$ 无零点。再令 $r\uparrow r_*$，用 $W>0$ 排除恒零。由 (1)，取 $t$ 纯虚得到 $c\le-1$ 也无根。

$F_r(c)$ 整函数的增长至多 $\exp(C_{V,r}\sqrt{1+|c|})$，故 Hadamard 分解没有非常数指数因子，按每个实根 $c_j\ge1$ 取 $\lambda_j=1/(1+c_j)$ 即得 (2)。在 $r_*$，$c=1$ 必为单根。否则设其重数为 $l\ge2$，在其小邻域取出 $l$ 根，根相对一的位移之和为 $O(r_*-r)$，因为和可由围道给出且在端点为零。全部位移非负，乘积为 $O((r_*-r)^l)$，于是 $F_r(1)$ 对 $r$ 也不是单根，矛盾。最后把每一因子写成 $|1-p_j+p_je^{\mathrm i t}|^2$，可求和性保证独立和几乎处处只有有限个非零项。

## 真实最近邻变温

以下固定 $r=r_*$。用 $\Delta$ 表示在 $Q$ 奇时的条件均值减去在 $Q$ 偶时的条件均值。由 (1) 两个事件各有概率 $1/2$。记
$$
           b_L=-r_*\,\partial_r F_{r_*}(1)>0 .
$$
则有准确的式子
$$
       \boxed{\qquad
          -\beta\partial_\beta\log r_*
                   =\frac{3L W}{4 b_L}\,\Delta n .
              \qquad}                                               \tag{3}
$$
事实上 $F_{r_*}(1)=0$，归一配分的导数没有贡献，只动接缝上 $\log\lambda$ 所得导数为 $W\,\mathbb E[(-1)^Q n]=-W\Delta n/2$。此时两半的外场完全相同，故全格变温只须乘总键数与接缝键数比 $3L/2$，再用隐函数微分。这里要求真实的均匀温度和均匀虚场，不要求改动接缝以后的模型有空间平移不变性。

在二次幂边长、有序紧区间上，令 $m=m_*(\beta)$，$\phi(t)$ 为单个单位球面均匀自旋第一坐标的特征函数，$j$ 为其第一正根。则
$$
   W\longrightarrow 1,\qquad b_L\longrightarrow b_N=-j\phi'(j)>0,
   \qquad L\Delta n\longrightarrow
                 \frac{4 b_N}3\,\beta\,\frac{m'(\beta)}{m(\beta)} .
                                                                    \tag{4}
$$
用[首根和真温度导数](../thermal/nodal.md#结论)。还需 $W\to1$，这由 $V r_*\to j/m$ 和 $(S_+-S_-)/V\to0$ 得到，后者在零均值的半盒差上用[周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)即有二阶矩 $O(L^{-1})$。同样地，两个半盒和除以 $V$ 同趋于 $m$ 乘同一均匀方向的一半，故对 $c$ 在复紧集上
$$
       F_{r_*}(c)\longrightarrow
                     \phi\left(j\sqrt{(1+c)/2}\right).
                                                                    \tag{5}
$$
特别地，若将 $\lambda_j$ 降序排列，用 $j_a$ 表示 $\phi$ 的第 $a$ 个正根，则每个固定 $a$ 的 $\lambda_a\to j^2/(2j_a^2)$。还可在 $\ell^1$ 中收敛，因为总和由 (2) 在 $c=-1$ 的一阶导数给出，极限也有同样的乘积。此处已允许 $\lambda_j$ 的个数随盒改变。

## 可直接比较的量和抵消

令 $Q_*$ 为上面独立和中去掉公平一对后剩下的部分，$\psi_*(t)=\mathbb E e^{\mathrm i tQ_*}$，$\psi_*(\pi)>0$。则
$$
 \begin{aligned}
      \Delta(Q^2)&=\psi_*(\pi)>0,\qquad
          \Delta |Q|=\Pr(Q_*=0)>0,\\
      \Delta f(Q)&=\tfrac12\sum_{q\in\mathbb Z}(-1)^q\Pr(Q_*=q)
                           [f(q+1)-2f(q)+f(q-1)]
 \end{aligned}                                                       \tag{6}
$$
对绝对可积的读数取值。只需将公平一对的差按 $0,\pm1$ 直接平均。更一般地，对 $x\mapsto a x+\int_0^\infty(1-e^{-t x})\,d\nu(t)$，若 $a,\nu\ge0$，非恒零且在 $x=1$ 有限，则将 $x=Q^2$ 代入，奇偶差严格正。这因为 $\mathbb E[(-1)^Q e^{-tQ^2}]$ 是非负且不恒零的函数 (1) 与严格正的圆热核在 $\pi$ 的卷积。在 (5) 的极限中 $\Delta(Q^2)\to b_N/2$，由 $F_{r_*}(c)/W$ 在 $c=1$ 的导数给出。

但真实副本数不只是 $|Q|$。沿 (4)，令 $n=|Q|+2k$，则
$$
             \Delta k=-\tfrac12\Pr(Q_*=0)+O(L^{-1}).
$$
因此不能对额外成对的副本作无损的奇偶比较。精确地，在 (6) 末式取 $f(q)=\mathbb E[n\mid Q=q]$ 即得 (3) 所需的量，零概率处任意填值。若这一步得到的 $\Delta n\ge-C(\beta)/L$ 在有序集内沿二次幂最终成立，且 $C$ 能在有界正温区取可积函数，由 (4) 及磁化连续性即可排除有序分支的有限右端。尚缺控制这一条件均值的实际二阶差，特别是到相界附近的单侧界。
