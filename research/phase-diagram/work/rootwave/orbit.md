# 前列零点对整盒谱的逐档响应

研究推导，待复核。三维最近邻，任意固定有限 $N\ge2$。$\beta$ 在 $\{m_*>0\}$ 内任意紧区间 $J$，$L$ 取二次幂，$V=L^3$，$\mu_h$ 是立方环面上的周期律，指数外场为 $h\sum_i T_i$。$T$ 为指定单位分量。写 $m=m_*$，$\rho$ 为体刚度，$A=(N-1)m^3/\rho^2$。采用[首根热导数](../../../ising-to-o-n/work/phase-diagram/first.md)与[前列零点](../thermal/nodal.md)的归一化，令
$$
 B=\left|V^{-1}\sum_i s_i\right|^2,\quad
 W_k=V^{-1}\left|\sum_i e^{\mathrm i k\cdot i}s_i\right|^2,\quad
 F_L(z)=\mu_0 e^{\mathrm i z\overline T},\quad
 \overline T=V^{-1}\sum_i T_i .
$$
$z=z_{a,L}$ 为 $F_L$ 的第 $a$ 个正零点，$a\ge1$ 固定。$k$ 在 $[-\pi,\pi)^3$ 的格频中取。定义一份归一化的留数
$$
 \mathscr L_L(Y)=-mV\frac{\mu_0(Y e^{\mathrm i z\overline T})}{zF'_L(z)},
     \qquad \mathscr L_L(k)=\mathscr L_L(W_k).
$$
这里下标 $a$ 省去。对共同内旋转不变的实读数，留数为实数。整盒极限使用[零场分类](../../../ising-to-o-n/work/continuity/sphere.md)及[周期经验估计](../thermal/round.md#固定精度的零场集中)。亦可与 [Barez 定理 1、2](https://hexagonmath.org/pdf/2612.07648v1#page=1)对照。此处的极限因周期而平移不变，磁化连续性本身不要求有序集连通。

## 结论

写 $\mathcal L(k)=-\partial_h S_{0+}(k)$ 为[有序区连通点积谱的场导数](../response/band.md)取负号后的无限体积函数，只在 $k\ne0$ 处使用。有常数 $c,\eta>0$ 使以下两式成立。
$$
 \begin{aligned}
 \mathscr L_L(k)&=A|k|^{-4}+O(L^{4-\eta})
              &&(0<|k|\le L^{-1+c}),\\
 \left|\frac1V\sum_k\psi_n(k)\mathscr L_L(k)
                 -\int\psi_n(k)\mathcal L(k)\frac{d^3 k}{(2\pi)^3}\right|
       &\le C_\psi n L^{-\eta}
              &&(1\le n\le L^{1-c/2}).
 \end{aligned}                                                        \tag{1}
$$
$n$ 取二次幂，$\psi_n(k)=\psi(nk)$，$\psi$ 是支撑于 $1/3\le|u|\le5/2$ 的光滑实偶函数。$n=1$ 时另取支撑在 $|k|\ge1/3$ 的光滑实偶环面函数。第一式的误差可取为 $O(|k|^{-4}L^{-\eta})$，两式的 $\eta$ 可同时减小。下一页从此得到[全部非零格频和长键](bond.md)的逐个结论。

## 零点只读模长

令 $\phi(z)$ 为单点均匀球面上 $T$ 的特征函数，$j_a$ 为其第 $a$ 个正零点，$H=hV$。在本节 $0\le H\le L^{1+\theta}$，$\theta>0$ 充分小。由[整盒矩 (1)](../thermal/round.md#结论)、[磁矩估计 (4)](../thermal/nodal.md#只改变全图平均的模长权)和[周期磁化偏差 (1)](../thermal/casimir.md#结论)，对任意固定 $p$，
$$
 \|B-b_H\|_{p,h}\le C_p/L,\qquad b_H=\mu_h B=m^2+O(L^{-1+3\theta}),
 \qquad b_0=m^2+O(L^{-1}).
$$
共同旋转不变的 $Y$ 可在 $\mu_0(Y e^{\mathrm i z\overline T})$ 中把指数换成 $\phi(z\sqrt B)$。于是 $z=j_a/m+O(L^{-1})$，$F'_L(z)=m\phi'(j_a)+O(L^{-1})$ 一致离零。这里按有界复圆盘对 $\phi(z\sqrt B)$ 及其 $z$ 导数作 Taylor 后，用单点零点简单即可。对 $B$ 再作一次展开，因常数项与 $Y-\mu_0 Y$ 正交，
$$
 \mathscr L_L(Y)=-\frac{V}{2m}\operatorname{Cov}_0(Y,B)
                    +O\big(L\|Y-\mu_0 Y\|_{2,0}\big).                 \tag{2}
$$
同理对真实正场，写 $f_H(v)=\partial_H\log\phi(-\mathrm i H\sqrt v)$。在 $H\ge1$ 有
$$
 \begin{aligned}
 \partial_h\mu_h Y&= V f_H'(b_H)\operatorname{Cov}_h(Y,B)
                       +O\big(L\|Y-\mu_hY\|_{2,h}\big),\\
 f_H'(b_H)&=(2m)^{-1}+O(H^{-1}+L^{-1+3\theta}) .
 \end{aligned}                                                       \tag{3}
$$
$f_H$ 的 Taylor 余项在 $0\le v\le1$ 上至多 $C(v-b_H)^2$，对 $H\ge0$ 一致。确实在离零区域使用[单方向的矩](../thermal/nodal.md#只改变全图平均的模长权)，其它位置直接用 $|f_H|\le1$。下文用 $h_\pm=L^{-2\pm\theta}$，$H_\pm=h_\pm V$。

## 最低一段格频

此处先固定一份充分小的 $\theta>0$。对非零 $k$，由[周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)有 $\|W_k\|_{p,h}\le C_p|k|^{-2}$。因此
$$
 \left|\partial_H\operatorname{Cov}_h(W_k,B)\right|
    =|\kappa_h(W_k,B,f_H(B))|\le C|k|^{-2}L^{-2}.
$$
从 $H_-$ 积到零，合用 (2)、(3) 得
$$
     \mathscr L_L(k)=-\left.\partial_h\mu_h W_k\right|_{h_-}
                                  +O(L^{4-\theta}).
                                                                    \tag{4}
$$
只须在 $h_-$ 估右边。记 $M=\mu_h T_0$，$Q(k)$ 为单一横向连通谱，$P(k)$ 为纵向连通谱。在 $h_-\le h\le h_+$ 上，由[有限尺寸谱 (5)](../thermal/finite.md#在有限图直接估谱导数)及[周期横向谱 (3)](../thermal/casimir.md#纵向响应的离散主项)，
$$
        Q(k)=\frac{m^2}{\rho |k|^2+mh}
                             +O(L^{4/3+O(\theta)+\epsilon}),\quad
        P(k)\le C L^{1+2\theta},\qquad M=m+O(L^{-1+3\theta}).
$$
另对 $D=Q,P$ 均有
$$
                  |M\partial_h D+D^2|\le C L^{10/3+O(\theta)+\epsilon}.
$$
这是所引周期横向谱证明中对均值平方的两次场微分界。纵向同样取 $T$ 方向的两枚相反频率，使用[有限图的实倾斜 (2)–(4)](../thermal/finite.md#实倾斜下的矩)和同一节中对任一内方向的单频均值微分。对块尺度 $l<L$ 的每点平方，取 $1/l$ 与 $L^{-1+2\theta+\epsilon}\sqrt l$ 的较小值，顶层取 $L^{-1+\theta}$，按二次幂求和并作实参数插值，合计 $O(L^{-2/3+O(\theta)+\epsilon})$。最后除 $h^2$。这一步没有对未微分的误差直接求导。

由 $\mu_h W_k=(N-1)Q(k)+P(k)$，取小的 $\epsilon,\theta$，得
$$
   -\left.\partial_h\mu_h W_k\right|_{h_-}
       = A\big(|k|^2+mh_-/\rho\big)^{-2}+O(L^{4-2\theta}).
$$
因 $|k|\ge2\pi/L$，场项换成零最多付 $C L^{4-\theta}$。在 (4) 选 $c<\theta/8$ 即有 (1) 第一行及其相对误差版本。

## 其余频带需要的三阶界

下面的 $c$ 取上节已固定的数。重新选用另一份很小的 $\theta$，可远小于 $c$。令
$$
 X=\frac1{2\sqrt n}\sum_k\psi_n(k)W_k,\quad
 Y=X/\sqrt V,\qquad Z=L(B-b_H).
$$
取 $1\le n\le L^{1-c/2}$。同[指定频带](../response/band.md#在指定频带保留起点)一样，作空间变场时把 $X$ 在当前均值处中心化。匀场时不改读数。下面给出对任意固定 $j\ge2$ 的估计
$$
    |\kappa_h(Y,\underbrace{Z,\ldots,Z}_{j})|
                     \le C_{\psi,j,\epsilon} L^\epsilon(n/L)^{3/4},
              \qquad 0\le H\le H_+ .                                 \tag{5}
$$
$\epsilon$ 可任意小，$\theta$ 上限只须依赖 $c,\epsilon$，无须依赖 $j$。

先取 $H_-\le H\le H_+$。此时
$$
             Z=-2\sum_{d<L}\sqrt{d/L}\,
                          \frac{X_d-\mu_h X_d}{\sqrt V},
$$
$X_d$ 取[原来的平滑频带](../thermal/packet.md#光滑截断与主要估计)，因为 $W_L$ 乘子只留零频。此处的 $W_L$ 指该文的低频截断，与本文的 $W_k$ 不同。故只要在 $V^{-r/2}\kappa_h(X,X_{d_1},\ldots,X_{d_{r-1}})$，$r\ge3$ 上得同一界即可。说明[有限体量的递推 (5)–(9)](../thermal/passage.md#统一标量估计)在这个起点下的用法。

* 选小的 $\delta\ll c,\epsilon$，取 $\theta\ll\delta$。对允许的场波 $L|q_i|\le C L^\delta$，所有有限次迭代中指定 $X$ 的显式中心微分均为零，因支撑距离至少 $1/(3n)$。指定的频带可以有符号，实倾斜下的矩只用光滑核界、对称及零行和，见[有限图的频带矩 (2)](../thermal/passage.md#真实倾斜与频带的起始界)。特别 $\|Y-\mu_hY\|_{p,h}\le C_{\psi,p}\log(2L)$。对表长至少二的表以 $L^{O_b(\theta)+o(1)}$ 起步，$b$ 是所求场微分数。表长一时只需 $b\ge1$，用同文 (4)。以上 $o(1)$ 可取任意小固定幂。
* 在该文 (7) 取临时指数 $\alpha=0$，无温度微分。加入一枚和两枚单腿分别只付 $L^{1/2+\omega},L^{1+\omega}$，$\omega=O(\delta)+O_b(\theta)+o(1)$。去掉显式微分的其它频带时始终还有指定的 $X$，故不会删掉最后一枚。这就是[指定首枚频带的规则](../thermal/short.md#指定首枚频带)。其余位置有 $d_i\ge L^{1-\delta}$ 时取出该枚，由大块 (8)、(9) 得 $C L^{-1+4\delta+\omega}$。没有大块时，当前均值方向微分中的大块及显式中心项也至多为 $C L^{-1+4\delta+\omega}$，只留表长增加一的和。
* 没有大块时的初值在 $h_+$，所有频带尺度都不超过 $R_+=L^{1-\theta/2}$。[保留起点 (4)](../thermal/short.md#保留起点的大小)以 $R_n=C_* n^{1/(1-\delta')}$、$b=3/4$ 给 $C L^{\epsilon'}(R_n/R_+)^{3/4}$ 的界。这里先取 $\delta'$ 充分小，$\delta<\delta'/2$，允许所需场波和次数，$R_+\ge R_n$。由[有限周期与体量传递](../thermal/motion.md#体量与插值规则)，固定 $\theta$ 后周期比较可付任意负幂，归一化还乘 $(R_+/L)^{3(r-2)/2}\le1$。于是初值至多 $C L^{\epsilon/3}(n/L)^{3/4}$，可预先取 $\epsilon',\delta',\theta$ 足够小。
* 余下的和把下一阶暂定界乘 $C h\sqrt V\sum_{d<L^{1-\delta}}\sqrt d\le C L^{-\delta/2+\theta}$。按[固定盒传递](../thermal/passage.md#单枚频带与均值方向)，每轮将暂定界改善至少 $\delta/4$ 次幂，直至上述起点与大块费用的上界。取有限轮后再固定 $\theta$，使所需的有限个场微分阶数的 $O_b(\theta)$ 及累计损失小于预留量。这里传递的表长至少三，场阶数可含零，所需迭代次数与起始表长无关。这就给出 (5) 在这一段的界。

降到 $0\le H\le H_-$ 时，$Y-\mu_hY$ 的各固定阶矩仍为 $O_{\psi,p}(\log(2L))$。事实上在 $|B-m^2|\le L^{-1+\theta/2}$ 上，$\phi(-\mathrm i H\sqrt B)/\phi(-\mathrm i H_-\sqrt B)$ 至多相差固定倍数，因为 $H_- L^{-1+\theta/2}\to0$。该事件在两种律下的概率都趋于一，补集由[周期磁化偏差证明中的 $b_H$](../thermal/casimir.md#处理方向积分)及整盒矩得到任意负幂。$Y$ 在全空间至多为 $C_\psi\sqrt V$，故可转移中心化矩。记 $K_j(H)$ 为 (5) 左侧的有符号累积量。共同旋转不变性给
$$
            \partial_H K_j=L^{-1} f_H'(b_H) K_{j+1}
                                        +O_{\psi,j,\epsilon}(L^{-2+\epsilon}).
                                                                    \tag{6}
$$
只需添加一枚 $f_H(B)$ 并作上述 Taylor，原来各枚的中心化常量导数无贡献。从 $H_-$ 积分，下一阶上确界乘 $C L^{-\theta}$，余项至多 $C L^{-1+\epsilon}$，故由矩粗界迭代有限次即得 (5)。这里不需将 $\theta$ 随表长再缩小。

## 匹配到无限体积

同一 (6) 对 $j=1$ 也成立，在整个 $0\le H\le H_+$ 上用 (5)，得
$$
    |K_1(H_+)-K_1(0)|\le C_\psi L^{\epsilon+\theta}(n/L)^{3/4}.
$$
用 (2)、(3) 和 $\operatorname{Cov}_h(Y,B)=K_1(H)/L$，把 $Y$ 还原成 $X$，得到
$$
 \left|\frac{\mathscr L_L(X)}V+
            \left.\partial_h\frac{\mu_h X}V\right|_{h_+}\right|
       \le C_\psi\left(\sqrt L L^{\epsilon+\theta}(n/L)^{3/4}
                            + L^{-1/2+3\theta+\epsilon}\right).
$$
微分项可换成无限体积的同一项，代价任意负幂。在[指定频带撤场 (6)](../response/band.md#积到零场)取 $T=R_+$，将无限体积导数传到零，至多再付 $C_\psi\sqrt L L^{\epsilon}(n/L)^{3/4}+C_\psi L^{-1/2+\epsilon}$，先将该式中的截断幂及起点损失取得足够小。乘回 $2\sqrt n$，由 $n/L\le L^{-c/2}$ 并取 $\epsilon,\theta\ll c$ 即得 (1) 第二行。与[同一频带的光滑测试](../response/band.md#积到零场)相同，在两个实偶光滑函数空间上分别应用一致有界原理，可取 $C_\psi=C\|\psi\|_{C^K}$，$K$ 为固定有限整数。
