# 在收缩的盒上加强首达检测

用[稀疏探针](patchprobe.md)中的三维临界 XY、全格正场量 $H=(hM)^{-1/3}$、$v=1/(mH)$、$\chi=M/h$。$G$ 为全格自由零场点积，$X_r=\sum_{|x|_\infty\le r}G(x)$。令 $E$ 为正场吸收路径首达第 $t$ 层的事件，$i$ 为首达点，$p$ 为尚未削弱该点时的径向参数。$G_p$ 取同一削弱图零场点积，置
$$
 Z_r(p,i)=\frac M{m_{p,h}(i)}\frac1{X_r}
        \sum_{|y-i|_\infty\le r}p_y G_p(i,y).
$$
对固定场和半径，$\mathbb E_*$ 表示先固定 $t$ 取有限自由盒穷竭上极限，再送 $t\to\infty$ 取上极限的条件均值，条件为 $E$。

## 结论

若 $Q=hM\xi^3$ 一致有界，$h$ 充分小，$v$ 充分大，则对全部整数 $1\le r\le H$，$x=r/H$，
$$
 \boxed{\quad \mathbb E_* Z_r(p,i)\le C\left[
    \frac{x\chi}{v X_r}+v^{-1/4}x^{21/8}(\chi/X_r)^{7/8}
                             \right]
        \le C\left[\frac1{vx}+v^{-1/4}x^{7/8}\right].\quad}           \tag{1}
$$
这里 $Z_r$ 是相对同尺度全格磁化率的比值。特别地取 $r=\lfloor H v^{-2/5}\rfloor$，有
$$
 \mathbb E_*Z_r\le Cv^{-3/5},\qquad
 \boxed{\qquad X_r^+/X_r\le C v^{-14/15} .\qquad}                      \tag{2}
$$
$X_r^+$ 是自由半空间 $\{y_1\ge0\}$ 中边界原点到半径 $r$ 盒的零场点积和。第二项已经不含路径读数。估计 (1) 在 $x\asymp1$ 时与稀疏探针同阶。在 $x\to0$ 时，直接用那个估计再除以 $X_r/\chi$ 反而会损失因子，此处第二项还随 $x$ 下降。

## 小盒内补比原场强的探针

设 $D=i+[-r,r]^3$，取与有限盒的交。令 $s\ge r$ 为整数，$S=\{|y_1-t|\le2s\}$ 与有限盒取交。对任意到达状态，写 $m_i=m_{p,h}(i)$，$\pi$ 为终点条件律，$F_s(h)$ 是未削弱全格只在半径 $s$ 盒外加场时的中心磁化。先撤去 $S$ 上的场，剩余图的均值和纵向截断核记为 $m^0,C^0$。如[撤场比较](localprobe.md)，$m^0(i)\ge (1-\pi(S))m_i$ 且 $m^0(y)\le F_s(h)$ 对 $y\in D$ 成立。

置 $a=(r^3 X_r)^{-1/2}$，$B=a/h$。考虑补场 $U=a\sum_{y\in D}p_y\cos\theta_y$。直接在原场之上再加 $U$ 只会增大补场后的磁化，而由纵向截断核不超过横向核、横向核随场下降，原场上的增量至多为 $B\pi(D)m_i$。于是按[逐系数正性](patchprobe.md)，
$$
 a\sum_{y\in D}p_y C^0(i,y)
 \le \operatorname{Cov}_0(\cos\theta_i,e^U)
 \le \langle e^U\rangle_0\,m_i\,[\pi(S)+B\pi(D)].                        \tag{3}
$$
这里没有要求 $a\le h$。补场配分的代价满足
$$
 \log\langle e^U\rangle_0\le C r^3(aM+a^2 X_{2r}).
$$
事实上补场前每点磁化至多 $M$，补场过程的纵向截断核不超过 $G/2$。由[临界两尺度比较](../infrared/scale.md)和[状态方程](../lee/volume.md)的[插值](armgain.md)，
$$
 \chi\asymp X_{\lfloor H\rfloor},\qquad
 c x^2\le X_r/\chi\le C ,\qquad X_{2r}\le C X_r .
$$
故 $r^3 a M=x^{3/2}(\chi/X_r)^{1/2}\le C$，配分代价一致有界。

用 $G_p(i,y)\le 2C^0(i,y)+2m_i F_s(h)$ 和 (3)，得到
$$
 \frac{X_r}{\chi}Z_r\le
 C\big[\pi(D)+B^{-1}\pi(S)+x^3 F_s(h)/M\big].                         \tag{4}
$$
首达后的 $D$ 虽是随机盒，仍在确定性层带 $|y_1-t|\le r$ 内。由[远层尾比](detector.md)，$m(2s+1)\le1$ 时有 $\mathbb E_*\pi(D)\le Cmr$ 和 $\mathbb E_*\pi(S)\le Cms$。由[撤场后的远端估计](localprobe.md)，$F_s(h)/M\le C(H/s)^{1/3}$，对小于 $H$ 的半径直接用一。

## 选尺度

写 $B=x^{-3/2}(\chi/X_r)^{1/2}$，故 $c\le B\le C x^{-5/2}$。置
$$
 y=(v B x^3)^{3/4},\qquad s=\max(r,\lceil Hy\rceil).
$$
这里 $s/H\le 2x+y$，故估计 $ms/B$ 时多出的 $2x/(vB)$ 可并入 $C x/v$。因 $y\le C v^{3/4}$，$v$ 充分大时 $m(2s+1)\le1$。由 (4)，
$$
 \frac{X_r}{\chi}\mathbb E_* Z_r
 \le C\left[\frac{x}{v}+\frac{y}{vB}+x^3 y^{-1/3}\right]
 \le C\left[\frac{x}{v}+2v^{-1/4}x^{9/4}B^{-1/4}\right].
$$
代回 $B$ 并用 $X_r/\chi\ge c x^2$ 即得 (1)。

由[吸收上界](fieldenvelope.md)和红外比较，$1/m\le C\chi\le C H^2$，故 $H v^{-2/5}\to\infty$，取整无碍。将 $x\asymp v^{-2/5}$ 代入 (1)，得到 (2) 第一式。再取很小的固定 $c_0>0$，$l=\lfloor c_0/m\rfloor$。由同一尾比，首达时 $\pi(\{|y_1-t|\le l\})\le1/2$ 的条件概率至少为 $3/4$，只须 $t$ 足够大、再取自由盒足够大。在此事件撤去这条层带内的全部场，根磁化至少保留一半，因此
$$
              m_i\le 2 F_l(h)\le C M v^{-1/3}.
$$
与 $Z_r\le C v^{-3/5}$ 的事件取交仍可保留正条件概率。首达点的整个前方未削弱，故对任意固定 $L>r$，只要首达点离外边界超过 $L$，就有
$$
 X_{r,L}^+\le \sum_{y\in D} p_yG_p(i,y)\le C v^{-14/15}X_r ,
$$
其中 $X_{r,L}^+$ 是在自由半空间截到半径 $L$ 后的相同点积和。距离要求由固定场和 $t$ 时的步数几何尾实现。送 $L\to\infty$，即得 (2)。

在真实自由柱的刚度无界时，由[长度归约](length.md)，在上述 $Q$ 假设下必有 $v\to\infty$ 的纪录场列。这里仍允许自由面相对全格的磁化率随半径下降，不能单凭 (2) 反驳那一列。
