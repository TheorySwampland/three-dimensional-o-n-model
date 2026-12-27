# 三球排除三以下的整球稀有低态

**研究推导，待复核。** 采用[真球面内外权](sphere.md)的三维临界自由 XY 伸缩不动场族。取 $L<3$，则
$$
 \boxed{\quad
      \lim_{\epsilon\downarrow0}
        \sup_{P,\,v,\,A:\,\mu_P(A)\le\epsilon}
                     \int_A |v|^2\,d\mu_P=0,\qquad
                  v\in\mathbf1_{[0,L]}(D_P),\quad\|v\|_2=1 .
 \quad}                                                            \tag{1}
$$
$A$ 可使用整张球面磁记录。$\mu_P$ 为其真边缘。此处写 $v\in\mathbf1_{[0,L]}(D_P)$ 表示属于像空间。论证不要求预先有共同的低能制备，也不把整球事件当作某一只严格局部双锥内的效果。与[小片稀有事件](../copy/effect.md)的范围有区别。

## 同时截取振幅和权比

令 $b=256$，$K=b^{-D}$。反设存在一列不动场、趋于稀有的事件 $A$ 及相应单位向量 $v$ 使 $\int_A |v|^2\ge c_0>0$。记 $f=|v|\mathbf1_A$。因 $K$ 是正核且半正定，
$$
       \langle f,K f\rangle
           \ge\langle \mathbf1_A v,K\,\mathbf1_A v\rangle
           \ge b^{-L} c_0^2 .
