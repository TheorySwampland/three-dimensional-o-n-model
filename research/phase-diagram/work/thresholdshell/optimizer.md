# 同一弱层的所有活动键同时具有同一个有号负斜率

研究推导，待复核。三维最近邻零场 XY，假设 $\beta_\chi<\beta<\beta_c$。沿用[几何子层](../solid/onset.md#每次把子层数加倍)，允许只在一份子层中各键独立取值。这样可在**所有**实际有速度的键上同时保留有号混合导数之和。所得等式也给一个对称矩阵的正特征向量，不要求该矩阵逐项非负。

## 结论

取[子层构造](../solid/onset.md#结论)的指数 $p,\alpha$、参数 $\sigma$、无界尺度 $R$、自由盒 $Q_{4R}$、两点 $x=0,y=Re_1$。中间的例外深度仍分成互不重叠的第 $k/2$ 级子层，记第 $j$ 份的全部例外穿边为 $D_j$。有 $\epsilon\to0$、$\epsilon\gtrsim1/\log R$。非例外键取 $\beta$，例外键除一份 $D=D_j$ 外逐份取 $\sigma$ 或 $\sigma+\epsilon$。在 $D$ 中，各键可取不同强度，均在
$$
               [a,b]=[\sigma-2\epsilon,\sigma+\epsilon].
$$
令 $F=G_J(x,y)$，$F_+$ 是将 $D$ 全换成 $b$ 后的点积，$h_i=\partial_{J_i}F$，$M_{ij}=-\partial_{J_i}\partial_{J_j} F$。任取光滑函数 $w:[a,b]\to[0,1]$，两端为零，内点严格正，在 $[\sigma-\epsilon,\sigma]$ 上等于一，$|w'|\le C/\epsilon$，常数固定。记
$$
        w_i=w(J_i),\qquad I=\{i\in D:w_i>0\},\qquad
                 H=\sum_{i\in D} w_i h_i.
$$
则可以取键强和实数 $L$，使某个固定 $\lambda>0$ 下，写 $q=R^{-\lambda}$，有
$$
 \boxed{\begin{aligned}
    &F\ge (1-q^2)F_+\ge R^{-C},\qquad q^4 F_+\le H\le q F_+,\\
    &L\ge \frac{\lambda\log R}{4\epsilon},\qquad
      \sum_{j\in I}w_j M_{ij}=(L+w'(J_i))h_i\qquad(i\in I).
 \end{aligned}}                                                      \tag{1}
$$
每个 $h_i>0$。确实任一例外穿边都位于某条从 $x$ 到 $y$ 的简单格路上，沿路取重数一，其余取零，用[定向均值平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#问题与结果)即可。

在内点用 $dJ_i/dz_i=w_i$ 作局部参数，记 $m_i=\partial_{z_i}F=w_i h_i$。则
$$
       \sum_{j\in I}(-\partial_{z_i}\partial_{z_j}F)=L m_i .
$$
即 $-\operatorname{diag}(m)^{-1/2}\nabla_z^2 F\operatorname{diag}(m)^{-1/2}$ 以 $(\sqrt{m_i})_{i\in I}$ 为特征向量，特征值 $L$。此外，在 $\sum_{i\in I}m_i v_i=0$ 的整个切空间有
$$
        v^{\mathsf T}(\nabla_z^2 H+L\nabla_z^2 F)v\le0 .             \tag{2}
$$
这里的 $H$ 也用当前 $z$ 计算，即 $\sum_i\partial_{z_i}F$。以上保留了同一张图的全部符号。原来的[超对数亏量](../solid/onset.md#匹配及亏量)只须取某一条接收键，而这里约束一整组键。代价是子层内不再横向均匀。

## 先让整个上段的点积变化很小

用[子层的上下比较 (7)、(8)](../solid/onset.md#只调一个较小的子层)，$R=W_k^4$，$\delta=\log_A 2$，子层数为 $2^{k/2}\asymp R^{\delta/8}$。取 $\lambda=\delta/40$。可选 $\epsilon\downarrow0$、$\epsilon\ge1/k$，使任何单独一份的例外边全取 $\sigma-\epsilon$、其它边任意不超过 $\beta$ 时，点积至多是全部例外边取 $\sigma$ 时的 $R^{-2}$ 倍。此处用该文 (8) 对任意一份的统一上界。$k$ 充分大时 $a>1/20$、$b<\beta$。

把所有例外键先取 $b$，再按任意次序逐份降到 $\sigma$。全程 $\log F$ 的总下降至多 $C\log R$，因为末值有[固定幂下界 (7)](../solid/onset.md#只调一个较小的子层)。故有一份 $D$ 使这一步 $\log F$ 的下降至多 $C(\log R)R^{-\delta/8}\le q^4$。固定其它各份在此步的值，写 $f(s)$ 为 $D$ 全取 $s$ 时的点积。于是
$$
            f(\sigma)\ge(1-q^4)F_+,\qquad
            f(\sigma-\epsilon)\le R^{-2}F_+ .
                                                                    \tag{3}
$$
这里不需要事先假定 $f'(b)$ 小。只要所有候选层共同从 $b$ 走到 $\sigma$ 仍有幂次下界即可。

## 固定点积损失的最优速度

写 $t(J)=F_+-F(J)$，只变 $D$ 中的键。对 $0\le u\le q^2 F_+$，取
$$
                V(u)=\max_{J\in[a,b]^D:\ t(J)\le u} H(J).
$$
$V$ 不减，$V(0)=0$，且 $u>0$ 时 $V(u)>0$，由 $h_i>0$ 及接近 $b$ 的齐次键表即可。每个 $R$ 固定后 $V$ 是 Lipschitz 的，常数允许依赖 $R$。确实紧立方体上有 $\min_{J,i\in D} h_i>0$。从 $u'$ 的最优表逐坐标增大键强，直至 $t\le u<u'$，所走总长至多是 $(u'-u)/\min h_i$，而 $H$ 在该立方体上有界导数。

由 (3)，齐次路径上损失从 $q^3 F_+$ 增大到 $q^2 F_+$ 的一段在 $[\sigma-\epsilon,\sigma]$ 内，且 $w=1$。故
$$
                   \int_{q^3 F_+}^{q^2 F_+}\frac{du}{V(u)}
                                 \le\epsilon .                      \tag{4}
$$
取 $L_0=\lambda\log R/(4\epsilon)$。若在 $q^4F_+\le V\le qF_+$ 的每一可微点都有 $V'<L_0$，则绝对连续性给出
$$
                     V(u)\le q^4F_++L_0 u
                      \qquad (0\le u\le q^2 F_+).
$$
事实上先积分到首次达到上门槛为止，而 $L_0=O(\log^2 R)$ 使右侧达不到上门槛。代回 (4)，积分至少为 $\log(1/q)/(2L_0)=2\epsilon$，矛盾。

于是可取区间内点 $u$ 使 $L=V'(u)\ge L_0$ 且 $q^4F_+\le V(u)\le qF_+$。任取最优表，必有 $t(J)=u$，否则在 $u$ 左侧 $V$ 已常值。函数 $H(J')-V(t(J'))$ 在该表取局部最大值零。对每个活动坐标微分得
$$
                     \partial_{J_i}H=-L h_i ,
$$
即 (1)。用 $z$ 坐标，沿任一内点坐标中保持 $F$ 不变的光滑曲线，$H$ 也在该点取局部最大值。因 $\nabla_z F\ne0$，切空间每个向量均可作这种曲线的速度，二阶求导并消去曲线加速度即得 (2)。

## 同时限制各行的正部

置 $K_{ij}=w_j(M_{ij})_+/h_i$，$r_i=\sum_{j\in I}K_{ij}$。由 (1)，所有 $r_i\ge (1-O(1/\log R))L$。矩阵 $P_{ij}=K_{ij}/r_i$ 是转移概率，平稳权 $\pi_i=m_i r_i/\sum_j m_j r_j$ 满足细致平衡，因 $m_iK_{ij}=w_iw_j(M_{ij})_+$。由[平方预算 (1)](deficit.md#沿所有非负表一起降低)及各键强度下界，
$$
       \sum_j K_{ij}^2\le C\log(1/h_i),\qquad
             \sum_i\pi_i\sum_j P_{ij}^2\le C\,\frac{\log R}{L^2}.    \tag{5}
$$
第二式中，分子求和用 $r_i\ge L/2$，分母至少 $LH/2$。再用 $m_i\le h_i$ 及熵界
$\sum_i m_i\log(1/h_i)\le H\log(|I|/H)\lesssim H\log R$。
对给定 $i$，最后这一步也可直接限于 $h_i\ge R^{-C'}$ 的行，此时 $\sum_j P_{ij}^2\lesssim_{C'}(\log R)/L^2$。

特别按平稳权取行，在每一行可任意指定 $o(L^2/\log R)$ 条列键，落在这些列中的平均转移概率仍为 $o(1)$。这限制了由取正部得到的转移，尚需利用 (1) 中保留的负项或 (2) 的三阶限制来排除这样的矩阵。
