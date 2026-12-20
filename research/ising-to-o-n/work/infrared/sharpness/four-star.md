# 四端角项中去掉对数

在[四端密度分解](four-angle.md)的所有条件下，式 (1)、(3)、(7) 的各对数因子均可去掉。特别地，第一条是无条件的统一密度估计。后两条仍用该文的四端条件符号假设。关键是允许把触及外端的键预先放大。

## 放大一个星

在任意有限零场单位球面铁磁图上取一点 $v$，令 $\sum_j J_{vj}\le D$。将所有触及 $v$ 的键同时乘二。任意点积二点的均值至多变为原来的 $C_D$ 倍。常数无需依赖图、$v$ 的邻点数、两点的位置或分量数。

先在零场 Ising 模型上证明。去掉 $v$，以 $\mathbb E$ 表示余图的期望，令 $\Lambda=\sum_j J_{vj}\varepsilon_j$，其中 $\varepsilon_j$ 是 Ising 符号。恢复 $v$，触及键乘 $\lambda$ 后，两点都不含 $v$ 时协方差是
$$
       \frac{\mathbb E\varepsilon_a\varepsilon_c
                           \cosh(\lambda\Lambda)}
                   {\mathbb E\cosh(\lambda\Lambda)} .
$$
记 $G=\mathbb E\varepsilon_a\varepsilon_c$，
$u_i=\mathbb E\varepsilon_i\Lambda$。由[零场 Ising 单伙伴不等式](../../continuity/face.md#平面自旋和剩余符号)，对任意 $k\ge1$，
$$
  0\le\mathbb E\varepsilon_a\varepsilon_c\Lambda^{2k}
      \le G D^{2k}+2k(2k-1)u_a u_c D^{2k-2}.
$$
确实先为 $a$ 选伙伴，若选到 $c$ 则得第一项。若选到 $\Lambda$ 中一个标号，再为 $c$ 从余下的标号选伙伴即可，其余矩至多一。标号重复可先约去偶重数并保留右侧多余的非负项，若首标号有重合伙伴则单用该伙伴已足够。因此 $\lambda=2$ 时分子至多 $\cosh(2D)(G+4u_a u_c)$。而 $\lambda=1$ 时，保留零阶、二阶并用第二 Griffiths 不等式
$$
        \mathbb E(\varepsilon_a\varepsilon_j
                         \varepsilon_c\varepsilon_k)
      \ge\mathbb E(\varepsilon_a\varepsilon_j)
                          \mathbb E(\varepsilon_c\varepsilon_k),
$$
得分子至少 $G+u_a u_c/2$。分母均在一与 $\cosh(2D)$ 之间。

若 $a=v$ 且 $c\ne v$，分子换为 $\mathbb E\varepsilon_c\sinh(\lambda\Lambda)$。在 $\lambda=1$ 时至少为 $u_c$，在 $\lambda=2$ 时由同一单伙伴界至多 $2u_c\cosh(2D)$。自二点恒为一。以上还允许只把部分触及键乘二，因为对 Ising 模型增加非负键使二点不减。

在球面图上，给定除第一坐标符号外的投影。条件符号律为零场 Ising，相应星的总耦合度仍至多 $D$。投影边缘在放大前后的归一化密度比至多 $e^{2D}$，因为逐构形的指数改动至多 $D$。将符号二点乘回两个幅度，使用条件非负性与上面的比较，积分后再用旋转不变性即得球面版。这也允许只放大一个星中的指定部分。

## 回到四端

将触及四端的所有键各乘二一次，可逐星分配，已放大的边不再重复操作。过程中每个端点的总耦合度至多 $2D$。故放大后的跨组点积最大值至多 $C_D' g$。再给 $ab,cd$ 各增一，按[强制跨线时的增键比较](four-angle.md#强制一条或两条跨线)，放大后式 (5) 仍以 $C_{N,D} g^j$ 为界。

回到原图四端幂展开。对每一次内部配对，若留下总次数 $m$ 的外端单项，触及四端的键副本至少有 $m$ 条。因而放大后的该项系数至少乘以 $2^m$，另付归一化常数比的下界 $e^{-4D}$。强制一条或两条跨线的式 (6) 不变。对适用该式的各原图系数 $c_\alpha$ 于是有
$$
          \sum_\alpha 2^{m_\alpha}(1+m_\alpha)^{-p_N} c_\alpha
                   \le C_{N,D} g^j .
$$
由于 $2^m(1+m)^{-p_N}$ 在所有非负整数上有严格正下界，不需再截断次数。因此
$$
       \boxed{\qquad
          \|F_{\rm odd}\|_\infty\le C_{N,D} g,\qquad
          \|R\|_\infty\le C_{N,D} g^2 .
              \qquad}
$$
同样的论证还能在系数上保留任意固定的 $m$ 的多项式权，常数可依赖该权。代回四端行列式比较，若只给定四端横向投影后的两个符号乘积协方差非负，则 $\operatorname{Cov}(C,E)\ge-C_{N,D}g^2$。
