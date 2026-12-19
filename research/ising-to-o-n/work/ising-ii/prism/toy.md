# 只用谱范数时的采样障碍

本页构造有限维算子例子，检验[随柱长变化的采样判据](sampling.md)中的增长速度。它没有实现球面自旋模型的局部插入，也没有实现插入后的逐核支配。这里不对物理立方体的结论作否定判断。

给定任意 $\delta>0$，对充分大的整数 $L$，有正定自伴矩阵 $T$、正端向量 $b$ 及实自伴收缩 $M$，$T$ 的最大特征值为一、首向量 $\Omega$ 单纯。记
$$
 Z_j=\langle b,T^j b\rangle,\qquad
 q_j=\log(Z_j/\langle b,\Omega\rangle^2),\qquad
 f_L(z)=\frac{\langle T^{L+\bar z} b,M T^{L-z}b\rangle}{Z_{2L}}.
$$
则 $q_L\le(2+\delta)L\log L+O(L)$，且
$$
 \begin{aligned}
 f_L(1/2)=f_L(-1/2)&=1,\\
 f_L(k+1/2)=f_L(-k-1/2)&=0\qquad(1\le k\le L-1).
 \end{aligned}
$$
特别是全部真实格距的样本都受一控制，却不能由这些条件推得它们在固定位置上渐近相同。

## 奇多项式的首项

令 $m=2L-1$，$R=L^{1+\delta/2}$。在次数至多 $m$ 的实奇多项式空间上取 $[1,R]$ 的一致范数。记 $U_j$ 为满足 $U_j(\cos\theta)=\cos(j\theta)$ 的第一类 Chebyshev 多项式。取 $D(p)$ 为 $p$ 展开中的 $U_1$ 系数。则
$$
 |D(p)|\le C(m/R)\|p\|_{[1,R]}.
$$
确实，令 $K=\|p\|_{[-R,R]}$，$P(\theta)=p(R\cos\theta)$。有 $\|P'\|_\infty\le CmK$。可把 $P$ 写成圆周 Laurent 多项式，乘上 $z^m$ 后得到次数至多 $2m$ 的普通多项式，在 $|z|\le 1+1/m$ 上由最大值原理至多为 $(1+1/m)^{2m}K$，再用 Cauchy 导数估计即可。因此 $|s|\le1$ 时 $|p'(s)|\le CmK/R$。因 $p(0)=0$，对充分大的 $L$，$K$ 必在 $|s|\ge1$ 达到，由奇性知它等于给定范数。最后
$$
 D(p)=\frac2\pi\int_0^\pi p(\cos\theta)\cos\theta\,d\theta
$$
给出所需结论。

于是在有限维对偶空间中有
$$
 D(p)=\sum_i a_i p(s_i),\qquad s_i\in[1,R],\qquad \sum_i|a_i|\le Cm/R .
$$
只需对所有带正负号的点评价取凸包，它是紧集，若缩放后的 $D$ 不在其中，分离超平面就违反上述范数界。令 $t_i=2\operatorname{arcosh}s_i$，则
$$
 \sum_i a_i\cosh((k+1/2)t_i)=\mathbf1_{k=0}
 \qquad(0\le k\le L-1).
$$

## 算子实现

令 $B=2\operatorname{arcosh}R+1$。取对角矩阵 $T$，有一个本征值一，其余坐标每个 $i$ 给一对本征值
$$
 \exp(-(B+t_i)/2),\qquad \exp(-(B-t_i)/2).
$$
删去零系数 $a_i$。在两个坐标上各取单位向量 $v$ 的分量 $\sqrt{|a_i|/2}$，剩余首坐标取 $\sqrt{1-\sum_i|a_i|}$，它至少为 $1/\sqrt2$。令 $b=T^{-L}v$。取 $M$ 在每对坐标上为交换矩阵乘以 $\operatorname{sgn}(a_i)$，在首坐标上为零。于是 $Z_{2L}=1$，且
$$
 f_L(z)=\sum_i a_i\cosh(t_i z),\qquad
 q_L\le L B+\log 2.
$$
这正是所述例子。特别地，若使用比对数判据更弱的端部增长条件，需要利用更多结构。这里 $T$ 本身是对角矩阵，$T^{1/2} M T^{1/2}$ 有非零的非对角元，故不能作为以 $T$ 为逐点上界的单步核。

## 固定加法常数也不能保证采样唯一

