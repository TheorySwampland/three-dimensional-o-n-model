# 穿过一段空环的磁腿张量

**研究推导，待复核。** 取[满球报告](filled.md#结论)中的共形场、标准柱曲率及 $1<2\Delta<3/2$。把[单枚壳磁腿](oneleg.md)的远端高谱截断推广到任意固定张量次数。这里要把一个只知普通二阶范数的测试变成具有任意有限矩的项，加上任意高幂的二阶余量。因而不预设测试在低谱上正交。

## 设置和结论

令 $0<d\le s\le r\le t/64$，$t\le 1/2$，$X$ 为 $B_{4r}$ 内真磁场，$Z$ 为 $B_{t/2}$ 外真磁场。对球 $B_{3r}$ 内任意一组低表窗，记
$$
              M_i=r^{-\alpha}\Phi(h_i),\qquad \alpha=3/2-\Delta.
$$
$h_i$ 同前，半径 $d$，上界 $Cd^{-3/2}$，交叠数有界。给定非负整数 $l$ 和支于 $B_s$ 内真场的有界测试 $F$，允许任意有限维 Hilbert 空间值，定义
$$
                     U=\mathbb E[F\otimes M^{\otimes l}\mid Z] .
$$
$l=0$ 时省去磁腿。令 $\mathscr V$ 为[细分外侧](rim.md#设置)所得记录，$H\ge1$ 为任意固定多个该处 $K$ 的固定正幂之积。给定任意 $N>0$，可以写
$$
  \boxed{\qquad
         U=V+E,\quad
           \|V\|_p\le C_{N,l,p}\|F\|_2,\quad
             \limsup_{b\downarrow0}\|H E\|_2
                    \le C_{N,l,H}(r/t)^N\|F\|_2 .
          \qquad}                                                   \tag{1}
$$
$p$ 可取任意固定有限正阶，$V,E$ 是 $Z$ 的函数。$b$ 为外侧的分片宽度。张量取 Hilbert 范数，各界不依赖坐标数。

## 磁腿数不增加所需的测试矩

对任何固定整数 $k\ge1$，按[钉扎重叠 (4)](../exit/pinning.md#送到一条子列的极限)，两份条件独立样本有
$$
                  \mathbb E[(M\cdot M')^{2k}\mid Z]\le C_k .
$$
确实指数重叠的展开各项非负。左边恰是
$\mathbb E[M^{\otimes k}(M^{\otimes k})^*\mid Z]$
的 Hilbert–Schmidt 范数平方。故每个单位张量 $u$ 有
$$
        \|\langle u,M^{\otimes l}\rangle\|_{2j\mid Z}\le C_{l,j}
                    \quad(j\ge1),
$$
只须取 $k=lj$，方向为 $u^{\otimes j}$。无条件亦然。因此对标量测试向量 $U$ 有 $|U|^2\le C_l \mathbb E[|F|^2\mid Z]$。对 Hilbert 值 $F$ 逐分量平方相加即可。$H$ 只读 $Z$ 及独立随机性，故[平方倾斜 (1)](rim.md#设置)给
$$
            \limsup_{b\downarrow0}\|H^2 U\|_2\le C_{l,H}\|F\|_2 .      \tag{2}
$$

按[两端的核 (5)](oneleg.md#另一端截断)，$X,Z$ 联合律对其边缘积 $\mu\otimes\nu$ 的密度为
$$
        K_v=\sum_{\lambda\le L,j}v^\lambda a_{\lambda,j}(X)b_{\lambda,j}(Z)
                        +E_L,\qquad
             v=8r/t,\qquad \|E_L\|_{2,\mu\otimes\nu}\le C_L v^L .
$$
这一步用到[正时间径向迹](../stress/volume.md#薄环与全正时间的迹)。每个 $a,b$ 有所有固定有限矩。令 $V$ 为有限带给出的部分。对标量 $F$ 用上段的四阶方向界与 $a_{\lambda,j}$ 四阶，得
$$
              \left|\mathbb E[F M^{\otimes l}a_{\lambda,j}]\right|
                                          \le C_{L,l}\|F\|_2 .
$$
仍可逐分量相加。因此 $V$ 有所述矩界，且 $\|H^2 V\|_2$ 的上极限亦满足 (2)，因为 $H$ 自己有任意固定高矩。

## 余项的二阶范数

令
$$
       d\rho=|F(x)|\,|F(x')|\,|E_L(x,z) E_L(x',z)|
                     \,d\mu(x)\,d\mu(x')\,d\nu(z).
$$
和[单腿的余项](oneleg.md#余项只需一段任意大的幂)一样，
$$
   \begin{aligned}
          \|E\|_2^2
             &\le\int |M(x)\cdot M(x')|^l\,d\rho ,\\
           \int d\rho&\le C_L v^{2L}\|F\|_2^2,\\
          \int |M(x)\cdot M(x')|^{2l}\,d\rho&\le C_{L,l}\|F\|_2^2 .
   \end{aligned}
$$
末式中用 $K_v+\sum|a_{\lambda,j}b_{\lambda,j}|$ 上盖 $|E_L|$，按内积核 $(M\cdot M')^{2l}$ 的正定性拆成各自的平方项。对 $K_v$ 用给定 $Z$ 的两副本 $4l$ 阶重叠矩，有限项用无条件 $8l$ 阶重叠矩及 $a$ 的四阶，再积 $b^2$。中式只用 $|E_L|$ 的 Hilbert–Schmidt 范数。因此 Cauchy 给 $\|E\|_2\le C v^{L/2}\|F\|_2$。与 (2) 及 $V$ 的相应界插值，取 $L\ge 4N$ 即得 (1)。
