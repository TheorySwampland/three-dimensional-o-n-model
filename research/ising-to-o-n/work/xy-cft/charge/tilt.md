# 倾斜柱的全带磁窗与慢谱

采用[单侧磁窗界](band.md)的临界假设和 $\omega,\theta,p$，写 $\alpha=2-\omega$，故 $\theta=1-1/\alpha$。取[标准柱](soft.md)原自由横截面，令 $R$ 为曲率纪录，$T=\mathcal T_R\ge1$。$K$ 是未归一化的层转移，$Q$ 是整体旋转荷，$X=\sum_{x\in B_R}\cos\theta_x$。考虑
$$
   A_{v,h}=e^{hX/2}e^{vQ}K e^{hX/2},\quad
   \lambda_{v,h}=\|A_{v,h}\|,\quad P_{v,h}=A_{v,h}/\lambda_{v,h},
   \quad H_{v,h}=-\log P_{v,h}.
$$
此处 $h\ge0$，$v$ 为实化学势。记
$$
 W(v,h)=\log(\lambda_{v,h}/\lambda_{0,0}),\qquad
              t=h R^3 a_R,\qquad U=T+t^\alpha .
$$

## 结论

对每个固定 $b>0$，在 $|v|\le b/R$ 上有
$$
 \boxed{\begin{aligned}
    0\le R W(v,h)&\le C_b U,\\
    |M_f/a_R|^p+|Q|&\le C_b(U+R H_{v,h}),\\
    \|M_f^k\Pi_{v,h}(E)\|&\le [C_b a_R(k+R E+U)^\theta]^k.
 \end{aligned}}                                                       \tag{1}
