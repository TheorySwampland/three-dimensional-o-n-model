# 同号幂降下的全阶 Wick 误差

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。记 $z$ 为单位复自旋，
$$
 G(u-v)=\langle z_u\bar z_v\rangle,\quad
 H_{uv}(x)=\langle z_u z_v\bar z_x^2\rangle,\quad
 X_R=\sum_{Q_R}G,\qquad a_R=X_R/R^3 .
$$
正负各 $k$ 枚磁腿，记 $\mathcal W_k$ 为全部 $k!$ 种异荷配对积之和，$\mathcal M_k$ 为实际矩。格距 $R^{-1}$，每腿有公共单位 $b(1/R)^{-1}\asymp a_R^{-1/2}$，其余权用求和约定。每腿可分别选取

* $Q_{LR}$ 中一点，乘绝对值至多一的常数，所有选取的点标签两两距离至少 $\eta R$；
* $Q_{LR}$ 中逐点绝对值至多 $R^{-3}$ 的复测试，可与其它腿重叠。

其中 $L,\eta>0$ 固定，$Q_r=[-r,r]^3\cap\mathbb Z^3$。存在仅依赖模型的 $\sigma>0$ 使所有 $R\ge2$ 满足
$$
 \boxed{\quad
 |\mathcal W_k-\mathcal M_k|\le
 k!\binom k2 C_{L,\eta}^k E_R,\qquad
 E_R=R^{-2\sigma} X_R^2/R^3 .
 \quad}                                                          \tag{1}
$$
特别是任一非高斯聚点的实现列都满足 $X_R\gtrsim R^{3/2+\sigma}$。对任意两套非负稠密测试和任意格距 $R^{-1},S^{-1}$，[指数双源的首参数](../source.md)满足
$$
        |\Lambda_R(f,g)-\Lambda_S(h,l)|
               \lesssim_L E_R^{1/2}+E_S^{1/2}.                      \tag{2}
$$
可包含反演后避开极点的紧支测试，常数吸收统一的点值上界。这个估计在 $X_R\le R^{3/2+\sigma/2}$ 的尺度给出幂次衰减。它尚不控制非高斯子列之间的差。

## 两路的相遇

对固定标签位置，先去掉公共单位和各腿权。取 $k$ 条独立普通开迹，按匹配 $\pi$ 给定 $i$ 号正腿起点 $u_i$ 和负腿终点 $v_{\pi(i)}$。按[同图合并](../../large-charge/twinwick.md#同图合并)，仅在两路有共同顶点时才需付费。按[单流访问恒等式](../../large-charge/twotrail.md#单点次数与访问概率)，一条开迹从 $u$ 走到 $v$ 并经过 $x$ 的质量恰为 $H_{uv}(x)$，首尾也算。于是
$$
 \begin{aligned}
 0\le \mathcal W_k-\mathcal M_k
 &\le\sum_\pi\sum_{i<j}\left(\prod_{l\ne i,j}G(u_l-v_{\pi(l)})\right)
        \sum_x H_{u_i v_{\pi(i)}}(x)H_{u_j v_{\pi(j)}}(x).        \tag{3}
 \end{aligned}
$$
上式的两端暂用未归一量。先在有限自由盒用该式，右侧分子逐项由 Ginibre 单调性放大到全格，左侧取极限。只用了合并引理，不要求二点已有 $|x|^{-3/2}$ 上界。

## 近一枚腿和远离全部腿

取[全方向同号幂降 (1)](../drift/cone.md)中的指数 $\alpha>0$，置 $D(x)=(1+|x|_\infty)^{-\alpha}$。有
$$
       H_{uv}(x)\lesssim
            [D(x-u)+D(x-v)] G(x-u)G(x-v).                          \tag{4}
$$
由[两尺度界](../../infrared/scale.md)及[反射下界 (5)](../../os/reflection.md#所有尺度的幂次)，任意固定 $A>0$ 有
$$
 \sum_{Q_{AR}}G\lesssim_A X_R,\qquad
 \sum_{Q_{AR}}DG\lesssim_A R^{-\sigma}X_R,\qquad
 \sigma=\min(\alpha/2,1/3).
                                                                    \tag{5}
$$
第二式在 $\sqrt R$ 以内用 $X_{\sqrt R}\lesssim R\lesssim R^{-1/3}X_R$，其余用 $D\lesssim R^{-\alpha/2}$。

恢复各腿权，逐腿取绝对值，暂保留公共单位在外。每一普通边费用至多 $C_{L,\eta}a_R$，由点间距及 (5) 得到。看 (3) 中相遇的四腿。在 $Q_{(2L+2)R}$ 内，一枚稠密腿积分 $G$ 至多 $Ca_R$，积分 $DG$ 至多 $C R^{-\sigma}a_R$。一枚点腿在 $x$ 距它至少 $\eta R/3$ 时同样成立，由[位置比较](../../infrared/scale.md#自由态与两个方向的反射)即可。余下至多一枚点腿，若有，最后对 $x$ 求和用 (5)，与前述费用只差 $R^3$。因 (4) 的两个因子各付一次 $D$，四腿费用至多
$$
                     C_{L,\eta} R^{3-2\sigma} a_R^4 .
$$
外部 $|x|_\infty=tR,\ t>2L+2$，每腿的 $G$ 费用至多 $C_L a_R/t$，因为滑动红外给 $X_{tR}\lesssim t^2 X_R$。两次 $D$ 均至多 $C R^{-\alpha}$。对 $x$ 求和用 $t^{-4}$ 在外部可积，得同一上界。除回 $b(1/R)^{2k}$，即为 (1)。

## 磁窗和有限位点

若某实现列有 $\liminf E_R=0$，进一步取 $E_R\to0$。由 (1)，任意有限个光滑紧支测试的全部复矩均满足 Wick 极限，故该聚点高斯。对非负稠密源，[首参数平方](../pole/mask.md#逐槽有号界)至多等于两正两负的 Wick 亏损之半，这给出 (2)。

在[一次因子多项式](marked.md#一项有限多项式比较)上，换实际矩为同格距的 Wick 配对，所得多项式是以二点作边权的二分匹配生成式。各系数差为 $O_{m,L,\eta}(E_R)$。两边的负根倒数表按次数 $m$ 在零补齐，其首参数差为
$$
                         O_{m,L,\eta}(E_R^{1/m}) .
$$
事实上匹配式也有实根。对非负边权 $w_{ij}$ 的图 $A$ 写
$D_A(s)=\sum_M(-1)^{|M|} s^{|A|-2|M|}\prod_{ij\in M}w_{ij}$，$|A|$ 是顶点数，$M$ 遍历匹配。对 $\operatorname{Im}s>0$，递推
$$
 \frac{D_A(s)}{D_{A-i}(s)}
    =s-\sum_j w_{ij}\frac{D_{A-i-j}(s)}{D_{A-i}(s)}
$$
给比值虚部为正和无零点。取 $|A|=2m$ 后 $D_A(s)$ 正是匹配生成式代入 $-1/s^2$ 再乘 $s^{2m}$。对两种生成式 $P$，多项式 $u^mP(-1/u)$ 均首一，根非负且有统一上界。在一方的最大根处，另一方的绝对值至多 $C_{m,L,\eta}E_R$，故距另一方某根至多 $C'_{m,L,\eta}E_R^{1/m}$，交换两方即可。这里一次因子即使在高斯场上也能有正首参数，故须先扣同格距的匹配式。
