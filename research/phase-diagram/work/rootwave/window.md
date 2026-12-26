# 不假设有序时的低频下降和小相关体积的限制

研究推导，待复核。三维最近邻单位球面铁磁，任意固定有限 $N\ge2$，$\beta$ 在正紧区间。作用加齐次正场 $hT$。写 $M=M(h)$，$K_h$ 为一根横向分量的二点，$P_h$ 为纵向连通二点。以帽号表示格 Fourier 变换，设
$$
 \begin{aligned}
    S_h(k)&=(N-1)\widehat K_h(k)+\widehat P_h(k),&
    \chi&=\widehat K_h(0)=M/h,\qquad
       \xi^2=\frac{1}{6\chi}\sum_x|x|_2^2 K_h(x),\\
    \delta&=1-hM'/M=-h\partial_h\log\chi,&
       Q&=h M\xi^3.
 \end{aligned}
$$
导数沿实际场取。$\delta\in[0,1]$，$Q$ 沿用[正场相关体积](../../../ising-to-o-n/work/continuity/response-volume.md)。以下证明用齐次实场的周期极限。[D’Ambrosio 推论 1.4–1.5](https://hexagonmath.org/pdf/2612.05780v2#page=2)覆盖固定正场及任意有限 $N\ge2$ 的协方差及衰减估计，允许在复右半平面紧集内取极限。下述场趋零的量级另由同一场射线的非负谱比较得到。

## 结论

令 $a=1$ 于 $N\ge3$，$a=2$ 于 $N=2$。有只依赖 $N$ 的常数 $c,C>0$ 使
$$
 \boxed{\qquad
      \frac h\chi(-\partial_h S_h(k))
         \ \ge\ c\delta^a-C\min(1,\xi^2 |k|^2).
       \qquad}                                                      \tag{1}
$$
更具体地，左边与其零频值的差的绝对值至多为右边的误差。$\delta$ 离零时所有 $|k|\le c'/\xi$ 的频率都有同一阶严格下降。这给[有序紧区间的谱导数](../response/band.md)之外的一个结论，允许沿温度和场同时逼近相界，不给固定场尺度外的非零频率指定符号。

若 $\beta\in\mathcal D_N$，在任一固定 $0<\gamma<6/11$ 下，区间 $[h,h^\gamma]$ 中 $\delta(t)\ge c_\gamma$ 的场强按 $dt/t$ 至少占固定比例，常数在此类逆温度上一致。尤其有下界
$$
      \int_h^{h^\gamma}\!\!\int_{|k|\le c'_\gamma/\xi(t)}
               [-\partial_t S_t(k)]_+\,\xi(t)^3 \frac{d^3 k}{(2\pi)^3}
                                \frac{dt}{\chi(t)}
               \ \ge\ c''_\gamma\log(1/h)                           \tag{2}
$$
对充分小的 $h$ 成立。另一方面对任一温度，
$$
       \boxed{\qquad
          0\le 1-\frac{\chi(2h)}{\chi(h)}
                   \le C\delta(h)\le C' Q(h)^{2/5}
                          \qquad(0<h\le1).
       \qquad}                                                      \tag{3}
$$
这把[小体积估计 (7)](../../../ising-to-o-n/work/continuity/density-energy.md#三一个不需要上界的小体积估计)的 $N\ge3$ 指数从 $2/9$ 提到 $2/5$，同时给单点导数。这里没有证明 $Q$ 的一致上界。

## 零频的大小

先在有限周期图计算。由[单点荷谱](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md)或实偶配分的 Lee–Yang 乘积，有
$$
       \chi(h)=\int\frac{d\mu(s)}{s+h^2}
$$
其中 $\mu$ 是正测度。以 $(s+h^2)^{-1}d\mu(s)/\chi(h)$ 作概率，记 $v=h^2/(s+h^2)$、$w=1-v$。直接微分得
$$
        \delta=2\mathbb E v,\qquad
   -h\partial_h S_h(0)/\chi=2(N-2)\mathbb E v+8\mathbb E(vw).
$$
因此 $N\ge3$ 即得所需主项，且 $\chi(2h)/\chi(h)=\mathbb E(1+3v)^{-1}$ 给 (3) 的第一步。

在 $N=2$ 需要防止所见的 $\mathbb E v$ 全部来自极小的根。对 $0<u\le1$，由 $M'(\sqrt u h)\ge0$，
$$
                 \mathbb E\frac{w-u v}{(w+u v)^2}\ge0.
$$
在 $w\le u/4$ 上被积量至多 $-c/u$。其余区域的上界为 $1/w=1+v/w\le1+16vw/u^2$。因此
$$
 \Pr(w\le u/4)\le C\big(u+\mathbb E(vw)/u\big),\qquad
 \mathbb E(v\mathbf1_{\{w>u/4\}})\le 4\mathbb E(vw)/u .
$$
取 $u=\sqrt{\mathbb E(vw)}$ 即有 $\mathbb E(vw)\ge c(\mathbb E v)^2$。这没有对多点场假定磁化凹性。

## 从零频到场决定的格频

令 $t=h^2$，$F(t)=\chi-\widehat K_h(k)$，$D(t)=S_h(0)-S_h(k)$。在有限周期格频分别取余弦、正弦表并合并，按[纵横联合谱 (2)](../../../ising-to-o-n/work/infrared/sharpness/ray-spectrum.md#结论)及[迹角能量](../../../ising-to-o-n/work/infrared/sharpness/ray-trace.md#单个谱值的计算)，可取正测度 $\omega$ 与 $0\le b(s)\le1$ 使
$$
       F(t)=\int\frac{d\omega(s)}{(t+s)^2},\qquad
       D(t)=\int\left[\frac{N}{(t+s)^2}
                    -\frac{12b(s)st}{(t+s)^4}\right]d\omega(s).
$$
特别是对任意非负整数 $j$，$|(h\partial_h)^j D(h^2)|\le C_{j,N}F(h^2)$。这一步在 $N=2,3$ 也不用迹角能量本身的完全单调性。固定正场传至体极限，按指数尾及局部一致解析性可取连续频率并交换导数。由 $K_h\ge0$、立方对称性，
$$
       F(t)=\sum_x(1-\cos(k\cdot x))K_h(x)
                                  \le\chi\min(2,\xi^2|k|^2).
$$
代回即得 (1)。

若周期磁化率发散，[任意分量数的弱场下界](../disorder/average.md)给 $\chi(h)\ge c h^{-6/11}$，而 $\chi(h^\gamma)\le h^{-\gamma}$。相减两端对数，
$$
         \int_h^{h^\gamma}\!\!\delta(t)\frac{dt}t
                \ge (6/11-\gamma)\log(1/h)-C .
$$
由 $\delta\le1$ 即有正比例。又在所用逆温度及 $h\le1$，$\xi$ 一致离开零。事实上若 $\chi\ge2$，用 $K_h(0)\le1$ 即可，$\chi\le2$ 时最近邻横向二点有一致正下界。后者可给定横向绝对值及其余分量，横向符号图保留单键下界，两端绝对值同时至少 $1/2$ 的概率由有界局部密度一致下界。故可取 $c'_\gamma$ 使球总在第一 Brillouin 区内。用 (1) 在所得的场强集合上积分得 (2)。

## 同号两腿限制小体积

令 $\zeta_i=T_i+\mathrm iY_i$，$Y$ 为一根横轴。对所有位移，
$$
    0\le K_h(x)-P_h(x)=M^2-\mu_h(\zeta_0\zeta_x)
                   \le \min(M^2,\,2K_h(x)).
$$
第一项和末项中对 $K_h$ 的比较由[实场协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)。同号二腿期望非负，只须给定该平面外分量，条件角图的普通边与实场都有非负 Fourier 系数，插入两枚同号腿后仍然如此。在 $|x|\le R$ 内用 $M^2$，其外用 $2K_h(x)$，得到任意 $R\ge1$ 下
$$
          \delta=\frac{\sum_x(K_h-P_h)(x)}{\chi}
                        \le C\big(h M R^3+\xi^2/R^2\big).
$$
$Q\le1$ 时取 $R=\max(1,\xi Q^{-1/5})$，用 $\xi$ 一致离零得 (3)。$Q>1$ 时由 $\delta\le1$ 即可。常数在任一正紧温区间上一致。

在原格上还有按频率的另一种读法。令 $D_0(k)=\widehat K_h(k)-\widehat P_h(k)$。由[负对数 Hessian 的二阶谱](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#结论)，$D_0\ge0$ 且
$$
         |h\partial_h D_0(k)|\le 2D_0(k),\qquad
         \int |h\partial_h D_0(k)|\frac{d^3k}{(2\pi)^3}
                    \le2\big(M^2-\mu_h\zeta_0^2\big)\le2M^2.
$$
确实 $D_0$ 为 $t$ 乘以二阶 Stieltjes 函数，正核逐项满足所写界。于是要从 (2) 推到最近邻真实响应，纵横之差有同场的总量约束。对横向谱本身，仍缺仅靠低频的正贡献控制其余频带的反向界。
