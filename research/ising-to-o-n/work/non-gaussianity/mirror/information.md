# 给定全部过去时的观测熵

取三维临界 XY 自由态，沿[整盒熵估计](../posterior/entropy.md)的半径列，假设
$$
            X_s/X_R\le C_0(s/R)^{3/2}\qquad(1\le s\le R).             \tag{1}
$$
记 $\mathcal P$ 为时间不超过零的全部真自旋生成的 $\sigma$ 代数。固定有界长方体 $Q$，其最早时刻严格大于零，令 $D=RQ\cap\mathbb Z^3$。在 $D$ 上以实坐标记
$$
 \begin{gathered}
    U=(s_x/\sqrt{X_R})_{x\in D},\qquad Y=\sqrt t\,U+Z,\qquad
            Z\sim\mathcal N(0,I),\\
    A=\mathbb E U U^{\mathsf T},\qquad
    M=\mathbb E[\mathbb E(U\mid\mathcal P)
                         \mathbb E(U\mid\mathcal P)^{\mathsf T}],\\
    B=I+tA,\qquad J=t B^{-1/2}M B^{-1/2},\qquad
                       L_R(t)=-\log\det(I-J).
 \end{gathered}
$$
$Z$ 独立于格点态。$\vartheta$ 为时间零反射。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，
$M_{xy}=G(x-\vartheta y)I_2/(2X_R)$，故 $0\le M\le A$ 且 $J<I$。

## 结论

对任意固定 $t>0$，$I(\mathcal P;Y)$ 一致有界。若沿所用半径全部归一磁场子列极限均为高斯，则
$$
 \boxed{\qquad
       \tfrac12 L_R(t)-o(1)\ \le\ I(\mathcal P;Y)\
          \le L_R(t)+o(1)
          \le \frac{t}{X_R}\sum_{x\in D}G(2x_1e_1)+o(1).
       \qquad}                                                     \tag{2}
$$
这里的右侧只取**一次反射的迹**，没有全盒平方泡图因子。误差允许依赖固定的 $Q,t$。在推导上界时要保留格点的整面条件化。只知道两份镜像报告的联合律接近高斯，在维数增加时还不足以直接对密度取对角。

最后一个不等式是
$$
 L_R(t)=\log\det\big(I+t(A-M)+tM\big)-\log\det\big(I+t(A-M)\big)
                   \le t\operatorname{tr}M .
$$
下界由高斯最大熵和 $\log\det$ 的凹性。给定过去时的平均条件协方差恰为 $B-tM$，而 $Y$ 的熵由[整盒熵定理 (3)](../posterior/entropy.md)与协方差为 $B$ 的高斯熵只差 $o(1)$。

## 删去小间隙的代价

取 $d_\mathcal P(\tau)$ 为坐标精度表 $\tau$ 下，给定 $\mathcal P$ 后的报告律相对于同一**无条件**匹配高斯的相对熵，再对过去取平均。于是
$$
             d_\mathcal P(\tau)=d(\tau)+I(\mathcal P;Y_\tau),
