# 无须谱层不分裂的真实能量矩阵斜率

**条件定理，研究推导待复核。** 取[径向资料距离](magnet.md)中的共同磁维数 $\Delta$ 紧不动场族。以下允许割线两端一起移动。与[单一根的高谱条件](level.md)相比，输入改为一份统一的径向负阶距离上界。允许任意有限数目的目标能级在邻近场中合并或分裂，甚至允许来自非磁物理特征标的额外磁态出现。

## 结论

令 $P_i,Q_i\to P$，$h_i>0$ 趋零，假设对某一固定整数 $m\ge6$，
$$
       d_m^\circ(P_i,Q_i)\le C h_i,\qquad
       \frac{\mathbf E_{Q_i}F-\mathbf E_{P_i}F}{h_i}
                         \longrightarrow\mathcal V_P(A)(F)         \tag{1}
$$
对每个单项内各窗互离的固定光滑磁多项式 $F$ 成立。$A$ 是[维三对称初级](../isolation/resonance.md#维数三的对称子空间)，$\mathcal V_P(A)$ 用[分离二点单位](../isolation/continuum.md#结论与输入)。因共同 $\Delta$，$\lambda_A=0$。第一项也可用 $d_m$ 或[逐带匹配](gauge.md#带的匹配约定)的 $\gamma_m$。

固定 $P$ 的磁径向能级 $E$，选实正交基 $B_1,\ldots,B_k$。每个 $B_j$ 取单位球内的实磁多项式 $F_j$，其在 $[0,E]$ 带的投影为 $B_j$。要求单项式中各窗的半径区间严格有序、避开零和单位球面。按[有序磁词稠密](../stress/radial.md#截能生成元)，或[单个能带选基](gauge.md#用有限个磁词选每个带的基)，可用固定词线性组合精确取得这一投影。取有界小区间 $I$，包含 $E$ 而闭包同 $P$ 的**完整物理谱**只在 $E$ 相交，边界避开完整谱。记相邻场 $R$ 的磁能量为 $D_R$，取
$$
 \begin{aligned}
       V_R e_j &=\mathbf1_I(D_R)[F_j]_R,\qquad G_R=V_R^* V_R,\\
       L_R &=G_R^{-1/2} V_R^*(D_R-E)V_R G_R^{-1/2}.
 \end{aligned}
$$
$G_R$ 在所用的充分邻近端可逆。$L_R$ 是在一份实际 $k$ 维正交制备上的中心化能量矩阵，允许 $I$ 的整带维数大于 $k$。则
$$
 \boxed{\qquad
        \frac{L_{Q_i}-L_{P_i}}{h_i}\longrightarrow
                   -\mathcal B_E(A),\qquad
      \mathcal B_E(A)_{ab}=
        \int_{S^2}\langle B_b(0)\,A(\omega)\,B_a(\infty)\rangle_P
                                                               \,d\omega .
          \qquad}                                                   \tag{2}
$$
特别，若 $P_i=P$ 且 $I$ 没有额外磁秩，则邻近根按重数的斜率就是 $-\mathcal B_E(A)$ 的有序本征值。若两端在 $I$ 内均只有一个不同能级，即便重数增加，该球面平均也必为标量矩阵。若该根在两端数值相同，则整层矩阵为零。以上 $E$ 可以任意选取，无须只在三层测试。

## 统一的频率界

对固定表的一对端点记
$$
           \mu_R(p)=\langle[F_a]_R,p(D_R)[F_b]_R\rangle .
$$
由每份词的内外严格余量，有 $\sigma>0$ 使
$$
       \|\mu_\bullet(e^{-z\lambda})\|_*
                         \le C(1+|z|)\qquad(\Re z\ge-\sigma).
                                                                    \tag{3}
$$
左边取[负阶距离上的一致和 Lipschitz 范数](magnet.md#两侧任意负阶)。确实两端点均为[有序球面磁词](magnet.md#正径向隙是普通磁矩)的紧窗积分，中间原有正热隙，统一减掉 $\sigma$ 仍有余量。该页 (2) 直接给出 (3)。反射后的坐标及窗权不随 $R$ 改变。每个这样的 $\mu_\bullet(e^{-z\lambda})$ 也在[普通磁矩的闭线性包](readout.md#严格半径的任意固定频率试验)内。

因此对 Schwartz 函数 $p$，
$$
       \|\mu_\bullet(p)\|_*
              \le C\int_{\mathbb R}(1+|t|)\,|\widehat p(t)|\,dt ,
                                                                    \tag{4}
$$
且仍在该闭线性包，只需对 (3) 取 $z=it$ 作 Fourier 积分。于是 $\mu_{Q_i}-\mu_{P_i}$ 除以 $h_i$ 在每个固定 $p$ 上有极限 $\mathcal T(p)$，并按右端有共同界。这一步只用 (1) 右侧的存在性，尚未使用变分公式。

## 每枚谱点只保留一次导数

极限分布 $\mathcal T$ 支在 $P$ 的完整物理谱中。若 $p$ 紧支且离开该谱，则[全物理带连续](physical.md#结论)保证相邻两场最终都在此无谱。该谱局部有限，故只需一枚点上的描述。在只含一枚物理根 $u$ 的开片中，
$$
                       \mathcal T(p)=a_u p(u)+b_u p'(u) .          \tag{5}
$$
给直接证明。若 $p(u)=p'(u)=0$，用一份在零附近为一的紧支光滑窗 $\chi$ 乘 $p$，取宽度 $\delta$、中心 $u$。分布值不变。将乘积写成 $\delta^2 f_\delta((\lambda-u)/\delta)$，$f_\delta$ 在固定紧集内各阶导数一致有界。由 (4)，分布值至多 $C\delta$，令 $\delta\downarrow0$ 得零。用两枚指定一阶数据的窗即得 (5)。这避免了在两端变化或相邻场多重分裂时猜测有无二阶点分布。

对 $u=E$ 取一份在 $E$ 附近等于一、严格支在 $I$ 中的光滑窗 $\psi$。对所用两端场及极限场，在充分大 $i$ 时 $\mathbf1_I(D)$ 均可用 $\psi(D)$ 代替。$G_R\to1$ 由普通谱矩连续性及 $[0,E]$ 上的选基给出，且 $G_{Q_i}-G_{P_i}=O(h_i)$ 由 (4)。取 $p(\lambda)=(\lambda-E)\psi(\lambda)$，有
$$
      \frac{V_{Q_i}^*(D_{Q_i}-E)V_{Q_i}
            -V_{P_i}^*(D_{P_i}-E)V_{P_i}}{h_i}
                         \longrightarrow (b_E^{ab})_{ab} .         \tag{6}
$$
两个中心化矩阵本身均趋于零。故两侧插入各自 $G_R^{-1/2}$ 不改 (6) 的极限，因为逆平方根在恒等附近 Lipschitz。

## 用长隙识别系数

固定充分小的 $\delta>0$，使 $[E,E+3\delta]$ 无其它完整物理根。在 $[0,E+\delta]$ 内将每个完整物理根各留一片，逐片用 (5)。对 $n\ge1$，高于这些片的 $e^{-n\lambda}$ 余项可用在 $\lambda\le E+\delta$ 为零、在 $\lambda\ge E+2\delta$ 为一的固定光滑截止乘上 $e^{-n\lambda}$。各片之间的空档不影响分布值。由 (4) 在四阶导数的一阶范数上估计，得到
$$
           \mathcal T(e^{-n\lambda})
            =\sum_{u\le E} e^{-nu}(a_u-nb_u)
                           +O((1+n)^4e^{-n(E+\delta)}) .           \tag{7}
$$
这里和式按完整物理根，左边约定在负轴远处先截断；磁谱非负，截法不改结果。作为副产物，(4) 也给出[高谱条件 (3)](level.md#一枚持续的能级)的指数余量，允许两场同动。

按 (1)，(7) 左边就是 $P$ 中的真实积分响应。两端最低分量精确为 $B_a,B_b$，故由[同能量端的对数首项 (3)](ratio.md#两个不同能量端点的常数项)，
$$
                    \mathcal T(e^{-n\lambda})=
                       e^{-nE}\big(n\mathcal B_E(A)_{ab}+O(1)\big).
$$
将 (7) 中低于 $E$ 的指数由低到高比较，其常数项和一次项必全为零；在 $E$ 比较一次项得 $b_E^{ab}=-\mathcal B_E(A)_{ab}$。结合 (6) 即得 (2)。全程只用普通磁矩割线、统一负阶距离及每个极限带的有限性，没有先对邻场高谱作求导或排除额外磁层。
