# 普通桥低阶时间到无损命中的门槛

**条件推导，待复核。** 三维最近邻自由 XY 于 $\beta_\chi$。取 W 与标准柱曲率界 H。对[任意弱双端的普通桥](../wire/low.md)，若能把相对低阶矩取到一个严格小于 $1/(3-D_2)$ 的阶数，就能把[命中后的二荷时间](../fractal/diagonal.md#命中与时间)中的倍率损失降为常数。还给出只需一枚最大值的较弱条件。这里处理零场普通桥，未把结论用于两端各有场再取横向核。

## 真实时间与条件

有限原格图可在指定完整邻域之外任意减弱边与振幅。$Q_s$ 为最大模半径 $s$ 的盒，中心可任取。两端 $x,y$ 在 $Q_{Ls}$ 外，$Q_{Ls}$ 内格边及振幅完整，$L$ 是一次选定的充分大常数。记 $\mu$ 为非归一的普通桥，$T_B$ 是在集合 $B$ 的绝对时间。用
$$
       b_s^2=E_\infty[z_0^2\bar z_{s e_1}^{\,2}],\quad
       \Gamma_s=s^3 b_s,\quad
       \tau=3-D_2,\qquad
       Z=\frac{T_{Q_{10s}}}{\Gamma_s},\quad h=\int Z\,d\mu .
$$
由[严格二荷指数](../endpoint/coincidence.md)及正规变化，$\Gamma$ 的指数为 $\tau>3/2$。取 $h>0$，否则下面的命中质量本已为零。设原格上有某个固定 $p$ 满足
$$
               0<p<\frac1\tau,\qquad
               \int Z^p\,d\mu\le C_p h .                           \tag{1}
$$
这要对所有上述弱端图一致。则
$$
       \boxed{\qquad
           \mu\{\gamma\cap Q_s\ne\varnothing\}
                          \le C h .\qquad}                          \tag{2}
$$

事实上可以只假设以下条件替代 (1)。对 $K\gg1$ 取 $r=\lfloor s/K\rfloor$，$s\ge2K$。令 $B$ 遍历 $Q_{10s}$ 内半径不超过 $L' r$ 的格盒，$L'$ 是[远删保护](../fractal/protect.md#先读一条普通桥)相对于上面 $L$ 要求的充分大固定数。只需有任意大的整数 $K$ 使
$$
     \limsup_{s\to\infty}\ \sup_{\mu}
       \frac1h\int\max_B \frac{T_B}{\Gamma_s}\,d\mu
                      = o(K^{1-\tau}) ,                             \tag{3}
$$
小量沿这些 $K$ 取。这里保留了 $h$ 单位，不使用可能更大的 $\mu(1)$ 或全格端距上界。

## 同时看许多小盒

记 $\Lambda(r)$ 为半径 $r$ 上 (2) 所需的最小常数。每个固定半径该量有限，因在命中格点的一枚访问至少有固定正概率用时超过常数。具体在[实际时间密度](../../os/vector/suffix.md#时间密度)中给定离散步列与其它点的时间，若该点访问 $k\ge1$ 次，则总时间在 $(0,1)$ 上有密度正比于 $u^{k-1}$ 乘余图配分。只变该点振幅的配分比上下有固定界。所取命中点可以只用离散步列挑出。

固定 $K$ 充分大，$s$ 充分大。用步长 $r$ 的格网、半径 $r$ 的小盒 $J$ 覆盖 $Q_{3s}\setminus Q_{2s}$。令 $J^*=L' J$，以同心放大表示。所有 $J^*$ 留在 $Q_{10s}$ 内，重数至多常数 $C_0$，与 $K$ 无关。每条命中 $Q_s$ 的桥至少触及 $cK$ 枚不同的小盒。

取 $z>0$，只在 $Q_{10s}\setminus J^*$ 以 $z/\Gamma_s$ 的势删圈。由[远删保护 (3)](../fractal/protect.md#先读一条普通桥)，
$$
 \int\mathbf1_{\{\gamma\cap J\ne\varnothing\}} e^{-z Z}\,d\mu
     \le 2\Lambda(r)
            \int \frac{T_{10J}}{\Gamma_r}
                 e^{-z (Z-T_{J^*}/\Gamma_s)}\,d\mu .                \tag{4}
$$
左侧先丢掉 $J^*$ 的衰减，换成保护 $LJ$ 时删圈后各份图上的命中质量，再用半径 $r$ 的定义，最后放开保护。这里每个小盒可单独删圈，从不要求同一份删圈结果保护全体小盒。删圈可以改变远端的振幅，故递推始终以允许任意远处削弱的真实两端为单位。

在右侧的同一条桥上，把 $T_{J^*}\le \Gamma_s Z/2$ 的小盒合计，得到至多 $C_0 Z e^{-zZ/2}$ 乘 $\Gamma_s/\Gamma_r$。其余小盒至多 $2C_0$ 枚，付最大值。左侧相加后除以 $cK$，再用 $1-e^{-z Z}\le z Z$，得到
$$
 \boxed{\quad
 \frac{\mu\{\gamma\cap Q_s\ne\varnothing\}}{h}
 \le z+C \frac{\Gamma_s}{K\Gamma_r}\Lambda(r)
    \left[
       \frac{\int Z e^{-z Z/2}\,d\mu}{h}
         +\frac{\int\max_B (T_B/\Gamma_s)\,d\mu}{h}
    \right].
       \quad}                                                       \tag{5}
$$

由[已有的相对低阶时间 (1)](../wire/low.md#结论)，第一项至多 $C z^{-\kappa}$，$z\ge1$，某个 $\kappa>0$，不需新的 (1)。固定 $K$ 时 $\Gamma_s/\Gamma_r\to K^\tau$。故若有 (3)，先选固定 $K$ 使第二项贡献的 $\Lambda(r)$ 系数小于 $1/4$，再选固定 $z$ 使第一项贡献也小于 $1/4$。则所有充分大的 $s$ 均有 $\Lambda(s)\le z+\Lambda(\lfloor s/K\rfloor)/2$。用有限多个小半径作起点得到 (2)。

## 低阶矩足够时

令 $W_*=\max_B T_B/\Gamma_s$。对任意固定大整数 $l$ 和 $d<\tau(1-1/l)$，由[双弱端上占据 (3)](../wire/pair.md#结论)有
$$
                    \int W_*^l\,d\mu\le C_l K^{-dl}h.
$$
固定倍数的半径换算吸入常数，完整邻域起初已留足。用 $W_*\le Z$ 和 (1) 插值，
$$
        \int W_*\,d\mu
          \le\left(\int Z^p\,d\mu\right)^{(l-1)/(l-p)}
              \left(\int W_*^l\,d\mu\right)^{(1-p)/(l-p)}
          \le C_{p,l} K^{-dl(1-p)/(l-p)} h .
$$
指数可任意接近 $\tau(1-p)$。当 $p<1/\tau$ 时严格大于 $\tau-1$，故得 (3)。

已有的低阶范围仅给 $p$ 略低于一。若直接用零阶 $\int1\,d\mu$ 和高阶插值，保留的质量是 $\mu(1)$，对两端都在外侧时未必由 $h$ 控制。当前尚未得到 (3) 所需的幂。