$$
$d(\tau)$ 为无条件熵差。仍有[局部精度公式 (4)–(7)](../posterior/entropy.md#局部的熵导数比较)，只须把 $m_\tau$ 换成已知 $\mathcal P$ 和报告的条件均值。事实上对纯噪声的导数等式先给定 $\mathcal P$ 使用，扣掉的高斯项在对过去平均后与该文完全相同。新的均值仍是增广过滤下的鞅，而高斯线性预测误差和条件预测误差仍按正交性相减。

在 $Q$ 的时间方向按固定小周期 $l$、比例 $\delta$ 删去间隙，平移随机化，记保留部分为 $D_a$。取 $l$ 满足[薄层平方和](layer.md)及[分层比较](interval.md)的层宽限制，在更大的固定精度区间 $[0,T]$ 上统一选取。把给定过去放进[报告熵上界 (8)–(11)](../posterior/entropy.md#有间隙的报告熵)的链式法则。第一层之前可取时间零，后面的层条件化到前一保留层的末格面，各自都包含 $\mathcal P$。因此该文的平方密度上界仍可用，给出
$$
 d_\mathcal P(tI)\le\mathbb E_a d_\mathcal P(t\mathbf1_{D_a})
               +C_T\delta\,\frac d{dt}d_\mathcal P(tI)
 \le C_T\delta^{-3}+C_T\delta\,\frac d{dt}d_\mathcal P(tI).
$$
此处 $\mathbf1_{D_a}$ 作对角投影，两个分量同时保留。与该文 (12) 相同，若熵过大，取 $\delta$ 为它的负三分之一次幂乘合适常数，导数至少为熵的 $4/3$ 次幂乘正常数。积分到 $T$ 给前半段的一致熵界，再用导数比较得前四分之一段的一致导数界。任取足够大的固定 $T$，就有
$$
       I(\mathcal P;Y)
       \le \mathbb E_a I(\mathcal P;Y_{D_a})+C_t\delta .             \tag{3}
$$
这里还用了 $d(t\mathbf1_{D_a})\le d(tI)$。以上不需要高斯极限。

## 保留全部过去的有限维逼近

先固定间隙和平移，忽略端点恰好重合的零测情形。写各层无条件匹配高斯的乘积为 $\gamma$，过去的律为 $\pi$。有间隙报告与过去的联合律相对于 $\pi\otimes\gamma$ 的密度记为 $p$。以下取任何误差 $\varepsilon>0$。

1. 在 $L^1(\pi\otimes\gamma)$ 中，$p$ 可一致逼近为有限个固定网格报告坐标的多项式，系数依赖过去且有一致的 $L^1(\pi)$ 界。确实在[从最后一层向前 (3)](interval.md#从最后一层向前)中，把测试 $u$ 换成过去与所有报告的任意有界联合测试。每一步过去都在当前条件化之中，误差界不变。最后保留各磁窗多项式乘积给定 $\mathcal P$ 的条件均值作为系数，$L^1$ 界由固定次数复 Wick 估计给出。
2. 再把有限坐标作固定有限分箱，使 $p$ 与其给定过去和箱号的条件投影相差至多 $\varepsilon$，仍用上述 $L^1$ 范数。对多项式可先切掉大球外的高斯尾，再在球内作细分，最后用条件投影的压缩性。取每个固定网格上的正交归一指示坐标，在 $\gamma$ 下其协方差特征值在 $[1,C]$ 内。可用长方体分箱，每个箱有非空内部，尾部合成一箱。
3. 写 $p=\prod_j q_j$ 为逐层条件密度乘积。在真实联合律下 $\mathbb E q_j$ 一致有界，因给定全部过去后该文平方密度界仍成立，且 $\mathbb E q_j^{-1}\le1$。所以 $\log p$ 在真实联合律下一致可积。将其截在 $[-H,H]$ 得 $f$，则 $\int e^f d(\pi\otimes\gamma)\le1+e^{-H}$。在分箱投影律下用这个 $f$ 测试相对熵变分式，得联合相对熵至多下降 $H\varepsilon+e^{-H}+o_H(1)$。这里尾误差随 $H\to\infty$ 一致趋零。无条件报告相对熵只会下降，故互信息的损失也有相同上界。

从而对任意固定小误差，都可只在报告一侧保留固定个箱号，另一侧仍是全部真过去。

## 用镜像求分箱信息

令 $E_i$ 为报告的这些箱，$r_i=\Pr(Y_{D_a}\in E_i)$。取 $Y'$ 在镜像位置读数，用新的独立噪声，按镜像识别坐标。由条件独立同律及 Jensen，
$$
 \begin{aligned}
 I(\mathcal P;\text{箱号})
 &\le\log\sum_i
       \frac{\mathbb E[\Pr(Y_{D_a}\in E_i\mid\mathcal P)^2]}{r_i}\\
 &=\log\sum_i
       \frac{\Pr(Y_{D_a}\in E_i,\ Y'\in E_i)}{r_i}.
 \end{aligned}                                                      \tag{4}
$$
沿任意子列再抽取，使这些有限报告坐标及镜像的协方差收敛。按高斯反设和独立噪声，联合极限与相同协方差的高斯实验一致。分箱边界零测，各极限 $r_i>0$。

对标准化后的有限维匹配高斯，镜像交叉协方差为实半正定矩阵 $J_0<I$。条件转移算子在高斯空间上为正算子，迹为 $\det(I-J_0)^{-1}$。事实上将 $J_0$ 正交对角化，在 Hermite 基上特征值为各坐标相关系数的所有非负整数幂的乘积，逐坐标求几何级数。式 (4) 对数内的和在这个高斯实验中是向规范箱指示的正交系统取对角和，因此至多为该迹。又各有限 $R$ 的 $J_0$ 是整盒 $J$ 到相应白化线性坐标的等距压缩，故 $-\log\det(I-J_0)\le L_R(t)$，由特征值极小极大原理即得。

先固定任意小误差作分箱，过子列后再去误差，得到每个上述平移的 $\limsup_R[I(\mathcal P;Y_{D_a})-L_R(t)]\le0$。由前面的一致熵界可作平移平均。最后用 (3) 令 $\delta\downarrow0$，证明 (2)。
