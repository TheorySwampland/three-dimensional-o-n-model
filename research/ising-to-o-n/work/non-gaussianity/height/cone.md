# 用上侧锥内的有界时间势达到一半的对数增长

**研究推导，待复核。** 沿用[逐层内区时间律](chain.md)的假设和 $\mathbb Q_i,\mathbb M_i$。取记号 $\omega$ 中的任一单位向量 $e$，可由 $\tau_C$ 前的资料及再加的独立随机性给出。终点为 $b\in C$。对二进长度 $d\le s$ 定义
$$
       Y_d(b,e)=\{y:d\le |y-b|_2<2d,\quad e\cdot(y-b)>c d\}.
$$
取 $C$ 的边长 $s$ 作格点单位，$m_d=d^3 b_d$，仍只读 $\tau_C$ 以后的实际时间 $T$。$D_C$ 取充分大以包含这些区域及下文所用窗口。

给定任意 $\xi>0$，可选 $c>0,V<\infty$，使每个固定二进比例 $0<r<1/4$ 有
$$
 \boxed{\quad
   \limsup_i
   \frac{\displaystyle\int_{\{b\in C\}}
       \exp\!\left(-V\sum_{rs\le d\le s}\frac{T_{Y_d(b,e)}}{m_d}\right)
                                      d\mathbb M_i}
        {\displaystyle r^{-\xi}\sqrt{X_{rs}/X_s}}\ \le C_\xi .
 \quad}                                                               \tag{1}
$$
求和按二进长度。$c,V,C_\xi$ 与 $r$、层间倍率 $M$、[尺度条件 (1)](terminal.md)的常数无关，允许足够大的 $s$ 依赖这些量。只使用所写各档之和，不要求每一档都付时间。

## 连续时间试验

取[全空间对称过程](../passage/whole.md) $Z$ 和
$$
 \psi(\lambda)=1/(\alpha\phi(\lambda)),\qquad
       \widehat G(p)=\phi(|p|_2^2),\qquad
                  \Phi(l)=1/\psi(l^{-2}).
