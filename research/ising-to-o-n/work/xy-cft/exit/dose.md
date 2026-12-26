# 贴边有限表的定量增量

**研究推导，待复核。** 使用[贴边真外部](../isolation/whitney.md)、[体积窗压强](../screen/tail.md)及[有限秩分层](../isolation/packet.md)的假设，特别是标准柱曲率一致有界。下文加强[缩短阶段](phase.md)的增长部分，允许空环条件按阶段数有一定的多项式损失。所需的空环联合小量本身仍待证明。

## 同一份报告的全部进度

令 $\nu=3/\Delta$，$\lambda=1/(\nu-1)=\Delta/(3-\Delta)$。在一枚父胞 $D$ 内，用 $\Xi_D$ 表固定维数的自然单位信号。对给定紧贴该胞的全部真外部 $\mathcal E$，有
$$
                  \mathbb E[e^{c|\Xi_D|^\nu}\mid\mathcal E]\le C .
                                                                    \tag{1}
$$
事实上在单位胞的 Whitney 分解中，边长 $r$ 的小片离边界至少同阶。将该片的信号写作 $r^{3-\Delta}X_r$。任一实窗的两种符号在给定外部后的线性指数，均可先用[对齐与真角增压](pinning.md#两副本的增边)换为正上盖窗的自由指数乘固定常数。右边由[强场上界 (4)](../screen/tail.md#尺度分片的上界)及缩放，给
$$
              \log\mathbb E[e^{t X_r}\mid\mathcal E]
                                  \le C(1+|t|^{3/(3-\Delta)}).
$$
取该片的标准常数窗作上盖即可对形状一致，参看[贴边分片](../isolation/whitney.md#分片)。优化得到小片各自的 (1)。所有 $r^{3-\Delta}$ 的和一致有界，以对应归一权用 Jensen，再按固定维数合并即得 (1)。

在[跨级报告的压缩](../isolation/packet.md#跨级的混合时刻)中，本胞基线为 $Z_D$，本级本胞新增精度从零连续增到全部 $Q_{j,D}$。除去 $Q_{j,D}$ 的确定尺度并限制到它的像，新增的标准布朗观测可写为
$$
               U_D(u)=u B_D\Xi_D+W_D(u),\qquad
                      0\le u\le1,\quad\|B_D\|\le C_0 .
$$
若分成 $K$ 个阶段，按本胞实际已更新比例把各段串起来即可，$W_D$ 仍是一条标准布朗运动。各前沿的本胞似然统一写成
$$
                  \exp(z\cdot\Xi_D-\tfrac12\Xi_D^\top M\Xi_D),
      \qquad 0\preceq M\preceq C I,\quad
      |z|\le C(|Z_D|+|U_D(u)|).
$$
在这里不用 $U_D(u)/\sqrt u$，避免零端的布朗震荡。给定其余胞当前的有效观测，(1) 仍成立。分母用 Jensen 以 $e^{-C(1+|z|)}$ 作下界，分子在 $|\Xi_D|\ge B(1+|z|^{1/(\nu-1)})$ 的部分用 (1) 作尾估计。取 $B$ 充分大，此处 $|z||\Xi_D|+C(1+|z|)\le(c/2)|\Xi_D|^\nu$。对所有前沿同时有
$$
          1+\langle|\Xi_D|^2\rangle
              \le C\big(1+|Z_D|^{2\lambda}
                        +|\Xi_D|^{2\lambda}
                        +\sup_{u\in[0,1]}|W_D(u)|^{2\lambda}\big)
                      =:\mathcal U_D .                            \tag{2}
$$
这里每级内的排列已经固定。有限表的后验矩对新增精度和观测值连续，故可先在可数稠密进度上使用 (1)。

每一原级最多各取每胞一次，跨级可任意取。对任一这类集合 $S$，
$$
           \log\mathbb E\exp\left(c'\sum_{D\in S}
                                      \mathcal U_D^{1/\lambda}\right)
                                           \le C|S| .              \tag{3}
$$
基线 $Z_D$ 和实际 $\Xi_D$ 的平方和用[有限秩局部乘积 (6)](../isolation/packet.md#跨级的混合时刻)及其证明。布朗运动最大值用通常高斯尾，它们在不同本胞增量上相互独立。基线与增量之间只用 Hölder。因此 $\mathcal U_D$ 不用随每次出发和到达的时刻重新选取。

## 对短阶段的次数

取 $K$ 个短阶段及一条到达串，记总步数 $L$。按[非恒等项](phase.md#容许逐胞损失任意小的数)，除去跨胞的归一部分 $b_{s,i}\le1$，每步从 $E$ 到 $D$ 至多付
$$
          F_{s,i}\le e^{C\mathcal U_D/K}
                              \frac C K\sqrt{\mathcal U_D\mathcal U_E}.
$$
每个原级的每个父胞计作出发或到达的总次数至多 $4K$。写
$\sigma=1-\lambda=(3-2\Delta)/(3-\Delta)$。对 $x\ge0$、任意小的 $\epsilon>0$ 有
$$
           \frac{x}{K}\le C_\epsilon K^{-\sigma}
                               e^{\epsilon x^{1/\lambda}/K},\qquad
           \frac{C x}{K}\le C_\epsilon'/K+
                                      \epsilon x^{1/\lambda}/K.
$$
第一式令 $u=x/K^\lambda$ 即得。任给固定 $p$，选 $\epsilon$ 充分小，按出现次数配合 (3) 得
$$
            \left\|\prod_{s,i}F_{s,i}\right\|_{2p}
                                \le (C_p K^{-\sigma})^L .          \tag{4}
$$
在 (3) 中只要取实际出现的不同父胞，数目至多 $2L$。常数不依赖 $K$。进度、排列均可先固定。

因此在[短阶段空环检验 (1)](phase.md#顺序和条件)中若几何与 $\epsilon$ 一致，而
$$
                           C_1=C_1(K)=o(K^{2p\sigma}),
$$
仍可取固定充分大的 $K$ 完成求和。在 $1/2<\Delta<3/4$ 下 $\sigma>2/3$。若检验的最小半径随 $K$ 改变，还需把对应的选环损失一并计入此小量。
