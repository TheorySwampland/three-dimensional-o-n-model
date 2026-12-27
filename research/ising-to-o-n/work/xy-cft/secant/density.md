# 圆盘中心的小平移排除径向奇异部分

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一磁聚点。在[全步长的盘形导数](point.md)中，径向测度先允许有奇异部分。这里在圆周上平均一枚固定的平移，分别按径向变形及真正的平移酉读取。两份读数的差为超一次量，得到半径方向的平滑估计。无需伸缩不动。

## 结论

沿用[完整模对数与向量](radial.md#结论)的记号，$0<a<b$，$n_\theta=(\cos\theta,\sin\theta)$，$K_r$ 为时间零半径 $r$ 的盘的 $-\log\Delta$，$\xi$ 为规定的小盒光滑向量或有限和。则[联合测度 (1)](radial.md#结论)满足
$$
 \boxed{\quad
       d\mu_\xi(r,\theta)=p_\xi(r,\theta)\,dr\,\frac{d\theta}{2\pi},
               \qquad p_\xi\ge0,\quad p_\xi\in L^1((a,b)\times S^1).
        \quad}                                                      \tag{1}
$$
特别地，$r\mapsto K_r[\xi]$ 绝对连续，每一对 $a<r_1<r_2<b$ 上的总增量都是 (1) 在这段上的总量。对任意连续实函数 $f$，
$$
 \frac{[K(O_{r,h}(f))-K_r][\xi]}h
                 \longrightarrow
             \int f(\theta)p_\xi(r,\theta)\,\frac{d\theta}{2\pi}    \tag{2}
$$
在 $L^1_{\rm loc}(dr)$ 中成立，且对 $f$ 的紧族一致。几乎每个 $r$ 上同时对全部 $f$ 也有同一式。未断言逐个 $r$ 都可取导数。

## 等角平均的平台

先用[带热隙的向量](radial.md#先在带热隙的向量上保留正幂) $\zeta=e^{-uH}\xi$，$u>0$，原始各局部算子已在平移上光滑化并保留严格支撑余量。记
$$
    k(r)=K_r[\zeta],\qquad
    Z_h(r,f)=\int [K(O_{r,h}(f(\cdot-\alpha)))-K_r][\zeta]\,
                                       \frac{d\alpha}{2\pi}.
$$
固定 $I\Subset(a,b)$ 为闭区间，$L^1$ 范数取在 $I$ 上，也允许稍微放大的区间。以下取 $h>0$ 充分小。若 $0\le f\le2$ 且 Lipschitz 常数至多一，则有某个 $\delta>0$ 使
$$
   \left\| Z_h(r,f)-
       \int [k(r+hf(\theta))-k(r)]\,\frac{d\theta}{2\pi}
          \right\|_1\le C_\zeta h^{1+\delta}.                       \tag{3}
$$
注意被积函数按整盘半径的**实际平移**读取，尚未用到半径的导数。

给出随格数增长的常数。用[分叉相加 (4)、(6)](radial.md#半径平移代替待证的伸缩酉)的 $c=c_u>0$，高度上界固定为二。取 $w=h^{1/1000}$，把圆周分成 $n$ 个等格，$n$ 为二的幂，且 $nw$ 充分小。用[连续平台](radial.md#小缝和不同步长) $b_i^w$，即离端点 $w$ 内为零，离端点 $2w$ 以上为一，中间线性。令 $U=1-\sum_i b_i^w$。由 (4) 的绝对值原本就在半径积分内，对于任意 $0\le t_i\le2$，
$$
     \left\| Z_h\Big(r,\pm\sum_i t_i b_i^w\Big)-
                   \sum_i Z_h(r,\pm t_i b_i^w)\right\|_1
                                       \le C n h^{1+c}.
$$
每次分叉的角余量至少 $w/10$，故常数不依赖每组的格数或边数。对 $0\le t\le2$ 另有
$$
                \|Z_h(r,\pm t U)\|_1\le C n h(w+h^c).              \tag{4}
$$
具体地，取 $M\asymp1/(nw)$ 为二的幂，等距的 $M$ 份相位使每组小峰的间距在 $16w$ 与 $32w$ 之间。全部 $nM$ 只小峰依同样分叉相加，与整圈变动相比较，再按每个相位合回，误差合计至多 $C n M h^{1+c}$。整圈移动的 $L^1$ 不超过 $C h$，因 $k$ 不减而有界。均匀转角使 $M$ 份的平均完全相同，且各项同号，除以 $M$ 正给 (4)。

对同一 $t$，$n$ 个 $Z_h(r,\pm t b_i^w)$ 按定义完全相等。令所有 $t_i=t$，将缺缝的整圈视为从半径 $r\pm ht$ 反向移动缝，结合 (4) 得
$$
     \left\|Z_h(r,\pm t b_i^w)
            -\frac{k(r\pm ht)-k(r)}n\right\|_1\le C h(w+h^c).
                                                                    \tag{5}
$$
下盖用各格 $f$ 的下确界乘 $b_i^w$，上盖从二减去各格 $2-f$ 的下确界乘 $b_i^w$。上盖的 (5) 在 $r+2h$ 使用。两批有号和相对于相应的上下 Riemann 和，误差各至多 $Cnh(w+h^c)$。由单调性，两份和之间包含 (3) 的角积分，且差的 $L^1$ 至多 $C h/n$，因为每格的半径平移量只相差 $2\pi h/n$ 以内。故 (3) 左边至多
$$
                        C h[n^{-1}+nw+n h^c] .
$$
取 $0<\delta<\tfrac12\min(1/1000,c)$ 及 $n\asymp h^{-\delta}$，即得 (3)。

## 平移圆心与改变半径

取 $0\le q\le1$，考虑半径 $r+h$、中心为 $h q n_\alpha$ 的盘，旋转均值读数记 $B_h(r,q)$。由平移协变，
$$
    B_h(r,q)=\int K_{r+h}[U(-h q n_\alpha)\zeta]\,
                         \frac{d\alpha}{2\pi}
                  =k(r+h)+O_\zeta(h^2).                            \tag{6}
$$
$U$ 是空间平移酉。说明一致的二阶余项。局部制备、其平移导数至二阶以及任意固定小平移都在两只端点盘上有共同的模绝对一阶矩界，由[热探针 (1)–(3)](../armmotion/heat.md#两张实开片)。两半单调给中间盘的一致上界。故在模绝对半阶图范数中可把向量差写成平移导数的积分，再作一次同样的积分。也可以先对固定盘的模谱截断，作向量积分，再用共同矩界。配对后的一次项随 $n_\alpha$ 线性，平均为零，得 (6)。

另一方面该盘沿 $n_\theta$ 的径向函数为
$$
       hq\cos(\theta-\alpha)
          +\sqrt{(r+h)^2-h^2 q^2\sin^2(\theta-\alpha)}
             =r+h[1+q\cos(\theta-\alpha)]+O_I(h^2).
$$
令 $f_q(\theta)=1+q\cos\theta$。用中心半径 $r\pm C_I h^2$ 和同一 $f_q$ 夹住，得
$$
        \| B_h(r,q)-k(r)-Z_h(r,f_q)\|_1\le C_\zeta h^2 .
$$
确实 $r\mapsto k(r)+Z_h(r,f_q)$ 不减且在稍大区间内一致有界。将 (3)、(6) 代入，平移半径变量 $r+h\mapsto r$，得到
$$
        \left\| k(r)-\int k(r+h q\cos\theta)
                                \,\frac{d\theta}{2\pi}\right\|_1
                                    \le C_\zeta h^{1+\delta}.       \tag{7}
$$
常数不依赖 $q$。全过程只用空间平移，未假定任何伸缩酉。

## 相邻两只核的导数

在开单位圆盘上取一份径向的光滑紧支概率密度。以它的径向边缘对 (7) 中 $q$ 积分，令 $\rho$ 为它的第一坐标边缘，则 $\rho$ 是偶的光滑紧支概率密度。记 $\rho_h(x)=h^{-1}\rho(x/h)$，有
$$
                       \|k-\rho_h*k\|_1\le C_\zeta h^{1+\delta}.
$$
右边可在稍大的区间上用。在 $I$ 上，
$$
 \begin{aligned}
  \|(\rho_h*k)'-(\rho_{h/2}*k)'\|_1
    &\le \|\rho_h'*(k-\rho_{h/2}*k)\|_1
           +\|\rho_{h/2}'*(k-\rho_h*k)\|_1
       \le C_\zeta h^\delta .
 \end{aligned}
$$
两个交叉卷积导数恰好相消。沿二进步长求和可见导数在 $L^1$ 中收敛。分布极限是 $dk$，所以 $dk$ 绝对连续。因 $k$ 不减，每点均与绝对连续代表相同。并且 $\|(\rho_h*k)'\|_\infty\le C_\zeta/h$。由插值，导数之差在 $L^p$ 中为 $O_\zeta(h^{(1+\delta-p)/p})$，故这份有热隙的向量还给出
$$
                 k'\in L^p_{\rm loc}(dr)\quad (1<p<1+\delta).
                                                                    \tag{8}
$$
这里的 $\delta$ 可依赖热隙与制备位置。

## 撤去热隙及角方向

对原向量 $\xi$，可取上述 $\zeta_j$ 使
$$
        E[\zeta_j-\xi]\longrightarrow0,\qquad
                       E=K_{2b}-K_{a/2},
$$
由[端点盘控制](radial.md#撤去热隙和测度)即可。联合测度满足
$$
       \|\mu_\eta-\mu_{\eta'}\|_{\rm TV}
                         \le E[\eta-\eta']^{1/2}
                           (E[\eta]^{1/2}+E[\eta']^{1/2}).          \tag{9}
$$
这是将测度作用在每个 Borel 集上的正二次型作极化，再对任意有限分割作 Cauchy 不等式。总量上界用第一边缘。因而第一边缘在总变差下收敛，原向量的径向测度也绝对连续。

转角 $\alpha$ 对应的真空酉记为 $V(\alpha)$。它保持两端点盘，故同两者的模谱投影分别对易。由强连续，
$$
               E[V(\alpha)\xi-\xi]\to0
                                    \qquad(\alpha\to0).
$$
旋转后的向量具有相同的局部制备条件，联合测度按角方向平移。由 (9)，此平移在总变差中连续。用圆周光滑近似单位作卷积，每一份都是相对于 $dr\,d\theta$ 绝对连续的测度，因为其半径边缘已经绝对连续，角上是光滑化的条件测度。这些卷积按总变差收敛，得 (1)。

最后由[几乎每个半径的唯一导数 (1)](point.md#结论)已有 (2) 的点态版本。若 $\|f\|_\infty\le L$，差商绝对值均由
$$
              \frac{K_{r+L|h|}[\xi]-K_{r-L|h|}[\xi]}{|h|}
$$
上盖。右边现于每个紧半径段在 $L^1$ 中收敛到 $2L\,\partial_r K_r[\xi]$，因为是可积密度的区间平均。因此差商一致可积，得 (2)。任一紧函数族可在一致范数下以有限张 $f_i$ 作 $\epsilon$ 网，用 $f_i\pm\epsilon$ 的差商与极限同时夹逼即可。向量的交叉读数按极化满足同样结论。
