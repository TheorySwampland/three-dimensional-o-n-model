# 消元式中提升一次平移

**条件推导，待复核。** 用[原格消元](actual.md)的 $I,t,a(t),\sigma(t),b,N(t),M(t,z)$ 及等变磁模板。基场 $P$ 伸缩不动且 $\mathcal K_P=\mathcal H_P$。所有标签保留到最后，内部群取足够高阶的二面体群。以下 $L\ge16$，$\nu$ 按需取小。

## 同时移动两端和每个切分

记 $M^Q$ 为将最终外端 $G$ 换成 $Q$，上标 $F_i$ 表将最初内端 $F$ 换成 $F_i=\partial_i F$，即在自身位置单位将整表**同时向正方向平移**的一次导数。上标 $QF_i$ 表同时改动两端；$G_i,Q_i$ 同义。空间导数只改模板系数，不动各层二点分母，不动内部切分。略 $t$ 参数。则在 $|z|\le B^8$，
$$
 \boxed{\quad
   M^{QF_i}(z)(1-C^{-1}M(z/B))
        +M^{Q_i}(z/B)-M^Q(z) C^{-1} M^{G_i}(z/B)
                                      =O(a(t)).
       \quad}                                                      \tag{1}
$$
$Q$ 可取 $G$ 或任意固定光滑外表，亦可再作位置导数。

证明在 $n\le N(t)/4$ 时将 $M_{n0}^Q$ 的**全部**位置以 $R$ 为单位同时平移 $\delta e_i$，包括每份 $C_k$。每个普通磁矩对 $\delta$ 的一阶导数在零点为 $O(1/R)$。事实上平移一格精确不变，二阶导数有界，因为改动第 $s$ 层的一枚磁窗只付 $B^{-s}$ 乘固定模板费用。对逆矩阵应用乘积规则。因此整个导数至多 $C e^{C n}/R$。

把导数落在内外端及第 $s$ 处切分的项分组。落在 $C_s^{-1}$ 的项可直接吸收，其余得到
$$
 \begin{split}
  M_n^{QF_i}(t)+B^{-n}M_n^{Q_i}(t)
   -\sum_{s=1}^{n-1} B^{-s}\big\{&
       M^{QF_i}_{n-s}(t+sb) C(t+sb)^{-1} M_s(t)\\
     &+ M^Q_{n-s}(t+sb) C(t+sb)^{-1} M_s^{G_i}(t)
                   \big\}=O(e^{C n}/R).
 \end{split}
