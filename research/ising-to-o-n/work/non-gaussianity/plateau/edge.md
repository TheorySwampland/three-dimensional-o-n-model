# 带固定两端荷源时根点边数的指数矩

**研究推导，待复核。** 沿用[单点公式](site.md)的零场球面图，$N\ge2$。假定点 $i$ 的度数和相邻边强有上界。各边副本数 $n_e$ 按边指数的幂次计，令 $D_i=\sum_{e\ni i}n_e$。记 $H_l(i,j)$ 为该页的归一化 $l$ 荷二点。对任意固定非负整数 $l$、任意 $a>0$，在带源权的边数展开上有

$$
 \boxed{\qquad
       \frac{\sum_{\mathbf n} e^{aD_i} w_l(\mathbf n)}
            {\sum_{\mathbf n}w_l(\mathbf n)}
                    \le C_{N,l,a} .
       \qquad}                                                      \tag{1}
$$

$w_l$ 是 $\langle z_i^l\bar z_j^l\rangle$ 未除配分前的各边幂次权，常数还依赖上述两项上界。分母为零时读成相乘式。另取 $i\ne j$，在**无源**真空图中拆两点，$2k$ 根交线。对每个固定整数 $r\ge1$，

$$
    \boxed{\qquad
         H_{2r}(i,j)\le\Pr(k\ge r)
            \le\mathbb E[e^{aD_i}\mathbf1_{\{k\ge r\}}]
            \le C_{N,r,a} H_{2r}(i,j).
          \qquad}                                                   \tag{2}
$$

特别可以在 $k\ge r$ 上支付任意固定阶的 $k$ 次幂，仍保留完整的荷衰减。

## 根点的一条边

条件于每点前两色的平面半径以及其余实色的各自绝对值。角度图为铁磁 XY，边强为原边强乘两端平面半径。每个其余实色单独给一份铁磁 Ising。源只给非负的半径幂及平面的角荷。这项条件只是对球面先验作积分分解，所有带源配分在此分解中均非负。边幂次是平面与各实色的副本数之和。

对每个实色，给定各边副本数的奇偶性，合法奇偶下各边为独立 Poisson 数条件于各自奇偶，参数有上界，任意固定指数矩有统一上界。处理平面时取边 $iu$ 的有效强度 $t\ge0$。角权展开为

$$
    e^{t\cos(\varphi_u-\varphi_i)}
       =\sum_{m,n\ge0}\frac{(t/2)^{m+n}}{m!n!}
                           e^{\mathrm i(m-n)(\varphi_u-\varphi_i)} .
$$

令 $h=m-n$，把该边删掉，余图的归一化角读数为

$$
       Z_h=\left\langle
         e^{\mathrm i((l-h)\varphi_i+h\varphi_u-l\varphi_j)}
             \right\rangle_{\mathrm{删边}} \ge0 .
$$

当 $h\ge l$，由整体转角可先钉住 $u$ 的角为零。其余只有 $h-l$ 枚在 $i$ 和 $l$ 枚在 $j$ 的同号腿。[钉点同号比较 (2)](../reconnect/pin.md#钉点后的同号源)给 $Z_h\le Z_l$，因为另加的腿自身矩至多一。当 $h\le0$，钉住 $i$ 同理得 $Z_h\le Z_0$。这也处理 $u=j$。

对每个 $b>0$，记

$$
          I_h(t)=\sum_{m-n=h}\frac{(t/2)^{m+n}}{m!n!}.
$$

则

$$
        \sum_{h\in\mathbb Z} I_h(e^b t)Z_h
                 \le C_{l,b}\sum_{h\in\mathbb Z} I_h(t)Z_h .
$$

确实当 $0\le h\le l$，用幂级数首项得 $I_h(e^b t)\le C_{l,b} I_h(t)$，上界对有界 $t$ 一致。$h>l$ 的权和至多 $C_{l,b}t^{l+1}$，可付给 $I_l(t)$ 项。$h<0$ 的权和有界，付给 $I_0(t)$。这就控制了该边的全部平面副本数 $m+n$。先把实色和角图合并，再对先验半径积分，最后对 $i$ 的有限条相邻边用 Hölder，得到 (1)。

## 拆点以后

[交线公式 (6)](site.md#从交线读出球谐)可在两边乘任意只读边副本数的非负权，因为拆点只对配对和颜色积分。具体用 $e^{aD_i}$ 得到

$$
      \mathbb E\left[e^{aD_i}
             \frac{(k)_{\downarrow r}}{(\theta+k)_{\uparrow r}}\right]
                            \le C_{N,r,a} H_{2r}(i,j)
$$

由 (1)。比值在 $k<r$ 为零，在 $k\ge r$ 不小于 $r!/(\theta+r)_{\uparrow r}$，且至多一。故有 (2)。

