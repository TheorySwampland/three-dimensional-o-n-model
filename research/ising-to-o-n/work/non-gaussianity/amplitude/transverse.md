# 实场下逐段读普通桥，横向二点在全部前缀同时集中

**研究推导，待复核。** 本页给出不要求条件振幅集中、增边符号或磁场 Wick 极限的有限图结果。代价是要给普通桥和探针加上同一个纵向实场。对所有有限整数 $N\ge2$ 成立。

## 窗、桥和场

取零场铁磁球面图，各点平方半径为 $q_i\ge0$，边强 $J_{ij}\sqrt{q_i q_j}$，磁腿也乘所在点的 $\sqrt{q_i}$。$X,Y$ 是两个正交的真实坐标，已含半径。令 $X_f=\sum f_i X_i$ 等，$f,w\ge0$，$\langle X_wX_f\rangle_q>0$。场 $t f$ 沿 $X$，$t>0$，
$$
 \begin{aligned}
 Z_q(t,u;g)&=\langle e^{tX_f+uY_g}\rangle_q,\qquad
 P_q(t)=Z_q(t,0;g),\\
 C_q(g,h)&=\langle Y_gY_h\rangle_{q,t f},
       \qquad L_q=C_q(f,f)=\langle X_f\rangle_{q,t f}/t .
 \end{aligned}
$$
带场横向均值为零，$L_q$ 的等式由同时转动得到。$t,f$ 始终固定，容许实测试 $|g|,|h|\le f$。