$$
在 $s$ 切开时导数各落在切分的两端，故均有负号，没有对消元残余的壁算子求导。用[实际微分 (1)](actual.md#平滑模板与结论)把 $t+sb$ 改为 $t$，逐系数费用至多
$$
                     C(1+n)^2 B^{-(L-\nu)n}a(t).
$$
此处 $n-s$ 长度在两时刻间合格，且不碰截断。求和乘 $z^n$，$n>N(t)/4$ 的尾项由共同几何上界吸收，故得 (1)。特别取 $Q=G$ 时，后两项合为 $(1-M(z)C^{-1})M^{G_i}(z/B)$。

## 三次中心与右矩阵代入

记 $\mathcal E$ 为 $P$ 的内部不变、全立方不变的实三次层，即[真实标量初级空间](../isolation/resonance.md#维数三的对称子空间)。用[序列算子](memory.md#沿真实轨道变化的算子)
$$
  \mathscr A_{j,t} x=
        \left(\sum_{n\ge1} B^{jn}\widehat M_n(t) C(t)^{-1}x_{n-1},
                          x_0,x_1,\ldots\right)
              \quad(j=3,4).
$$


序列范数 $\sup_{k\ge0}B^{-k}\|x_k\|$。对 $j=3$ 取对称指标。由[中心同构 (3)–(4)](center.md#中间空间的矩阵恰由低能围道给出)取 $V_t,D_*(t)$，未对称化。记
$$
 \begin{gathered}
      U=p_0 V_t,\quad w=C^{-1}U,\quad
             \Lambda=e^{-b D_*},\quad Z_t=B^3\Lambda^{-1},\\
        M\langle Z_t\rangle w=\sum_{n\ge1}\widehat M_n w Z_t^n .
 \end{gathered}
$$
$p_0$ 读第一项。上述同构证明逐字适用，因为[截断与真实谱坐标 (4)–(5)](actual.md#一段访问上的光滑截断)已有范数收敛和逐项微分。特别
$$
 \begin{gathered}
     (V_t)_k=U\Lambda^{-k},\qquad
       M\langle Z_t\rangle w=C w,\qquad
       U=\mathbf g_P|_{\mathcal E}+o(1),\qquad D_*=o(1).
 \end{gathered}
$$
$\mathbf g_P$ 为半径 $L_0$ 的外行态。各有限矩阵均有界，时间导数 $O(a)$。这里 $w$ 为从 $\mathcal E$ 到整份指标空间的矩阵，右代入法不要求 $\Lambda$ 可对角化。

定义带一个极矢量指标的新列
$$
          W_i=-M^{G_i}\langle Z_t\rangle w,\qquad
              (\mathcal W_i)_k=W_i\Lambda^{-k}.
$$
序列算子 $\mathcal W=(\mathcal W_i)_i$ 及其导数仍各为 $O(1),O(a)$。$j=4$ 时取标签与极矢量的联合不变部，$\mathcal W$ 落在其中。


将 (1) 从右作用于 $w$ 并代入 $z=B Z_t$。左边第一项消失，因为在任一左系数后，右因子的原次幂和先作用于 $w$，恰得 $w-C^{-1}M\langle Z_t\rangle w=0$。误差仍为 $O(a)$，由 (1) 的圆周界取系数并用 $\|B Z_t\|\le B^5$ 即可。故
$$
  \boxed{\begin{aligned}
       M^Q\langle B Z_t\rangle(C^{-1}W_i)
                     &=-M^{Q_i}\langle Z_t\rangle w+O(a),\\
       \mathscr A_{4,t}\mathcal W&=\mathcal W\Lambda+O(a).
  \end{aligned}}                                                    \tag{2}
$$
第二行取 $Q=G$ 即得，第一行取 $Q=Q'_j=\partial_j Q'$ 后右侧的主项关于 $i,j$ 对称，因两次平移可交换。

## 基点的归一与旋度

在 $P$，对任意外表 $Q$ 有
$$
                  M^Q(P,B^3)w_P=\mathbf q\,|_{\mathcal E},
$$
$\mathbf q$ 表 $Q$ 的外行态。确实用[换外表 (6)](renew.md#有限矩阵的生成函数)读取 $(1-z/B^3)^{-1}$ 系数，右侧 $\mathbf f_P$ 在相应三次列投影为标准基。故
$$
                   W_{i,P}=L_0^{-1}\,\mathbf g_P P_i|_{\mathcal E}.
                                                                    \tag{3}
$$
这是由于移动全部外腿等于反向移动球心插入，球半径为 $L_0$ 故平移生成元另有 $L_0^{-1}$。由 $\sum_i K_iP_i\ge18$ 在三次层及 $\mathbf g_P$ 在四次层单射，$\mathcal W$ 具有一致有界左逆（$\mathcal E=0$ 时结论空）。


记 $\Pi_{4,t}$ 为 $\mathscr A_{4,t}$ 在一附近的谱投影。对每份外表 $Q$，引入序列上线性读数
$$
       L_t^Q x=\sum_{n\ge1}
                   B^{4n}\widehat M^Q_n(t) C^{-1}x_n,\qquad
       (\mathscr L_t^Q x)_{ij}=L_t^{Q_j}x_i-L_t^{Q_i}x_j .
$$
这里使用的是第 $n$ 项。按 (2)，$\mathscr L_t^Q\mathcal W=O(a)$。存在有限个这样的 $Q$，令 $\mathscr L_t$ 为它们的合并，则
$$
   \boxed{\quad
       \operatorname{dist}(x,\mathcal W\mathcal E)
         \le C\left(\|(1-\Pi_{4,t})x\|+\|\mathscr L_t x\|
                                    +a(t)\|x\|\right).
      \quad}                                                       \tag{4}
$$

事实上在基点的四次中心，序列为常数列 $(\mathbf g_P u_i)_i$，$u_i$ 取全部符合对称性的四次态，由[单位根的首项 (5)–(6)](memory.md#基点的离散谱)。于是 $L_P^{Q_j}$ 在其上正读 $-L_0^{-1}\mathbf q\,P_j u_i$，同上只须取四次根的留数。全部 $\mathscr L_P^Q$ 同时消失即 $P_j u_i=P_i u_j$，按[能量四的旋度恒等式](peak.md#旋度和径向代数)，其核恰是 (3) 的梯度列。在这份有限维空间可选有限个 $Q$ 已有同核。取 $\mathcal W_t$ 一份连续的有界左逆，将 $x$ 减去其在 $\mathcal W_t$ 上的分量。


在左逆的核，$\|(1-\Pi_{4,t})x\|+\|\mathscr L_t x\|$ 一致下控原范数，否则单位反例趋近基点的同一有限维空间，取收敛子列即矛盾。减去的分量在 $\mathscr L_t$ 上只付 $O(a)\|x\|$，在 $1-\Pi_{4,t}$ 上也同样。后一项由 (2) 第二行投至一附近以外，$\mathscr A_{4,t}-1$ 在该补空间有界可逆且 $\Lambda-1=o(1)$ 即得。故有 (4)，没有要求靠近四的各条实际根都由三次层提升。
