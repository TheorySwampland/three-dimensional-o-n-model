# 多起点转动的线性项与并簇修正

研究推导，待复核。沿用[条件符号喷洒](spray.md)，$N=2,3$，$0<s\le1$，固定有限偶周期图。下文在任意给定的 $S\ne\varnothing$ 上用[带表面项的比较律 (6)](spray.md#从外向内揭示)。期望写作 $\widehat E_S$。其给定半径的原 $X$ 符号 FK 图是自由图，随后在每条内边按速率 $r_i r_j$ 独立喷洒。用 $K_i$ 和 $C_i(u)$ 分别表示 $i$ 的原 FK 簇及喷洒至 $u$ 后的簇。记
$$
 \begin{aligned}
   y_i(r)&=\widehat E_S[Y_i\mid r],\\
   \mathcal B_S^u(D)&=\widehat E_S\sum_{i\in S}d_i r_i
                    \mathbf1_{\{C_i(u)\cap D\ne\varnothing\}},
                         \qquad D\subset S .
 \end{aligned}
$$
这里 $d_i$ 是从 $i$ 出 $S$ 的边数，$m_i(S)$ 是去掉表面负项后 $Y+$ 外界的均值。在[外向内揭示 (7)](spray.md#从外向内揭示)中可以保留全部内部喷洒，因而
$$
       \partial_s q_s(D,B)\ge c\,\mathbb E[
             \mathbf1_{\{D\subset S\}}\mathcal B_S^s(D)],
                        \qquad S=A_s^c .                            \tag{1}
$$

## 结论

给 $D$ 任意排序。每个含 $D$ 中点的分量称为有标记，代表取其中排序最前的 $D$ 中点。喷洒边 $ij$ 合并两个不同的有标记分量时，记不再作代表的那个点为 $z$。只保留其中 $z\in K_i\cup K_j$ 的合并，记为 $\mathcal J$。则
$$
 \boxed{\quad
   c\sum_{x\in D}m_x(S)\le
       \mathcal B_S^s(D)
            +\frac C s\widehat E_S\sum_{ij\in\mathcal J}(y_i+y_j).
       \quad}                                                       \tag{2}
$$
特别，令 $W\subset S$，各点在 $W$ 中独立以概率 $1-e^{-h}$ 加入 $D$，$0<h\le1$。用 $\mathbb E_{\rm per}$ 表示从全周期图原零场律抽取半径、原图及喷洒的期望，簇加上标 $\rm per$。有
$$
 \boxed{\quad
 c h\sum_{x\in W}m_x(S)
       \le \mathbb E_D\mathcal B_S^s(D)
        +\frac{C h}s
          \sum_{x\in W}\mathbb E_{\rm per}
             \big[1-e^{-h|(C_x^{\rm per}(s)\cap W)\setminus\{x\}|}\big].
       \quad}                                                       \tag{3}
$$
与[磁窗下界](spray.md#把任意多枚起点放进同一次转动)相比，这里不损失起点和的标准差，但须扣除一次并簇修正。其量级尚不能保证对远离 $S^c$ 的大起点窗仍有非平凡下界。

## 用原图的符号给合并后的簇计数

对 $0\le u\le s$，令
$$
        F_u=\sum_{\text{有标记的 }C(u)}\sigma_{\text{代表}} .
$$
给定自旋，先按符号 FK 条件开边，再加喷洒。每条内边的并图开率是 $1-\exp(-c_{ij}r_i r_j)$，各边条件独立，其中
$$
        c_{ij}=2\beta\mathbf1_{\{\sigma_i=\sigma_j\}}+u
                   =\beta+u+\beta\sigma_i\sigma_j .
$$
对这个条件分布平均 $F_u$ 得全自旋函数 $\overline F_u$。作共同转动 $DX_i=Y_i,\ DY_i=-X_i$。当 $X_x$ 过零时，该点相邻各边的开率归零，因而 $\overline F_u$ 从负侧到正侧的跳量恰是 $2\mathbf1_{x\in D}$。除去 $\sum_{x\in D}\sigma_x$ 后函数连续，分片光滑且导数有界，以下可以逐个符号域分部。记 $\mathcal E_{ij}(u)$ 为 $i,j$ 分属两个不同有标记分量的事件，在此事件上令 $z$ 为假想合并时丢掉代表资格的点。则
$$
 \begin{aligned}
  2\sum_{x\in D}\widehat E_S[\delta(X_x)Y_x]
      &=\sum_i d_i\widehat E_S[
           (\beta X_i+(\beta+s)\sigma_iY_i)F_u]+L_u,\\
  L_u&=\sum_{ij\subset S}\widehat E_S[
         \mathbf1_{\mathcal E_{ij}(u)}
         c_{ij}(\sigma_iY_i r_j+\sigma_jY_j r_i)\sigma_z].
 \end{aligned}                                                       \tag{4}
$$
第二行逐条无向边计一次。确实开边引起的测试变化，仅在两侧各有标记且不同簇时是 $-\sigma_z$，其余为零。对开率求导所得的 $\exp(-c_{ij}r_i r_j)$ 正好是闭边概率，故可直接使用整图中的 $\mathcal E_{ij}(u)$。

式 (4) 左端的 $\delta$ 表示边缘密度乘以给定 $X_x=0$ 的条件均值。在球面先验下该密度在零处为正，加上单点有界作用仍有统一正下界。给定全部半径时，$y_x$ 非负且随半径表不增。因半径格条件，进一步只给定 $r_x$ 后的条件均值仍不增，故零处至少为 $\widehat E_S Y_x\ge m_x(S)$。

给定半径、原 FK 图及所有喷洒状态，每个原簇的符号仍独立公平，且与正交方向独立。于是 $\sigma_i F_u$ 经符号平均，恰为 $K_i$ 中是否有代表的指示，至多为 $C_i(u)$ 是否有标记的指示。按[单点半径补回](spray.md#把任意多枚起点放进同一次转动)，(4) 的表面和至多为 $C\mathcal B_S^u(D)$。而 $c_{ij}\sigma_i\sigma_z$ 的符号平均恰是
$$
           (\beta+u)\mathbf1_{z\in K_i}+\beta\mathbf1_{z\in K_j}.
$$
故 $L_u$ 非负，至多为
$$
    C\sum_{ij\subset S}
       \widehat E_S[
          \mathbf1_{\mathcal E_{ij}(u)}\mathbf1_{\{z\in K_i\cup K_j\}}
                                  (y_i r_j+y_j r_i)] .              \tag{5}
$$

## 把半径补到指数钟的速率

在 (5) 第一项补 $r_i$。给定其余半径、全部原 FK 及喷洒开闭后，$r_i$ 的条件密度相对先验是不减因子乘振幅比一致有界的因子。开边给 $e^{2\beta r_i r_l}-1$ 或 $1-e^{-u r_i r_l}$，其它因子只需单点有界作用。两种簇指示都已给定。只须证明当 $0\le r_i\le1/4$ 时，把 $r_i$ 换成任意 $r'_i\in[1/4,1/2]$ 得 $y'_i\ge c y_i$。如此小半径部分可用该中间区间控制，其余部分直接补。

确实正交块的点半径 $v_i=\sqrt{1-r_i^2}$ 只缩到原值的固定正比例以上。再给定其中 $Y$ 坐标的绝对方向余弦和剩余方向，条件 $Y$ 符号是非负场 Ising。受影响的场和各边强至多共七个，缩小比例有统一正下界。把场接到正鬼点，符号均值的高温展开分子是非负的各 $\tanh J_e$ 多重仿射式，分母也是且只会下降。由 $\tanh(\lambda J)\ge\lambda\tanh J$，$\lambda\in[0,1]$，该符号均值至少保留固定比例。乘回 $Y$ 的绝对值也如此。整合掉这些方向资料时，其概率密度比只受有界的单点作用影响。这就证明了所需的比较，另一个端点同理。

因此 (5) 中可用 $C r_i r_j(y_i+y_j)$ 代替原括号。积分 $u\in[0,s]$，边在 $\mathcal E_{ij}(u)$ 上必还未喷开，条件速率为 $r_i r_j$。用指数钟的补偿公式，该上界积分恰给常数乘 (2) 的合并权之和的期望。表面和用 $\mathcal B_S^u\le\mathcal B_S^s$，得 (2)。

每个丢掉资格的代表至多计一次，必在终图接到了另一枚标记。用 $y_i+y_j\le2$，再按独立标记平均，付出的代价至多为
$$
   2(1-e^{-h})\sum_{x\in W}\widehat E_S
        \big[1-e^{-h|(C_x(s)\cap W)\setminus\{x\}|}\big].
$$
去掉负的表面项，再由[最小半径外界](spray.md#半径的最大外界和最小外界)及符号 FK 的加键比较，可换成全周期原图喷洒。由此得到 (3)。