$$
仅此式还不能保证从 $f$ 中截出能量**严格低于三**的指标。为此可从一开始取 $K=b^{-mD}$，$m$ 是稍后选定的大整数。这种核也满足[两权上盖 (2)](sphere.md#真球面上的同一对内外删边权)，用两球半径 $b^{-m}$ 和一，常数与 $m$ 无关，权仍为同一对 $u,v_{\rm w}$，用下标区别于单位向量。确实该文的对数平均可同时取所有这些半径。

写 $h=b^{-mL}c_0^2$。将 $f$ 分为 $f_i=f\mathbf1_{\{2^i\le f<2^{i+1}\}}$。若 $i<j$，由 $K1=1$，
$$
             0\le\langle f_i,K f_j\rangle
                              \le 2^{1+i-j}\|f_j\|_2^2 .
$$
于是 $|i-j|>N$ 的总和至多 $C 2^{-N}$。其余由半正定 Cauchy 给至多
$(2N+1)\sum_i\langle f_i,K f_i\rangle$。取 $N=O(1+\log(1/h))$ 使远项至多 $h/2$，得到某层的指标 $E\subset A$ 满足
$$
      g=\mathbf1_E/\sqrt{\mu(E)},\qquad
      \langle g,K g\rangle\ge c h/(1+\log(1/h)).
$$
因为 $f_i$ 与该层指标乘 $2^i$ 点态相差至多二倍。可先有限截断再放开。

再按比值 $w=(u/v_{\rm w})^{1/2}$ 所在的 $[2^i,2^{i+1})$ 分割 $g=\sum_i g_i$。设 $a_i=\int g_i\sqrt{u v_{\rm w}}\,d\mu$，则 $\sum_i a_i\le C$，由[同点乘积界 (1)](sphere.md)和 Cauchy。$K$ 对称且有两个方向的核上盖，所以
$$
               0\le\langle g_i,K g_j\rangle
                       \le C 2^{-|i-j|} a_i a_j .
$$
再次取 $N=O(1+\log(1/h))$，远项小于上一下界的一半，近项仍用半正定 Cauchy。故可将 $E$ 换成更小的一个非空概率层，并重新记 $p=\mu(E),\ g=\mathbf1_E/\sqrt p$，使
$$
 \begin{aligned}
          \langle g,b^{-mD}g\rangle
                &\ge c\,b^{-mL}(1+m)^{-2},\\
          U(E)V(E)&\le C p,\qquad
             U(E)=\int_E u\,d\mu,\quad V(E)=\int_E v_{\rm w}\,d\mu .
 \end{aligned}                                                      \tag{2}
$$
第一行常数可依赖原 $c_0$ 和 $L$。第二行只因 $w$ 在该层变化至多二倍，故乘积至多是 $2(\int_E\sqrt{uv_{\rm w}})^2\le C p$。此外 $p\to0$，因而 $U(E)\to0$ 一致。没有使用 $V$ 的反向一致可积性。

## 保留一个严格低于三的能量

固定 $L<L'<3$，将 $m$ 取充分大使 (2) 第一行右端大于 $2b^{-mL'}$。从此 $m$ 固定。则 $g$ 在 $[0,L']$ 的谱质量有统一正下界。取子列使各份 $g$ 的谱测度在 $[0,\infty]$ 上弱收敛。按[原格外幂给出的统一谱带计数](../stress/volume.md#格点外幂直接控制径向能级数)，极限在每个有界带至多有一致有限个原子，且没有连续部分。故存在最低有质量能量 $d_0\le L'$、质量 $a_0>0$。设 $s\le1/256$ 为任意固定二幂，则沿此列
$$
 \begin{aligned}
    \liminf \langle g,s^D g\rangle &\ge a_0 s^{d_0},\\
    \limsup \|(4s)^D g\|_2&\le(4s)^{d_0}.
 \end{aligned}                                                      \tag{3}
$$
无穷远处的质量不贡献。两个极限先固定 $s$，无需任何场族的谱隙假设。

在半径一的母球内取半径 $s$、中心 $z$ 的小球。用同一个标准化 $E$ 作两球事件 $E_1,E_{s,z}$。有
$$
     \left|p^{-1}\Pr(E_1,E_{s,z})
                  -\langle g,s^D g\rangle\right|
                        \le C |z|\|(4s)^Dg\|_2
                                   \qquad(|z|\le1/32).               \tag{4}
$$
确实球内态平移及缩小后放入母球，记从半径 $u$ 小球嵌入的算子为 $J_{z,u}$，使用自身磁单位。由[球面径向等距](../../ising-iii/germ.md#正交投影与径向-hilbert-空间)，在这里也可直接将磁读数作相似变换再投到母球球面，故 $J_{z,u}$ 为收缩。左边第一项正是
$\langle g,J_{z,1/4}(4s)^D g\rangle$。而 $J_{z,1/4}$ 关于 $z$ 有统一算子 Lipschitz 界。先在有限能态上对中心求导，按[带缓冲的平移](../stress/radial.md#两个任意径向态的分离配对)，结果为
$2 J_{z,1/2} P_i (1/2)^D$。这里 $P_i$ 为径向升算子。由 $P_i^*=K_i$、$[K_i,P_i]=2D$，在能量 $a$ 上其范数平方至多 $2a$ 加在 $a-1$ 上的范数平方，故 $\|P_i (1/2)^D\|$ 有绝对上界。稠密延拓即证 (4)。

取足够小但固定的 $\delta>0$，结合 (3)、(4)，对每个 $s$ 和所有 $|z|\le\delta$，在充分晚的场上有
$$
                         \Pr(E_1,E_{s,z})\ge c p\,s^{d_0}.         \tag{5}
$$
$c,\delta$ 不依赖 $s$。可能需缩小 $\delta$ 至 $1/32$。

## 同时出现两只子球的费用

在 $|z|\le\delta$ 中取 $N\ge c_\delta s^{-3}$ 个有理中心，最大范数间距至少 $32s$。将相应小球事件记为 $E_j'$。对不同的 $i,j$，按[三球上盖 (2)](sphere.md#真球面上的同一对内外删边权)和 (2)，
$$
             \Pr(E_1,E_i',E_j')
                    \le C U(E)^2 V(E)\le C p U(E)=o(p).
$$
这是在每个固定 $s$ 上的结论。将事件 $E_1\cap E_j'$ 作两项容斥，
$$
                 p\ge\sum_j\Pr(E_1,E_j')
                        -\sum_{i<j}\Pr(E_1,E_i',E_j')
                     \ge c N p\,s^{d_0}-o_s(p).
$$
先取场列极限，得 $1\ge c c_\delta s^{d_0-3}$。再选 $s$ 足够小即矛盾。这证明 (1)。只用体积打包时，$d_0=3$ 不能由最后一步排除。
