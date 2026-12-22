# 圆周固定端的全部角频都由层方向携带

取[固定整层](end.md)的单位圆模型，固定 $m>0$。沿[层均值方向极限](memory.md)存在的偶宽列，热系数记为 $b$。写 $\zeta=M_{\mathbb C}/|M|$，其中 $M_{\mathbb C}$ 是复数形式的层均值。零值处任意赋单位值，该集合的层概率为零。令 $r/A\to T>0$，$x$ 为一层，$\mathbf a$ 表示全部角等于 $a$ 的一层，定义
$$
       F_r(a,x)=p_r(\mathbf a,x),\qquad
       U_{r,q}(x)=\int_0^{2\pi}e^{\mathrm i q a}F_r(a,x)
                                             \frac{da}{2\pi}.
$$
$U_{r,q}$ 有荷 $q\in\mathbb Z$，$U_{r,0}>0$，$\pi U_{r,0}=1$。以下为研究推导，待复核。

## 结论

对每个固定整数 $q$，
$$
 \boxed{\qquad
       \|U_{r,q}-e^{-bq^2 T}\zeta^q U_{r,0}\|_{L^2(\pi)}
                         \longrightarrow0 .
           \qquad}                                                  \tag{1}
$$
这是相对于同一固定端的中性部分作比较，没有预设这个中性部分趋于常数。由 $U_{r,q}$ 与荷 $q$ 首态的配对，还将得到[真实荷能量](charge.md)。

## 一　把对齐的角响应传给任意两端

取 $e=(1,0)$，按[第零层重权](end.md#一中部相对于真空的密度)置
$$
       Z_H(a,d)=\pi_H[F_r(a,\cdot)F_r(d,\cdot)] .
$$
与不依赖 $a,d$ 的因子相差后，这就是有第零层场、左右端分别固定为 $a,d$ 的配分。对 $H\ge0$ 及所有 $a,d$，
$$
       c_T\le Z_H(a,d)\le C_T .
$$
上界用[固定端式 (1)](end.md)，常数也依赖 $\beta$。下界从 $Z_H(0,0)\ge1$ 出发，把实际自旋的旋转角从左端的 $a$ 线性变到零层的零，再到右端的 $d$。取角代表在 $[-\pi,\pi]$。在对齐图用 Jensen，各竖边正弦项的平均为零，对数损失至多 $\beta A(a^2+d^2)/(2r)$。

将固定层换成相邻的场，用[实场标记路 (1)](../../continuity/real-wick.md#被标记的一条路)求混合导数，得
$$
        |\partial_a\partial_d\log Z_H(a,d)|
            \le \frac{Z_H(0,0)}{Z_H(a,d)}\, L_-^{\mathsf T}K L_+ .     \tag{2}
$$
右边的 $K$ 用两端都对齐的图。事实上两个导数分别插入相邻场转动的切向分量。标记核未归一分子至多为对齐时的值，因为其余每条开路径给一个单位场方向点积，模至多为一，闭圈和标记路径的因子不变。

由[固定端隔离 (1)](cutoff.md)，取 $H=2^{4k}$，在先 $L$ 后 $k$ 的极限下，(2) 一致趋零。对两个角积分，取 $a=d$ 的对角及 $d=0$ 的一列，得到
$$
      \sup_a\left\|F_r(a,\cdot)-
           \frac{Z_H(a,0)}{Z_H(0,0)}F_r(0,\cdot)\right\|_{L^2(\pi_H)}
                                \longrightarrow0                    \tag{3}
$$
于同一次序的极限。确实平方恰为 $Z_H(a,a)-Z_H(a,0)^2/Z_H(0,0)$。故也有
$$
   \|U_{r,q}-c_{L,H}U_{r,0}\|_{L^2(\pi_H)}\longrightarrow0,
       \qquad c_{L,H}=\frac{\pi_H U_{r,q}}{\pi_H U_{r,0}},\qquad
                              |c_{L,H}|\le1 .                        \tag{4}
$$
分母一致离零，由 (3)、$Z_H(0,0)\ge1$ 和 $F_r(0,\cdot)$ 一致有界得到，或由对齐正关联及 (3) 直接得到。先对 (3) 作两个 Fourier 积分，各自用期望替换系数，即得 (4)。

## 二　在真空层取消重权

在 $\pi_H$ 下，$\zeta\to1$ 依概率成立于先 $L$ 后 $k$ 的极限，由真空下 $|M|\to m>0$ 和角度均匀即得。因此 (4) 的 $c_{L,H}$ 可再乘 $\zeta^q$。误差的模整体转动不变，重权对这种读数只乘了归一化后的
$$
                 \int_0^{2\pi}\exp(H |M|\cos a)\frac{da}{2\pi}.
$$
固定 $H$ 时此归一化权在真空层 $L^1$ 趋一。读数由[固定端上界](end.md)一致有界，故 (4) 乘入相位后可将 $\pi_H$ 换成 $\pi$。再对 $\overline\zeta^{\,q}$ 配对，用 $\pi U_{r,0}=1$，得到单次极限
$$
   \|U_{r,q}-d_{r,q}\zeta^q U_{r,0}\|_{L^2(\pi)}\longrightarrow0,
       \qquad d_{r,q}=\langle\zeta^q,U_{r,q}\rangle_\pi .
                                                                     \tag{5}
$$
即替换后的式子不再含 $H$。下面计算 $d_{r,q}$。

## 三　固定层附近的初值

由转动协变性，$d_{r,q}$ 是从全零角层出发、经过 $r$ 步后 $\overline\zeta^{\,q}$ 的均值。任取 $0<u<T$，$l=\lfloor u A\rfloor$，有
$$
      U_{r,q}=P^{r-l}U_{l,q},\qquad
      d_{r,q}=e^{-bq^2(T-u)}d_{l,q}+o_L(1) .                         \tag{6}
$$
确实 $P^{r-l}\zeta^q-e^{-bq^2(T-u)}\zeta^q$ 在真空二阶均方趋零，由[方向过程](memory.md)在时间差 $T-u$ 和 $2(T-u)$ 的两次配对得到。$U_{l,q}$ 的二阶范数对每个固定 $u>0$ 有界。

固定 $u>0$，从全零角层出发到第 $l$ 层，$|M|\to m$ 于均方，因相对于 $\pi$ 的密度一致有界。且对任意固定 $H>0$，该层的 $M_1$ 均值不小于真空柱仅在起始层加 $H M_1$ 后的值。这是同向场下 Ginibre 正关联，把起始层场由 $H/A$ 增至无穷。故
$$
       \liminf_L (P^l M_1)(\mathbf0)
           \ \ge\ m e^{-bu}
              \frac{\int_0^{2\pi}\cos a\,e^{Hm\cos a}\,da}
                   {\int_0^{2\pi}e^{Hm\cos a}\,da} .
$$
先送 $H\to\infty$，再送 $u\downarrow0$，可见
$\lim_{u\downarrow0}\limsup_L |1-d_{l,q}|=0$，用 $|1-z^q|\le |q|\,|1-z|$ 于单位圆即可。代入 (6) 得 $d_{r,q}\to e^{-bq^2 T}$。这与 (5) 一起证明 (1)。

例如将两硬端之间留 $2r$ 步，按相对角取出的第 $q$ 个 Fourier 系数和零次系数之比为 $\|U_{r,q}\|_2^2/\|U_{r,0}\|_2^2$，由 (1) 趋于 $e^{-2b q^2 T}$。这条结论先固定了两个完整端面，未要求真空初态已有任何单一谱投影占满。
