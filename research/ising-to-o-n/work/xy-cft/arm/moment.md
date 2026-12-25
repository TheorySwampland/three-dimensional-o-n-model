# 条件磁张量的阶乘增益

**研究推导，待复核。** 采用[严格次二次增压](power.md)的非零全列前提及 $\Delta<3/4$。取固定有界盒 $D$，以 $a=1/R$，$\phi=s_i/a_R$ 在各格胞上常值，$U_i=a^{3/2}s_i/a_R$ 为正交格胞坐标。以下所有张量都包含两个实颜色。概率空间与实 $L^2(D)$ 值的坐标张量分开记范数。允许将区域放大到整格胞。

## 全阶与报告

有 $\epsilon>0$ 使得
$$
          \left\|\mathbb E U^{\otimes n}\right\|_{\rm HS}
                      \le C_D^n (n!)^{1/2-\epsilon} .                \tag{1}
$$
这给出了[外预测紧性](../../ising-iii/compact.md#结论及输入)使用的严格阶乘增益。每个固定阶的强收敛也由下述证明中的一致可积性与分离收敛得到。

给出报告 $b=LU+Z$，$Z$ 为独立标准高斯，$L^{\mathsf T}L\preceq TI$，$T$ 固定。模型报告律相对纯噪声 $\gamma$ 的密度记作 $p$。所有固定的正负幂都有一致界。若实际代入的 $b$ 服从 $Q$，$\|dQ/d\gamma\|_{1+\eta}\le C$，则对每个固定 $j\ge1$，
$$
    \left\|\ \left\|\mathbb E_{\rm mod}
                     [U^{\otimes n}\mid b]\right\|_{\rm HS}
                 \right\|_{L^j(Q)}
                       \le C_{D,T,j,\eta}^n (n!)^{1/2-\epsilon},
                                    \qquad n\ge1 .                    \tag{2}
$$
因此在任一固定有界区读任意更多的固定精度报告，模型条件密度有对 $Q$ 和新增纯噪声的任意固定正负矩。这里不必缩小新增报告的区域。

**证明。** 将 $\mathbb E U^{\otimes n}$ 写成格胞常值核 $S_n=\mathbb E\phi^{\otimes n}$。每项均非负。把全部颜色与位置积分，可用含 $D$ 的固定倍立方体同向磁窗的 $n$ 阶绝对矩。由[磁窗矩 (3)](power.md#结果)，
$$
       \|S_n\|_1\le C_D^n(n!)^{1/2-\epsilon_0}
$$
对某个 $\epsilon_0>0$ 成立。选 $r>2$ 使 $2\Delta r<3$。由二点正则变化，归一二点核在 $L^r(D^2)$ 一致有界。逐项用[同色 Wick 上界](../../os/cluster.md#分量不等式)，每个配对中各对的积分独立，得到
$$
              \|S_n\|_r\le C_D^n\sqrt{n!}.
$$
在 $1$ 和 $r$ 之间插值得 (1)。对每阶使用分离点收敛并去掉零测的对角集合，得到强 $L^2$ 收敛。

记 $N_n(b)=p(b)\mathbb E_{\rm mod}[U^{\otimes n}\mid b]$。其关于报告的第 $m$ 阶 Hermite 投影在 $L^2(\gamma;\mathrm{HS})$ 中至多为
$$
       \frac{T^{m/2}}{\sqrt{m!}}
            \left\|\mathbb E U^{\otimes(n+m)}\right\|_{\rm HS}
      \le  C_D^n(n!)^{1/2-\epsilon}
              \frac{(C_D\sqrt T)^m}{(m!)^\epsilon}.
$$
这里用 $\binom{n+m}{n}\le2^{n+m}$。对任意 $q\ge2$ 用高斯超收缩，代价 $(q-1)^{m/2}$，向量版由各坐标二次和与 Minkowski 得到。逐阶相加可取全部 $T<\infty$。特别 $n=0$ 给 $p$ 的所有正矩，负矩由[整盒负矩](report.md#整盒报告的负矩)给出。除以 $p$ 再用 Hölder 即得 (2)。追加报告时用同一论证控制联合与边缘密度的正负幂，再对两者的比应用 Hölder。

## 指定的格点

对任意 $i_1,\ldots,i_k\in D$，包括重合情形，取任意实颜色。用物理自旋单位写
$$
 H=\prod_{l=1}^k s_{i_l}^{c_l},\qquad
 d_l=\max\left(1,\min\left(R,\min_{m\ne l}|i_l-i_m|_\infty\right)\right).
$$
则在相同的报告条件下，
$$
     \boxed{\qquad
       \|\mathbb E_{\rm mod}[H\mid b]\|_{L^j(Q)}
               \le C^k\sqrt{k!}\prod_{l=1}^k a_{d_l}.
            \qquad}                                                 \tag{3}
$$
$D$ 包含所有指定点与报告位置，无需两者分离。常数依赖 $D,T,j$ 和 $Q$ 的密度界。特别，单点在匹配与错配下均有全部固定高矩的正确幂次。

为证 (3)，估计 $p\mathbb E_{\rm mod}[H\mid b]$ 的各阶 Hermite 项。估计 $\mathbb E[H U^{\otimes n}]$ 时，先在实颜色配对中只抽触及指定点的路径。其余 $n-m$ 枚报告腿保留完整原矩，其中 $m$ 为配到报告腿的指定点数。此处可先放宽所有报告腿的颜色，逐位置把余图矩放大为同数第一色腿的原图矩。确实，余图上每个允许的同色配对也能在全第一色中出现，各路径系数不变，随后用 Ginibre 恢复振幅。颜色求和至多增加常数的 $n$ 次幂。

指定点互配时，费用 $G(i_l,i_u)\le C a_{d_l}a_{d_u}$。指定点配到报告腿时，按该腿的平方和付
$$
     \left(\sum_{i\in D} a^3G(i_l,i)^2/a_R^2\right)^{1/2}
                           \le C_D a_R\le C_D' a_{d_l}.
$$
这里仍用严格 $\Delta<3/4$。余腿用 (1)，故各阶二范数在去掉 $C^{n+k}\prod_l a_{d_l}$ 后至多为
$$
  \sum_{m=0}^{\min(k,n)}
   \binom{k}{m}\sqrt{(k-m)!}
       \frac{n!}{(n-m)!}
       \frac{((n-m)!)^{1/2-\epsilon}}{\sqrt{n!}}
   \le \sqrt{k!}\sum_{m=0}^{\min(k,n)}
       \sqrt{\binom{k}{m}\binom{n}{m}}\,((n-m)!)^{-\epsilon}.
$$
超收缩后按 $n-m$ 求和，$m\le k$，再用密度的正负矩即得 (3)。这条逐点估计仍有 $\sqrt{k!}$，需要控制很多点时可直接采用保留阶乘增益的整体平方和 (2)。

以上结论的常数不一致于任意大的宏观观测区或精度，因而不能直接送精度至无穷得到全部真外壳的预测矩。
