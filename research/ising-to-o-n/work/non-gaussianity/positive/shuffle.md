# 多份对称张量的重排与高矩

**研究推导，待复核。** 若把槽均分为两组时一张对称表的算子范数小，可用独立样本的内积估计这张表在单个样本上的高矩。内积的矩只须在一批保留样本上有次高斯增长。关键是在许多份张量的重排中，一份张量将近一半以上的槽落到少数几个目标上的情形有额外的小概率。

## 对称幂

设 $0<\delta<1/20$，$T$ 是有限维实 Hilbert 空间 $V$ 上的 $r$ 阶对称张量，$\|T\|_{\rm HS}\le1$。记 $D=\dim V$，把前 $j$ 槽和其余槽分成两个空间时的算子范数记为 $\|T\|_{j\mid r-j}$。假设
$$
           \|T\|_{j\mid r-j}\le t\le1
                \qquad (|j-r/2|\le\delta r).
$$
以 $\operatorname{Sym}$ 表对全部槽平均重排。存在 $c_\delta>0$，对 $r\ge C_\delta$ 和任意正整数 $p$，
$$
    \boxed{\quad
         \|\operatorname{Sym}(T^{\otimes p})\|_{\rm HS}^{1/p}
           \le C_\delta^r
                \big(t^{c_\delta}+p^{-(1/4+\delta/8)r}\big).
          \quad}                                                    \tag{1}
$$
这里没有使用维数 $D$。单独给出均分算子界时可用
$$
     \|T\|_{j\mid r-j}
         \le D^{|j-k|/2}\|T\|_{k\mid r-k}.
                                                                    \tag{2}
$$
只须将一份单位向量沿两种分法相差的 $|j-k|$ 个槽用正交基展开，对至多 $D^{|j-k|}$ 个系数向量的范数用 Cauchy。

### 重排与分组

(1) 左侧开 $1/p$ 次方以前的平方是 $T^{\otimes p}$ 与它的均匀随机重排的内积的平均。把这张配对看成一个二分多重图，左、右各 $p$ 个顶点，每个顶点有 $r$ 个槽，配对由 $pr$ 个左槽到 $pr$ 个右槽的均匀随机双射给出。

先固定配对。对任一左点，把它落在各右点的槽数除以 $r$，得一组和为一的权重。超过 $\delta^2/100$ 的权重称为大权重，数目至多 $h=\lceil 100/\delta^2\rceil$。若它们的和超过 $1/2+\delta/2$ 则称该左点例外。记例外左点数为 $k$。

现在把右点分成两组。先从 $[0,1]$ 均匀抽一个公共参数 $\theta$，给定 $\theta$ 后各右点独立以概率 $\theta$ 分入第一组。对任一非例外左点，设其余小权重的总量为 $b\ge1/2-\delta/2$。有一段长至少 $c\delta$ 的 $\theta$，满足
$$
                  |\theta b-1/2|\le 3\delta/4,\qquad
                         1-\theta\ge\delta/16.
$$
例如在 $1/(2b)$ 和 $1-\delta/16$ 的较小值左边取宽 $\delta/16$ 的一段。大权重全部落在第二组的概率至少为 $(\delta/16)^h$。小权重落在第一组的总量方差至多 $\delta^2/100$，与前一事件条件独立。故该左点至少有一个只依赖 $\delta$ 的正概率满足分入第一组的比例与 $1/2$ 相差至多 $\delta$。

从而存在一种分组，使至少 $2c_\delta(p-k)$ 个左点达到所需比例。按这个分组展开全部向量，右边是两组单位球内向量的张量积，左边是各左点相应展开的矩阵张量积再重排。每个符合比例的左点付 $t$，其余左点付 Hilbert–Schmidt 范数即可。故该配对给出的内积绝对值至多为 $t^{2c_\delta(p-k)}$。

### 例外概率

