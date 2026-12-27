# 正的谱测度不能只作用在两个磁势的乘积上

**研究推导，待复核。** 用[回归纪录上的漂移](drift.md#结论)的三维最近邻球面、取态、W 及完整四阶归一化。此处取三、四分量，也适用于另有相同异轴符号的任意分量。$\beta$ 是磁盒和的双向幂，$\lambda$ 是四阶漂移。以下同时考虑零漂移和正漂移。

## 结论

记 $G$ 为归一化磁核，$F=\widehat G$，$S$ 为归一化四阶型，$A$ 为[异轴配对](projection.md#两个分别半正定的部分)，即 $A(ff;hh)=2S(f,h;f,h)-S(f,f;h,h)$。对非负非零光滑紧支窗 $f$ 写
$$
         H_f=(G f)^2,\qquad f_u=f(\,\cdot-u),\qquad
                  L_f(u)=A(ff;f_u f_u).
$$
只要求三四分量给出的[异轴符号](../frame/product.md#先换配对方向再作两次-cauchy) $L_f(u)\ge0$。若存在同一份非负谱测度 $\nu$ 使对每个这样的 $f$ 都有
$$
       L_f(u)=\int e^{\mathrm i u\cdot\xi}
                            |\widehat H_f(\xi)|^2\,d\nu(\xi),
                                                                    \tag{1}
$$
则
$$
          \boxed{\qquad
               \lambda\ge \beta-2(2\beta-3)_+
                                  =\min(\beta,6-3\beta).
                   \qquad}                                         \tag{2}
$$
约定 $\widehat H_f(0)=\int H_f$，可为无穷大；如有无穷大，有限的 (1) 就要求原点没有原子。常数可吸入 $\nu$。

因此非牛顿回归 $\beta<2$ 上的**零漂移**排除所有这类表示，即使 $\nu$ 非径向、有奇异部分、未指定它与 $G^{-1}$ 的关系。这里只用了同一窗与其平移，比要求 $A(fg;hk)$ 对所有乘积均有一张公共谱表弱。它包括[Dirichlet 型的非牛顿障碍](sign.md#一般的无死亡磁谱)，且不要求磁核本身齐次。

## 大窗先限制谱测度

取非零非负光滑紧支窗与其反向窗的卷积 $\psi$，于是 $\widehat\psi\ge0$，且在原点附近有正底。置
$$
             p(R)=\int_{B_R} G,\qquad
                      b_R=\psi(\cdot/R)/p(R).
$$
$R=2^j\to\infty$ 时，按[平稳化](drift.md#先对真实尺度平移)，
$$
            p(R)=R^{\beta+o(1)},\qquad
                  d(b_R)\lesssim D(j) R^3/p(R)
                               = R^{3-\beta+\lambda+o(1)} .         \tag{3}
$$
第二式直接从常数盒的方差换算得到。先对 $Q_R$，未除小盒方差的四阶型等于该盒在大窗单位的磁方差平方乘亏损比。前一项 $\asymp R^6p(R)^2$，后一项 $\asymp D(j)p(R)/R^3$，再除 $p(R)^4$ 即是。若支撑需放大固定二进倍数，用 $j+O(1)$ 代替 $j$。这一步不要求 $j$ 处也是新纪录。

由[逐质量比较](projection.md#频率平均)，$F(\xi)\asymp p(1/|\xi|)$，并且 $F$ 径向递减。$F\widehat b_R$ 非负且可积，在 $|\xi|\le 2c/R$ 至少为 $c' R^3$，$c>0$ 固定充分小。卷积给出
$$
                \widehat H_{b_R}(\xi)\gtrsim R^3
                                          \quad (|\xi|\le c/R).
$$
原点亦可直接用 Plancherel，在非二阶可积时按无穷读。以 (1) 在 $u=0$ 使用 (3)，得
$$
                  \nu\{|\xi|\le1/R\}\le
                           R^{-3-\beta+\lambda+o(1)} .              \tag{4}
$$
固定的 $c$ 由改用固定比例的二进半径吸收。

## 固定窗需要的低频质量

反设 (2) 不成立。特别 $\nu$ 在零处无原子。对任意小 $\epsilon>0$，固定 $f$，在 $0<|\xi|\le1$ 有
$$
             |\widehat H_f(\xi)|\lesssim_\epsilon
                     |\xi|^{-(2\beta-3)_+-\epsilon}.
$$
确实 $F(\eta)\lesssim_\epsilon|\eta|^{-\beta-\epsilon/4}$ 于单位球，球外有界；作 $F\widehat f$ 的自卷积，按[两处奇点](sign.md#非牛顿幂)分圈即可。因此 (4) 在向内二进圈上求和，得到某个 $\epsilon_0>0$ 使
$$
         \int_{|\xi|\le1/R}|\widehat H_f(\xi)|^2 d\nu(\xi)
                                    \lesssim R^{-3-\epsilon_0}.
                                                                    \tag{5}
$$
这里的常数可依赖 $f$。故
$$
       \int L_f(u)e^{-|u|^2/(2R^2)}\,du
           =(2\pi)^{3/2}R^3
                 \int e^{-R^2|\xi|^2/2}|\widehat H_f(\xi)|^2d\nu(\xi)
                               \longrightarrow0 .
$$
将 $1/R$ 以内用 (5)，单位球内余下部分按向外二进圈求和，单位球外只用 $u=0$ 的总质量。另一方面 $L_f$ 连续非负且 $L_f(0)=d(f)>0$，矛盾。$d(f)$ 的正底可由[四阶比较](four.md#结论)将一份非零大窗换成 $f$ 得到。

若只要求在 $u=0$ 对上述 $b_R$ 的右端有 (3) 的上界，(4)–(5) 仍成立。此时当 (2) 不成立，真实 $L_f$ 减去该谱表的右端后，对高斯截断的积分有严格正下极限。还不能据此把差额定位在某个固定的距离段，也没有证明真实四阶型必有 (1) 的表示。