用[球面普通链时间密度](../../os/vector/suffix.md#时间密度)，把质量规范改为 $dM_{ij}^q=\frac12d\mu^q_{ij}$，即总质量为 $\langle X_iX_j\rangle_q$。对一条给定步列，每步乘 $J_{ij}/2$，每次到达用一份正时间的 Lebesgue 测度，含首尾，另乘 $\frac12 B(q-T)/B(q)$，其中 $B(q)$ 为方向配分乘 $\prod_i q_i^{N/2-1}$，只在 $T<q$ 上取值，零半径点先删去。第一端按 $w$，末端按 $f$，$T$ 为整条链的绝对时间表。以下概率与普通桥的差别是按余图实场配分再乘权，
$$
  d\mathbb P_t=\frac{P_{q-T}(t)}{Q_q(t,0)}\,dM_{wf}^q,\qquad
     Q_q(t,u)=\frac1t\langle X_w e^{tX_f+uY_g}\rangle_q.
$$
从起点读到任一不预读末端的到达步，已用时间为 $T^-$，未读本次停留，令 $q_\tau=q-T^-$。也允许把读完时 $q-T$ 列作最后一个状态。则存在绝对常数 $c,C>0$ 使对任意 $a>0$，
$$
 \boxed{\qquad
 \mathbb P_t\left(\sup_\tau|C_{q_\tau}(g,h)-C_q(g,h)|>a\right)
       \le C\exp\left(-\frac{c t^2 a^2}{L_q+a}\right).
 \qquad}                                                            \tag{1}
$$
这里上确界在一条样本路径的所有这些步号上取。初始 $w$ 可以任意弱，常数不依赖 $w$、$N$、图及各点半径。特别当 $f$ 归一到 $\langle X_f^2\rangle_q=1$，$t\ge1$ 时，左侧随机偏差的 $p$ 范数为 $O(\sqrt p/t+p/t^2)$，$p\ge1$。

## 精确的后验与两条解析界

任意复 $u$ 有
$$
               Q_q(t,u)=\int Z_{q-T}(t,u;g)\,dM_{wf}^q .            \tag{2}
$$
在球面配对展开中，$X_w$ 只能配到一根纵向场腿，提出这一根并消去 $t$。所选链两端方向相同，其余场腿之间的链和全部闭圈在余图积分，得到 (2)。绝对收敛可用所有腿同色且权取绝对值控制。给定上述前缀时，(2) 右边的条件实验仍按同一公式，图换成 $q_\tau$，$w$ 换成活动点。事实上未读末端的普通链密度在前缀处依次消去配分比，而新权只读最终余图。

对 $|u|<t$，记
$$
      A_q(u)=\log\frac{Z_q(t,u;g)}{P_q(t)},\qquad
      B_q(u)=\log\frac{Q_q(t,u)/Z_q(t,u;g)}
                        {Q_q(t,0)/P_q(t)} .
$$
两个对数从 $u=0$ 取零，都是偶全纯函数。第一项用[球面锥管无零点 (1)](../../continuity/cone-source.md#实铁磁图)。第二项因 $Q_q/Z_q$ 在该圆盘实部为正。确实对固定 $u$ 加上 $z X_w$，配分作为 $z$ 的函数在 $\Re z>0$ 无零，锥管的多项式逼近给其在 $z=0$ 的对数导数实部非负。零场坐标可先给各点纵源加小的正数，去掉后用 Hurwitz 及 $P_q(t)>0$；实部在 $u=0$ 严格正，由调和函数最小值原理即得。若零半径令一些腿消失，先删掉对应格点。

因此 $|\Im B_q|<\pi/2$。在半径 $t/2$ 的圆上取虚部的 Fourier 系数，得到绝对常数控制的
$$
             |B_q(u)|\le C |u|^2/t^2\qquad (|u|\le t/4).          \tag{3}
$$
第一项由绝对值、非负的单色幂展开及内部旋转给出
$$
   \Re A_q(u)\le
       \log P_q(\sqrt{t^2+|u|^2})-\log P_q(t)
                   \le |u|^2 L_q/2 .
$$
中间的比较先把每根横向腿的 $g$ 换成 $f$，纵横颜色不动，两组都沿同一形状时再转动。最后一步用 $\log P_q(\sqrt{2s})$ 对 $s$ 的凹性，见[交错零点乘积](../../large-charge/uniformtilt.md#保留两侧的交错)及[任意分量的实源](tilt.md#一根外腿的高阶相对估计)。同理 $L_q\le\langle X_f^2\rangle_q$。在同一圆上 $\Re A_q$ 的平均为零，故其绝对值平均至多 $C t^2 L_q$。再用 Fourier 系数，得
$$
     \left|A_q(u)-\tfrac12 u^2 C_q(g,g)\right|
                 \le C L_q |u|^4/t^2\qquad (|u|\le t/4).            \tag{4}
$$
这些界对每一张余图原样成立。

## 整条桥上的浓度

在 (2) 中比较 $u^2$ 系数，(3) 给出
$$
     \left|\mathbb E_t C_{q-T}(g,g)-C_q(g,g)\right|\le C/t^2 .     \tag{5}
$$
令 $D=C_{q-T}(g,g)-C_q(g,g)$，$L'=L_{q-T}$，$L=L_q$。取 $u=\sqrt{2v}$ 或 $\mathrm i\sqrt{2v}$，$0<v\le t^2/32$。此时所有实读数的对数仍实，因沿这两条线无零且从正数出发。(2) 除去无横向源时的质量，给
$$
             \mathbb E_t e^{A_{q-T}(u)}=e^{A_q(u)+B_q(u)} .
$$
用 (3)、(4) 从下界左端、从上界右端，
$$
  \mathbb E_t \exp\{\pm vD-C v^2 L'/t^2\}
               \le \exp\{ C(v+v^2 L)/t^2\}.                        \tag{6}
$$
先用 $g=f$ 和正号。把 $L'$ 移到 $D=L'-L$ 的系数里，$v-Cv^2/t^2$ 在充分小的绝对常数倍 $t^2$ 以前递增且与 $v$ 可比。因此
$$
     \mathbb E_t e^{v(L'-L)}\le e^{C'(v+v^2 L)/t^2}
                               \quad(0<v\le c t^2).
$$
现在回到任意 $g$ 的 (6)，以 $2v$ 代 $v$，用 Cauchy 除去 $L'$ 的负指数。所需的 $L'$ 正指数参数 $4 C v^2/t^2$ 仍在刚证的范围，调小 $c$ 后得
$$
      \mathbb E_t e^{\pm vD}\le e^{C''(v+v^2 L)/t^2}
                               \quad(0<v\le c t^2).                  \tag{7}
$$

最后，给定任一前缀，对于尚未完成的桥应用该图的 (5)。故
$$
       |C_{q_\tau}(g,g)-C_q(g,g)-
                        \mathbb E_t[D\mid\mathcal H_\tau]|
                        \le C/t^2 .
$$
已经完成时左边为零。用 (7) 和条件 Jensen，对两个符号的指数用极大不等式，取 $v$ 为充分小的绝对常数倍 $t^2 a/(L+a)$，即得 (1) 的同窗形式。可先截断步数再放开。一般两窗用 $(g+h)/2,(g-h)/2$ 极化，按相应尾界积分得范数结论。

## 零场问题

取固定 $f$、图可变并有 $\langle X_f^2\rangle_q=1$。若零场四点亏损趋零，则在每个固定 $t$ 上，$L_q\to1$，且 $C_q(g,h)$ 与零场值相差 $o(1)$，这里还需相应的两色磁窗 Wick 极限。先取格点极限再令 $t\to\infty$，(1) 因而在**有场桥**上恢复全部固定横向普通探针。对无场桥不能直接交换两极限。实际有
$$
       \frac{d\mathbb P_0}{d\mathbb P_t}
         =\frac{Q_q(t,0)}{\langle X_wX_f\rangle_q P_{q-T}(t)}
         \le \exp(t^2/2)
$$
其中末步由 $P_{q-T}(t)\ge1$ 及[一根外腿 (1)](tilt.md#一根外腿的高阶相对估计)求和得到。该费用可能超过 (1) 在小偏差下的收益。当前结论并未把无场余图与加场余图的横向响应等同。