指定 $k$ 个左点均例外。每个左点可以选出不超过 $h$ 个右点，使送到这些右点的槽至少有 $(1/2+\delta/2)r$ 枚。先枚举右点及这些槽，总选择数至多 $(C_\delta p^h 2^r)^k$。若指定槽合计为 $m$，则所有要求都满足的概率至多为
$$
                 \frac{(hr)^m}{(pr)(pr-1)\cdots(pr-m+1)}
                                  \le (e h/p)^m .
$$
最后一步由前 $m$ 个因子的几何平均至少是 $(pr)!^{1/(pr)}\ge pr/e$。用 $m\ge(1/2+\delta/2)kr$ 以及 $r\ge 4h/\delta$，该概率连同枚举费用至多为
$$
                      \big(C_\delta^r p^{-(1/2+\delta/4)r}\big)^k .
$$
$p\le e h$ 时可直接放大常数。按左点的选择再付 $\binom pk$，乘上分组上界后对 $k$ 求和，开 $1/(2p)$ 次方即得 (1)。

## 从交叠到方向矩

设 $\mu_g$ 为 $V$ 上的一个质量至多一的正测度，$X,X'$ 代表它的两份独立坐标。对偶数 $p$ 有
$$
 \begin{aligned}
  \|\langle T,X^{\otimes r}\rangle\|_{p,\mu_g}
    &\le \|\operatorname{Sym}(T^{\otimes p})\|_{\rm HS}^{1/p}
                \|X\cdot X'\|_{pr,\mu_g^{\otimes2}}^{r/2}.
 \end{aligned}                                                      \tag{3}
$$
确实取 $p$ 份乘积以后，$X^{\otimes pr}$ 对称。与 $\int X^{\otimes pr}d\mu_g$ 作 Cauchy，再把后者的范数平方写作内积的 $pr$ 次矩即可。特别若
$$
            \|X\cdot X'\|_{pr,\mu_g^{\otimes2}}
                         \le B^2\sqrt{pr},
$$
则对 (1) 中的 $T$ 有
$$
   \|\langle T,X^{\otimes r}\rangle\|_{p,\mu_g}
       \le (C_\delta B)^r r^{r/4}
            \left(p^{r/4} t^{c_\delta}+p^{-\delta r/8}\right).
                                                                    \tag{4}
$$
这里 $p$ 可比 $r$ 大。$(1/4+\delta/8)$ 中超过 $1/4$ 的部分正用于抵消交叠的次高斯增长后仍有收益。

## 平分算子很小的 Appell 方向

设 $X$ 在 $\mathbb R^D$ 上有中心化的概率律 $\mu$，$K_j$ 为其累积量，置
$$
      \mathcal A_L(X)=
        \left.\nabla_z^{\otimes L}
         \frac{\exp(z\cdot X)}{\mathbb E_\mu\exp(z\cdot X)}
                                        \right|_{z=0}.
$$
这里只取形式级数。给定 $A\ge1,d>0$，有 $d'>0$。取 $\epsilon>0$ 足够小，再取 $0<\epsilon_1\le\epsilon$ 及 $0<\kappa<\epsilon_1/10$。令 $n$ 充分大，$D\le n^A$，$C_{A,d}\le L\le n^\kappa$，$L$ 偶。假设
$$
 \begin{aligned}
     &\||X|\|_{4L,\mu}\le n^A,\qquad
           0\le\mu_g\le\mu,\qquad 1-\mu_g(1)\le e^{-n^{\epsilon_1}},\\
     &\|X\cdot X'\|_{s,\mu_g^{\otimes2}}\le n^\epsilon\sqrt{s}
                                      \quad(s\ge2),\\
     &\|K_j\|_{\rm HS}\le n^{-dj}\qquad(4\le j\le L).
 \end{aligned}                                                      \tag{5}
$$
这里 $|X|$ 是欧氏长度。$\mu_g$ 允许用额外噪声筛选后取原样本的边缘。