$$
由[尺度比较](../passage/whole.md#径向尺度)，在这里仍有
$$
 \Phi(1)\asymp1,\quad
       \Phi(l)\asymp l^3 G(l),\qquad
   (l/t)^2\le\Phi(l)/\Phi(t)\le C(l/t)^{\delta}
                                      \quad(0<l\le t).              \tag{2}
$$
$\delta>0$ 及比较常数只需全区间的普通增长、轴值比较及归一 $\alpha\asymp1$，不使用当前列向内 $1+\eta$ 的比较常数。用旋转取 $e=e_1$。

取大常数 $B_0\ge8$，稍后只依 $\xi$ 及上述比较常数选取。对于任一 $l\ge r$ 且 $D=B_0 l\le1$，要求时间势 $v$ 满足
$$
          v(z)\ge B_0^4/\Phi(D)
                \qquad(z_1\ge 2l,\ |z|_2\le D).                    \tag{3}
$$
这里 $D$ 只表示连续空间的目标半径。可以连续地同时满足所有这些要求。例如取径向大小为 $B_0^4/\Phi(|z|_2)$，乘上 $[0,1]$ 中的连续截断，在
$2r\le |z|_2\le1,\ z_1\ge 2|z|_2/B_0$ 上等于一，支在
$r<|z|_2<3/2,\ z_1>|z|_2/B_0$。下文在首个速率 $v$ 的独立指数标记 $\tau$ 停止。

## 单步和过冲

从任意 $|x|_2\le l$ 出发，令 $\sigma_D=\inf\{t:|Z_t|_2>D\}$，$\rho=\tau\wedge\sigma_D$。则
$$
 \boxed{\begin{aligned}
        \mathbb E_x\rho&\le C\sqrt{\Phi(l)\Phi(D)},\\
   \Pr_x\{\sigma_D\le\tau,\ |Z_{\sigma_D}|_2\ge t\}
              &\le C\frac{\sqrt{\Phi(l)\Phi(D)}}{\Phi(t)}
                                             \quad(t\ge D).
 \end{aligned}}                                                       \tag{4}
$$
$C$ 不依赖 $B_0$。先记 $\sup_{|y|\le D}\mathbb E_y\sigma_D\le C\Phi(D)$。确实对第一坐标用 $\cos(Z_t^{(1)}/D)$ 的[补偿鞅](../interior/maximum.md#到达上侧以前的空间振幅)，停止前余弦至少 $\cos(1)>0$，先取有界截断即可。

令 $\sigma=\inf\{t: Z_t^{(1)}>3l\}$。取独立均值 $\Phi(D)$ 的指数时间 $\mathbf a$。由[指数时刻的最大值 (3)](../passage/record.md#指数时间内的最大值)，
$$
        \Pr_x(\mathbf a<\sigma)\lesssim
                         \sqrt{\Phi(l)/\Phi(D)} .
$$
这用起点至上侧的距离至多 $4l$。因此
$\mathbb E_x(\mathbf a\wedge\sigma\wedge\sigma_D)
 \le\Phi(D)\Pr_x(\mathbf a<\sigma)$。若 $\mathbf a$ 最早，用余下的平均出球时间界。于是
$\mathbb E_x(\sigma\wedge\sigma_D)\lesssim\sqrt{\Phi(l)\Phi(D)}$。

若先到 $\sigma$，只在尚未标记也未出球时继续。从该处到位移大于 $l$ 或出球以前，(3) 保证有速率 $B_0^4/\Phi(D)$ 的标记。该段均时至多为此速率的倒数。先发生位移大于 $l$ 的概率至多 $C\Phi(D)/(B_0^4\Phi(l))\lesssim B_0^{-2}$，这是在位移出球和该速率的指数时间中较早者，对 $\cos(p\cdot(Z_t-Z_0))$ 停止并在 $|p|\le1/l$ 内平均。若需继续，再以 $C\Phi(D)$ 的均时上界收费。因 $\sqrt{\Phi(l)/\Phi(D)}\ge1/B_0$，得 (4) 第一式。第二式对 $\rho$ 作相同的余弦估计，平均频球半径取 $1/t$。事件上 $\Vert Z_\rho-x\Vert_2\ge t-l\ge t/2$，故平均后的 $1-\cos$ 有固定正下界。这里每次在停止以后使用的独立增量及剩余指数时间，可先作二进网格逼近再用右连续性。

## 不把落点向上取整到下一档

令 $A(t)=t^{-\xi}\sqrt{\Phi(t)}$ 于 $t\le1$，$A(t)=\sqrt{\Phi(1)}$ 于 $t>1$。由 (4)，
$$
       \mathbb E_x[\mathbf1_{\{\sigma_D\le\tau\}} A(|Z_{\sigma_D}|_2)]
                    \le C B_0^{-\xi} A(l).                          \tag{5}
$$
事实上先用 $D^{-\xi}\sqrt{\Phi(|Z_{\sigma_D}|_2)}$ 上控被积量。对递增的 $\sqrt{\Phi}$ 作尾积分，$D$ 处的值乘第一档概率至多 $C\sqrt{\Phi(l)}$，后续只用
$\int_{\sqrt{\Phi(D)}}^\infty v^{-2}dv=1/\sqrt{\Phi(D)}$。
过冲可以跨过任意多档。把 $B_0$ 取得使 (5) 系数小于 $1/2$。

从零点用 $l=r$ 开始，若未标记先出球，改用落点的**实际**长度为下一步的 $l$。一旦 $l>1/B_0$ 就停下。每一步至少放大 $B_0$，有限步即停，记最后的时间为 $S$。用 (5) 求几何级数，因 $l>1/B_0$ 时 $A(l)\gtrsim_{B_0}1$，由 (4) 还有
$$
              \Pr_0\{S<\tau\}+\mathbb E_0 S
                    \le C_\xi r^{-\xi}\sqrt{\Phi(r)} .              \tag{6}
$$
若 $r>1/B_0$ 可直接扩大常数。对每个[平移后的光滑响应](chain.md#可用的移动时间势) $H_f^\omega$，在半径二的球上有一致导数上界，取 $f$ 光滑且在目标单位胞上至少为一。对 $H_f^\omega$ 乘等于一于半径一球的光滑紧支截断。用[补偿鞅及 Fourier 反演](../interior/maximum.md#对上侧的吸收)，由 $\psi(|p|^2)\lesssim 1+|p|^2$，函数在 $Z_S$ 的均值与原点值相差至多 $C\mathbb E_0 S$。在 $S=\tau$ 上位置在单位球内（与出界同刻的例外概率为零），其余用 (6) 及 $H_f^\omega\ge0$。故[移势公式 (4)](chain.md#可用的移动时间势)右侧至多 $C_\xi r^{-\xi}\sqrt{\Phi(r)}$。

## 回到格点

每个固定 $r$ 先取共同极限，方向也是所保留的记号。把连续势沿 $e$ 旋转，可直接用 $e\cdot z$ 写截断，连续依赖 $e$。在任一所涉二进壳 $u=d/s$ 上，
$$
           \lim_s m_d/m_s=u^3\sqrt{K(u)}\asymp\Phi(u),\qquad
            \lim_s X_{rs}/X_s\asymp\Phi(r).
$$
分别用 $2\alpha^2G^2\le K\le4\alpha^2G^2$ 和 $g_d\asymp X_d/d^3$。常数对固定后再取极限的所有比例一致。故取 $c<1/B_0$、$V$ 足够大，(1) 中的总势在任一充分大的格点逐点覆盖这份连续势除以 $m_s$。用刚证的连续结论得 (1)。所有常数不依赖所取聚点，遂可取上极限。
