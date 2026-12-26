# 归一化盒壁的高指数尾与一般有界范围和

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿用[归一化盒壁](self.md)的记号，将其中的 $1/8$ 换成
$$
                   \sigma=1/100,\qquad \alpha=9/5.
$$
即
$$
     a_n\ge\sqrt{\eta_n},\qquad
     a_n\ge c n^{-\sigma},\qquad
             a_m/a_n\le C (n/m)^\sigma\quad(m\le n).
$$
读数 $F$ 可在各组试验中改变，模至多一、固定范围 $r$ 且有[类别二](../../ward/parity.md#三类块)的空间对称性。记 $\|Z\|_{\psi_p}=\inf\{t>0:E e^{|Z/t|^p}\le2\}$。同一推导也可只对所有 $n$ 不超过某个上限使用，常数不随上限变化。

## 结论

在全格及[同一自由盒参考](self.md#设置)上，
$$
               \boxed{\qquad
                   \|X_n\|_{\psi_\alpha}+
                   \|T_{n,k}(h)\|_{\psi_\alpha}\le C_1 .
               \qquad}                                              \tag{1}
$$
这里只限于 $|h_i|\le1$ 的规则阵列。允许将自由参考盒的半径放大。对任意更大自由盒，在原参考盒外缘删去穿壁边，用统一的固定比例删边比较即可，$C_1$ 允许乘固定常数。

另取一类 $\xi_i$，中心为 $l_n i$，$i\in[0,k)^3\cap\mathbb Z^3$，支在各自 $Q_{n+r+1}$。假设全格中心化，在全格和各自的半径 $256 l_n$ 的自由盒中 $\|\xi_i\|_{\psi_1}\le B$，容许逐点改变。则有
$$
      \boxed{\qquad
        \left\|\sum_i h_i \xi_i\right\|_{\psi_1}
                       \le C_2 B k^{5/2},\qquad |h_i|\le1 .
      \qquad}                                                       \tag{2}
$$
这在全格和覆盖整个阵列的同一自由参考均成立。没有假设 $\xi_i$ 关于空间反射的奇偶性，故使用 $5/2$ 而不是 $3/2$。常数 $C_2$ 与 $B$ 和读数族无关。以下仍取 $n\ge2r$。

## 单盒

沿用[有限分块的指数提升](self.md#有限分块的指数提升)中 $K$ 个一排的小立方，取奇数 $K\le c_r n$，$c_r$ 足够小。小盒半径 $m=\lfloor n/K\rfloor-2r-4\asymp n/K$。对该文 (3)，
$$
             b\le C K^{-3/2+\sigma},\qquad
                   \|H\|_{\psi_2}\le C_r n^\sigma\sqrt{K/n}.
$$
后式因未覆盖的中心至多 $C_r K n^2$。对 $\lambda=c_1 K^{3/2-\sigma}$，$c_1$ 充分小，使用条件 Jensen 及同一分色 Hölder。每个小盒的参数 $\lambda b$ 即使乘固定的分色系数也有固定上界，故单盒的已知统一指数矩可用。删边比较在每个小盒只付常数。$H$ 的对数费用至多
$$
          C+C_r \lambda^2 n^{2\sigma}K/n\le C'_r K^3 .
$$
合并得
$$
                         E e^{\lambda |X_n|}\le e^{C_3 K^3}.
$$
给定充分大 $u$，先取 $K$ 为 $\epsilon u^{1/(3/2+\sigma)}$ 附近的奇数，$\epsilon$ 为充分小固定常数。当 $K\le c_r n$ 时得
$$
                \Pr(|X_n|>u)
                      \le C e^{-c u^{3/(3/2+\sigma)}} .
$$
当 $K>c_r n$ 时，直接由原和的平方指数矩和条件 Jensen 得 $\|X_n\|_{\psi_2}\le C n^\sigma\le C' K^\sigma$，给同一尾。本处 $3/(3/2+\sigma)>\alpha$。

## 平坦系数的阵列

对任意 $K\le c_4 k$，把指标箱补零后分成 $K^3$ 只边长 $\lceil k/K\rceil$ 的箱。每个子箱的系数比至多 $(2/K)^{3/2}$。对 $\lambda=c_5 K^{3/2}$ 用同一分色及[已得的阵列指数矩 (2)](self.md#设置)，有
$$
                    E e^{\lambda|T_{n,k}(h)|}\le e^{C_6 K^3}.
$$
取 $K$ 为 $\epsilon u^{\alpha/3}$ 附近的整数，$\epsilon>0$ 充分小。当 $K\le c_4 k$ 时，$\lambda u$ 相对于 $K^3$ 还多一个趋于无穷的因子。得到尾界 $C e^{-c u^\alpha}$。

当 $K>c_4 k$ 时，
$$
          |T_{n,k}(h)|^\alpha
            \le k^{3(\alpha/2-1)}\sum_i|\tau_{l_n i} X_n|^\alpha
            \le\sum_i|\tau_{l_n i} X_n|^\alpha .
$$
将各点按固定模数分色，给同色小盒使用自由参考积上界及刚证的单盒矩，再按颜色 Hölder，得 $E e^{c |T_{n,k}(h)|^\alpha}\le e^{C_7 k^3}$。因 $k^3\le C\epsilon^3 u^\alpha$，$\epsilon$ 取小后仍有同一尾。得到 (1)。分色论证只须 $k$ 大于选定的固定数；有界的 $k$ 直接用单盒比较。

## 一般指数尾的阵列

将 (2) 归一到 $B=1$。由[任意块最大相关](../../continuity/maximal.md#结论)，$|\operatorname{Cov}(\xi_i,\xi_j)|\le C(1+|i-j|)^{-1}$。行和至多 $C k^2$，故
$$
                    Z=k^{-5/2}\sum_i h_i\xi_i
$$
在全格统一二阶有界，在整个阵列的自由参考中也统一紧，由[反向一致可积性](../smoothing/box.md#定理)得到。

现在按 $k$ 用[固定次分块的指数递推](self.md#有限分块的指数提升)。固定 $K$ 充分大，子箱补零后的系数比至多 $(2/K)^{5/2}$。分色数 $C_*$ 固定，令 $2 C_* (2/K)^{5/2}\le1$。若所有较小子箱有 $E e^{t |Z|}\le2$，则在当前箱有 $E e^{2t |Z|}\le C_K$，因为同色子箱可各自切为自身的自由参考盒，每个子箱只付固定的密度上界。子箱在此仍用它的**全格中心化**读数，没有在自由参考下改变中心值。起始有界的 $k$ 用单项指数矩、单盒比较及 Hölder。由统一紧性，固定小 $t$ 的递推闭合，这正是 (2)。