对任一对称表 $T$，若 $\|T\|_{\rm HS}\le1$ 且 $\|T\|_{L/2\mid L/2}\le n^{-dL}$，有
$$
     \boxed{\qquad
        \|\langle T,\mathcal A_L(X)\rangle\|_{2,\mu}
                              \le n^{-d'L}.
          \qquad}                                                   \tag{6}
$$
同样对任意 $\|T\|_{\rm HS}\le1$，去掉平分算子小的要求，有
$$
        \|\langle T,\mathcal A_L(X)\rangle\|_{3,\mu}
                              \le n^{3\epsilon L}.
                                                                    \tag{7}
$$
这里的指数三可供从一阶插值到二阶用。

### 展开校正项

由 (5)，对 $j=2,3$ 有 $\|K_j\|_{\rm HS}\le n^{\epsilon j}$。确实在保留部分把矩张量的范数平方写成交叠的 $j$ 次矩，余下部分用 $4L$ 阶矩与小质量作 Hölder。两阶累积量都等于相应的中心矩。

展开 $\mathcal A_L$，每项保留 $r$ 枚 $X$，将其余槽分成一批不含单点的块，各块放一份 $-K_j$。全部项数至多 $(C L)^L$。对某一项，将 $T$ 与所有这些 $K_j$ 收缩，得 $r$ 阶对称表 $T'$。于是
$$
                  \|T'\|_{\rm HS}\le n^{\epsilon(L-r)} .
$$
若含一块大小 $j\ge\delta L$，$\delta>0$ 随后固定，且 $L$ 的下限足够大，则右端可再乘 $n^{-d\delta L}$。在 $\mu-\mu_g$ 上，只用 $|X|^r$，(5) 保证全部项的三阶范数和不超过 $\exp(-n^{\epsilon_1}/24)$。在 $\mu_g$ 上用 (3) 的 $p=4$，对重排直接放大到原张量积的范数，每项的四阶范数至多
$$
               n^{\epsilon L}(4L)^{L/4}
$$
且保留大块的额外因子。$r=0$ 时直接成立。至此 (7) 已证，大块项在 (6) 中也可支付，只要 $\epsilon,\kappa\ll d\delta$。

### 余槽上的平分

固定 $0<\delta<\min(1/20,d/(10A))$，只考虑全部块大小小于 $\delta L$ 的项。用逐次添到目前槽数较少一端的办法，把这些块完整分给两端，使槽数之差至多 $\delta L$。于是当 $|j-r/2|\le\delta r$ 时，将余下的 $j$ 个槽放在一端，$r-j$ 个放在另一端，原来 $L$ 个槽的分法离均分至多 $2\delta L$。对两端各自用张量积的范数和 (2)，得
$$
       \|T'\|_{j\mid r-j}
          \le n^{\epsilon(L-r)}D^{\delta L}n^{-dL}
          \le n^{\epsilon(L-r)} n^{-dL/2}.
$$
若 $r<\delta L$，则把余槽全部放在一端也有相同估计，此时左端为 Hilbert–Schmidt 范数。故可用上节的四阶界再乘 $n^{-dL/2}$。

对 $r\ge\delta L$，在 (4) 用 $T'/n^{\epsilon(L-r)}$、$t=n^{-dL/2}$、$B=n^{\epsilon/2}$ 及偶数 $p\asymp n^q$，其中 $0<q<\min(d c_\delta,1)$ 固定。每项在 $\mu_g$ 上的二阶范数至多
$$
         C_\delta^L n^{\epsilon L}L^{L/4}
             \left(n^{-dc_\delta L/4}+n^{-\delta^2 q L/8}\right).
$$
先固定 $\delta,q$，再取 $\epsilon$ 充分小且 $\kappa<\epsilon_1/10$，则连同 $(C L)^L$ 项的费用，上式与前两种情形的界之和仍至多 $n^{-d'L}$，其中 $d'$ 可取为 $\min(d\delta,dc_\delta,\delta^2q)/100$。这就得到 (6)。

应用时，[共同二次变差](../arrival/bracket.md#共同的二次变差上界)给出一种产生 (5) 中内积条件的方式。这里尚未把维数高于自然窗口数的细格全部纳入该条件。
