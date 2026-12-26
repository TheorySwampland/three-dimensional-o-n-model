# 只要四步可积，带噪真磁迹就等价于匹配高斯

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁极限，二点无接触，$1<q=2\Delta<2$。设 $\mu$ 是紧支有限正测度，满足
$$
                \mu(B(x,r))\le K_* r^d,\qquad d>4q/3.
$$
在 $L^2(\mu;\mathbb R^2)$ 上读取 $Y=W+\sqrt t\,\Phi$，即对 $g$ 读 $W(g)+\sqrt t\Phi(g\mu)$，$W$ 是独立双分量标准白噪声。记 $K$ 为 $L^2(\mu)$ 上核 $|x-y|^{-q}$ 的算子，$\Gamma_t$ 为两色独立、各具协方差 $I+t K$ 的中心高斯。令 $P_t$ 为报告真律。则对每个固定 $T<\infty$，有 $C<\infty,\epsilon>0$，使 $0\le t\le T$ 时
$$
    \boxed{\qquad
        D(P_t\Vert\Gamma_t)\le C,\qquad
               E_{\Gamma_t}(dP_t/d\Gamma_t)^{-\epsilon}\le C .
            \qquad}                                                 \tag{1}
$$
故两律互相绝对连续，双向相对熵有界。可固定支撑范围、质量上界、$K_*,d,T$ 及场，常数对测度一致。尤其 $1<q<3/2$ 时任意有界平面片、球面片都满足 (1)，即使相对于纯白噪声已[完全奇异](dichotomy.md)。不要求柱曲率、全格距、原格单层收敛或任意场的 Markov 性。

## 四步行和

用任意有限格胞表的归一指示 $f_i=\mathbf1_{Q_i}/\sqrt{\mu_i}$，$\mu_i=\mu(Q_i)>0$，令 $G$ 为 $K$ 在该表的压缩。记 $v_i=\sqrt{\mu_i}$。有逐项界
$$
                    Gv\le C v,\qquad
                    (G^4)_{ij}\le C v_i v_j,
                    \qquad \operatorname{Tr}G^4\le C .             \tag{2}
$$
在格胞间以 $\mu_i$ 作质量时，$G$ 对应两格胞间的平均核。正核所有行列的 $L^{4/3}$ 范数一致有界，由 $4q/3<d$、分壳及 Jensen 即得。矩阵作为加权核从 $L^1$ 到 $L^{4/3}$、从 $L^4$ 到 $L^\infty$ 有界，插值得到 $4/3\to2$ 与 $2\to4$，四次复合即 $1\to\infty$。也可直接用 Hölder 作这两步。一次行和由总质量有界。没有使用 $\operatorname{Tr}G^2$ 的有界性。

## 降低重叠强度，同时升高一枚正磁窗

取两份独立场，令 $U_i$ 为两份格胞双分量信号排成的表，指标 $i$ 现在含副本。设 $C_0=\operatorname{diag}(G,G)$，$S$ 交换两份，$f=(v,v)$。对 $t,z\ge0$，定义
$$
      F(t,z)=\log E\exp\left(\tfrac12\sum_{i,j}
                         (tS+z f f^\top)_{ij}\,U_i\cdot U_j\right)
                                   -t^2\operatorname{Tr}G^2 .
$$
在此有限格胞表上任意固定指数的平方矩有限。确实各测度窗都满足[非规则正窗的次二次增压](frost.md)，所需常数此时可依赖表。按[固定表增权](mirror.md#先在固定光滑表上送格距)对每枚窗作正卷积逼近，增权下的单色二点 $C$ 仍满足
$$
                 0\le C\le C_0+t C_0 S C+z C_0 f f^\top C
                                                                    \tag{3}
$$
逐项成立。具体可由极限上增压除以强度平方趋零，再用该比值在正光滑逼近中的单调性得到每个固定表的指数一致可积。固定实源的收敛只需正窗 Wick 及真二点逼近。分量对称给
$$
          \partial_t F=\operatorname{Tr}(S C)-2t\operatorname{Tr}G^2,
                \qquad \partial_z F=f^\top C f .
$$

在 (3) 中只对含 $t$ 的末项继续迭代，遇到 $z$ 立即停止。以 $A=C_0S$ 记，有
$$
 \begin{aligned}
     \operatorname{Tr}(S C)
       \le{}& \sum_{l=0}^3 t^l\operatorname{Tr}(S A^l C_0)
                   +t^4\operatorname{Tr}(S A^4 C)\\
             &+z\sum_{l=0}^3 t^l f^\top C S A^l C_0 f .
 \end{aligned}
$$
首和恰为 $2t\operatorname{Tr}G^2+2t^3\operatorname{Tr}G^4$，第二项按 (2) 至多 $C t^4 f^\top C f$，最后一行按 $S f=f$ 和一次行和至多 $C_T z f^\top C f$。因此
$$
                 \partial_t F\le C_T[1+(1+z)\partial_z F].
                                                                    \tag{4}
$$
关键是导数前的 $z$ 只出现一次。给定所求 $t_0\le T$，沿
$z(t)=e^{C_T(t_0-t)}-1$，$0\le t\le t_0$ 积分，得到
$$
        F(t_0,0)\le C_T t_0+F(0,e^{C_T t_0}-1)\le C'_T .             \tag{5}
$$
末项仅是两份**整窗磁量之和**的平方指数矩。整窗的质量和上质量幂一致有界，故由[任意上质量正窗 (1)](frost.md)一致控制。总质量趋零的情形可先加入固定正体积窗再按正向比较。这里没有把含有发散二次迹的增权熵当作有界量。

## 扣去精确二次项

以一份场的 $\sqrt{t}U$ 为信号，$M=tG\otimes I_2$ 为协方差。由[后验双抽样 (2)](../charge/posterior.md#一般报告)，
$$
   D(P_t\Vert\Gamma_t)\le
      \log E e^{t\sum_i U_i\cdot U'_i}
          -\tfrac12\operatorname{Tr} M^2+C\operatorname{Tr} M^4 .
$$
此处 $i$ 不再含副本，$U'$ 为独立同律信号。该有限维不等式可由有界截断和相对熵下半连续性传递，固定表的任意平方指数矩保证右端收敛。前两项恰为 $F(t,0)$。故 (5)、(2) 证明一致相对熵界。取递增格胞表即得完整记录的第一式，因 $K$ 行和有界，格胞表生成全部读数。

对有限格胞表再取固定 $T'>T$ 的报告，按 $\sqrt{t/T'}$ 压缩及补独立噪声。匹配参考经白化后的最大相关系数平方至多
$$
                 \rho^2=\frac{T/T'+T\|K\|}{1+T\|K\|}<1 .
$$
按[高斯反超收缩](../arm/report.md#整盒报告的负矩)，取充分小的 $\epsilon>0$ 使 $a=1-(1+\epsilon)\rho^2>0$。记 $p_t=dP_t/d\Gamma_t$，在对应参考下有
$$
    \|p_t\|_{-\epsilon}\ge\|p_{T'}\|_a
          \ge \exp(-(1-a)D(P_{T'}\Vert\Gamma_{T'})/a).
$$
最后一步按真律用 Jensen。取鞅极限及 Fatou，得到 (1) 的第二式。