更精确地，对任一固定 $K>0$，在上面的纯算子设置中可达到
$$
 q_L/L\le 2\log L-K,
 \qquad f_L(1/2)=f_L(-1/2)=c_K>0
$$
且其余半整数样本在同一范围内仍为零。此时令 $R=\epsilon L$，其中 $\epsilon$ 足够小。首项泛函只需有依赖 $\epsilon$ 的一致界。事实上若 $\|p\|_{[1,R]}\le1$，写 $p(s)=s q(s^2)$，则 $q$ 次数至多 $L-1$，在 $[1,R^2]$ 上模至多一。对 $0\le v\le1$，
$$
 |q(v)|\le U_{L-1}\left(\frac{R^2+1}{R^2-1}\right)
 \le \left(\frac{R+1}{R-1}\right)^{L-1}\le C_\epsilon .
$$
第一步是区间外的 Chebyshev 比较。仿射化为 $[-1,1]$ 后，若某个外点绝对值比对应的 Chebyshev 值大，将 $q$ 乘一个绝对值小于一的实数使该外点两值相等。两多项式之差在 $L$ 个相邻极值点上交替异号，在区间内已有 $L-1$ 个零，再计外点即矛盾。第二步用 $\operatorname{arcosh}((R^2+1)/(R^2-1))=\log((R+1)/(R-1))$。

于是 $|D(p)|\le C'_\epsilon$。把 $D$ 乘以 $c_K=1/(2+2C'_\epsilon)$，即可如上取 $\sum_i|a_i|\le1/2$ 的表示，照搬同一有限维构造。因 $B\le2\log L+2\log(2\epsilon)+1$，事先取 $2\log(2\epsilon)+2\le-K$ 即得命题。

## 只检验中央两个位置

由于[消层](bridge.md#中心缺额)只需要比较两个中央位置，还可把例子改成奇函数，使这两个读数不同。保持 $R=\epsilon L$，在实奇多项式上用 $[0,R]$ 的一致范数，令 $D_-(p)$ 为多项式 $p(\mathrm i x)/\mathrm i$ 的第一 Chebyshev 系数。若该范数至多一，则奇性给出 $[-R,R]$ 上相同上界。于是对 $|x|\le1$，
$$
 |p(\mathrm i x)|\le
 \exp\{(2L-1)\operatorname{arsinh}(|x|/R)\}\le e^{2/\epsilon}.
$$
事实上对 $|z|\ge1$ 用最大值原理控制
$z^{-(2L-1)}p(R(z+z^{-1})/2)$，再选 $R(z+z^{-1})/2=\mathrm i x$ 的外根。故 $D_-$ 的范数也只依赖 $\epsilon$。对
$$
 p_j(s)=\sinh((2j+1)\operatorname{arsinh}s)
       =(-1)^j U_{2j+1}(\mathrm i s)/\mathrm i
$$
有 $D_-(p_j)=\mathbf1_{j=0}$。如前取足够小的 $c_K>0$，将 $c_KD_-$ 表成 $[0,R]$ 上总绝对值至多 $1/2$ 的点权 $a_i$。置 $t_i=2\operatorname{arsinh}s_i$，$B=2\operatorname{arsinh}R+1$。每一对本征值按指数 $(B+t_i)/2,(B-t_i)/2$ 排列，取 $M$ 的对应块为
$$
 \operatorname{sgn}(a_i)
 \begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
它是反对称收缩，给出 $f_L(z)=\sum_i a_i\sinh(t_i z)$。故 $f_L(1/2)=-f_L(-1/2)=c_K$，其余同范围的半整数读数为零。缩小 $\epsilon$ 仍得 $q_L/L\le2\log L-K$。这个版本同样只检验算子范数条件。

仅要求 $T$ 的矩阵元严格正仍不足够。先将上式的 $K$ 换成 $K+1$，并令 $c_K<1/2$。固定 $L$ 后把 $T$ 换成 $T+\eta\mathbf1\mathbf1^{\mathsf T}$ 再除以其最大特征值，$b,M$ 保持原值。所涉有限个样本及首态投影对 $\eta\downarrow0$ 连续，可逐 $L$ 取足够小的 $\eta>0$，使每个样本改变量小于 $1/(4L)$ 且 $q_L/L$ 改变量小于一。这样仍有同一端部界、所有样本模至多一和不同的两个中央极限。原来不成立的逐点核支配仍未满足。