$$
$M_f$ 是[单层磁窗](band.md#单侧投影和形式上界)，允许将边长换为 $8R+1$，$k$ 为正整数。第二式是二次型比较，第三式为全部能量不超过 $E$ 的输入，输出不限。对比[倾斜磁插入](../../large-charge/drift.md)，该式在平均磁窗的平方上保留 $T^{2\theta}$ 且 $2\theta<1$，场上限以原自由柱增压确定。

定义
$$
             H_* =\frac{T^{1/\alpha}}{R^3 a_R}.
$$
若有无界纪录，对于每一个 $0<h\le H_*/2$，在同一个横截面上有一个平均荷区间 $I=[c_1 T,2c_1 T]$。对 $j\in I$ 用 $\partial_v W(v(j),h)=j$ 选择实偏移，则 $a/R\le v(j)\le b/R$，且对完整第二能级隙 $m(v,h)$ 有
$$
   \boxed{\qquad
      \frac1{|I|}\int_I (R m(v(j),h))^2\,dj
                 \le C t T^{\theta-1}.
      \qquad}                                                         \tag{2}
$$
特别地，取 $h=1/(R^3 a_R)$，则在至少一半长度上 $R m\le C T^{-(1-\theta)/2}$，指数严格大于 $1/4$。这个场强只用零场二点定义。式 (2) 允许 $t=T^\gamma$，任意 $0\le\gamma<1-\theta$ 时仍有消失的能隙上界。

## 统一增压与带内矩

无场由[原截面联合压强比较](../../large-charge/mean.md#在同一个截面跨越一段荷)得 $R W(2v,0)\le C_b T$。无偏移用[全柱增压](band.md#高荷与有限横截面强度)，得 $R W(0,2h)\le C t^\alpha$。联合凸性给 (1) 首式的上界，非负性由 Fourier 正项展开保留无场中性态。

以下的逐元不等式均在整层 Fourier 基中使用。令 $F=\operatorname{Re}M_f/a_R$，置 $F_+=\sum_x |f_x|\cos\theta_x/a_R$。先给出无偏移比较，任意 $h'\ge0$，$s\ge0$，
$$
 \|A_{0,h'}^R e^{s F_+} A_{0,h'}^R\|
        \le\lambda_{0,0}^{2R}
               \exp\left(C[(h' R^3 a_R)^\alpha+s^\alpha]\right).
                                                                       \tag{3}
$$
按[重复磁窗](band.md#从平稳态到算子)的证明，取括号内正算子的 $n$ 次幂夹于无场正首向量之间，除以 $\lambda_{0,0}^{2Rn}$。所得为无场平稳柱中 $2Rn$ 步的带场积分，普通各层有 $h'$，首末层取半，另有 $n$ 张等距平面带 $s F_+$。用 Cauchy 将两类场分别加倍。第一项取 $n$ 次根的极限只用 $R W(0,2h')$，第二项是叠面增压。核严格正，故由正首向量重叠得到 (3)。

在所有 $h,v$ 下，对任意固定实数 $d$ 有
$$
     0\le e^{d Q} A_{v,h}^R
          \le A_{v+d/R,e^{|d|}h}^R
                  \qquad\text{逐元}.
$$
这正是[净荷的回程分摊](../../large-charge/drift.md#把端点净荷平摊回时间边)。由增压估计
$$
                     \|e^{d Q}P_{v,h}^R\|\le e^{C_{b,d} U}.            \tag{4}
$$
对夹着一张平面磁窗的积分，将所有偏移移向同一端。每穿过一次插入，正负两荷系数最多放大 $e^{2b}$，每个 $K$ 与 $Q$ 对易。因此
$$
   |A_{v,h}^R e^{sF} A_{v,h}^R|_{\rm entry}
       \le e^{2RvQ} A_{0,h'}^R e^{s'F_+} A_{0,h'}^R,
    \quad h'=e^{2b}h,\quad s'=e^{2b}|s| .                            \tag{5}
$$
左边对复权的 Fourier 系数逐项取模，用最右端给出的两个非负源支配。整个证明也适用于 $F$ 取虚部分量。由 (4) 在最左端再放 $P_{v,h}^R$，算子范数代价至多 $e^{C_b U}$。准确地，逐元先放 $P_{v,h}^R$ 再应用 (5)，所得乘积中的 $P_{v,h}^R e^{2RvQ}$ 是 (4) 所控算子的伴随。用 (3)，并在最右端也放一个范数一的 $P_{v,h}^R$，得
$$
       \| P_{v,h}^{2R} e^{s F} P_{v,h}^{2R}\|
                 \le\exp(C_b[U+|s|^\alpha]).
$$
如[无偏移时的尾积分](band.md#从平稳态到算子)，对一个足够小的 $c>0$，
$$
   P_{v,h}^{2R} e^{c |M_f/a_R|^p} P_{v,h}^{2R}
                          \le e^{C_b U} I .
$$
对数单调性及能带截断给出 (1) 的磁窗部分。对 $|Q|$，在 (4) 分别取 $d=\pm1$ 并使用 $e^{2|Q|}\le e^{2Q}+e^{-2Q}$，再取算子对数即得。若 $h=0$ 时首值有简并，上述正核取根只用于 (3) 的无偏移情况，仍然适用。

## 平均荷与能隙

按[原截面平均荷取谱](../../large-charge/mean.md)，先取 $a$ 使 $W(a/R,0)\ge c T/R$，这是[线性荷能量带](../../lee/spectrum.md)的结果。$D(v)=W(v,h)-W(0,h)$ 随 $h$ 不减且 $D(2v)\ge4 D(v)$。由 (1) 首式，$h\le H_*/2$ 时 $W(2a/R,h)\le C_a T/R$，故 $\partial_v W(a/R,h)\le C'_a T$。取 $c_1>C'_a$，再以固定次倍增取 $b=2^l a$ 使 $\partial_v W(b/R,h)>2c_1 T$。严格凸性给出 $v(j)$。

取首态 $w$。微分首值有 $\partial_h W(v,h)=\langle w,Xw\rangle$，故由 (1)
$$
           0\le h\partial_h W(v,h)\le C t T^\theta/R .
$$
对这一式也可用联合凸性及 $W(0,H_*)\le C T/R$ 直接得到。由[净荷的精确 Ward 谱矩](../../large-charge/speed.md#精确谱矩)
$$
        m(v,h)^2\partial_v^2 W(v,h)\le h\partial_h W(v,h).
$$
乘 $v'(j)$ 并积分即可得 (2)。这只是慢谱必须出现的结论，尚未排除同一截面存在这些次能级。
