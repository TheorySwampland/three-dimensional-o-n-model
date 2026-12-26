# 固定旧记录改温时的条件能量响应

研究推导，待复核。有限简单图，最大度 $D$。固定有限 $N\ge2$，把坐标分为若干单轴，允许另有一块二维平面，至少有一根单轴。各块记为 $\alpha$，投影为 $X_i^\alpha$，$q_i^\alpha=|X_i^\alpha|^2$。外场有界且在每块内同向非负。比较普通边表 $J,A\in[b_0,b_1]^E$，$0<b_0<b_1$，外场不变，允许 $J\le A$ 或 $J\ge A$。写
$$
  \delta_e=|A_e-J_e|,\qquad \pi_J=\text{真实球面律},\qquad
                 \lambda_J=\mathcal L_{\pi_J}(q).
$$
给定联合长度表，各块方向条件独立。令 $\kappa^q_K$ 为边表 $K$ 的全体条件方向律，$\langle\ \rangle_{K,q}$ 表示其平均。用 $K_-,K_+$ 表示两表中的小者和大者。定义
$$
  C_{ij}^\alpha=X_i^\alpha\cdot X_j^\alpha,\qquad
  d_e^\alpha=\int\big(\langle C_e^\alpha\rangle_{K_+,q}
                -\langle C_e^\alpha\rangle_{K_-,q}\big)\,d\lambda_J(q).
$$
只按 $J$ 的真实记录作平均，允许它是两端中的任一端。下文 $I=D(\lambda_J\Vert\lambda_A)$ 为相对熵，常数只依赖参数范围和 $N,D$。

## 结论

有
$$
 \boxed{\qquad
     c\|\delta\|_2^2+\sum_\alpha\|d^\alpha\|_2^2
                                   \le C I,\qquad
      I\le D(\pi_J\Vert\pi_A)\le C I .
       \qquad}                                                       \tag{1}
$$
若 $Q=\lambda_J(dq)\kappa^q_A$ 是旧记录上的新方向律，则还有
$$
 \boxed{\qquad
      D(Q\Vert\pi_J)+D(\pi_J\Vert Q)
        =\sum_{e,\alpha}\delta_e d_e^\alpha
        \le C\|\delta\|_2\sqrt I .
       \qquad}                                                       \tag{2}
$$
所以方向改温取旧记录时，联合长度本身保留了整根自旋换温熵的固定比例。第二式也控制把方向改强后的律放在相对熵的**第一**位置。只看某一块时对该块的条件律仍有 (2) 的上界，二维块只需保留平面半径。这里不把联合长度的熵上界换成任意单块的边缘熵。

在只分单轴且零场时，(1) 的响应部分也可从[单向移动](shift.md)直接得到。此处处理任意有界度图及同向场，并把活动圆周与单轴放在同一张长度表上。

## 局部得分的熵预算

记
$$
 S_i^\alpha(K,q)=
   \left\langle H_i^\alpha\cdot X_i^\alpha+
            \sum_{e\ni i}K_e C_e^\alpha\right\rangle_{K,q},\qquad
 B_i^\alpha=S_i^\alpha(K_+,q)-S_i^\alpha(K_-,q),\qquad
 b_i^\alpha=\int B_i^\alpha\,d\lambda_J .
$$
普通边及实际场均按其在指数中的权。按 Griffiths 和圆周的和差角展开，$B_i^\alpha,d_e^\alpha$ 非负，包括将 $K_-$ 到 $K_+$ 的线段分解为各边的直接项与各响应项后逐项非负。任一单轴有
$$
        b_i^\alpha\ge c\sum_{e\ni i}\delta_e .                      \tag{3}
$$
只保留直接项，条件两号的二点至少为 $\tanh(b_0\sqrt{q_i^\alpha q_j^\alpha})$，两端同时有固定振幅下界的概率一致为正。

给每个点选一个球面切向量场 $V_i$，乘上只读固定半径内长度表的系数 $v_i$。令
$$
    T_i=\operatorname{div}_i(v_i V_i)+
                 v_i V_i\cdot\left(H_i+\sum_{j\sim i} A_{ij}s_j\right).
$$
以下各处 $\pi_A$ 下给定点外有 $T_i$ 均值为零，且在 $Q$ 上和在把该点按 $\pi_A$ 条件律重抽后的平方均值均有固定上界。此时
$$
                      \sum_i (Q T_i)^2\le C I .                     \tag{4}
$$
确实，按足够多种颜色使同色相异两点不相邻且互不进入对方的系数窗。给定色外，参考律 $\pi_A$ 在同色点条件独立。相对熵链式法则及对乘积参考的超可加性，使同色各点在给定色外后的单点相对熵的期望之和至多 $D(Q\Vert\pi_A)=I$。对一个点，两个条件密度差写成平方根之差乘平方根之和，用 Cauchy 及平方根差的平方积分不超过相对熵，再对色外取均值，即得 (4)。

所需平方均值可直接用局部有界作用。$Q$ 相对 $\pi_A$ 的密度为 $d\lambda_J/d\lambda_A$，只改动固定大小窗时此比值的倍率有统一上下界，因为各条件配分只改变有界作用。故 $Q$ 下的局部密度相对原独立先验也有统一上界。这同样适用于重抽一点后的局部律。

在两块 $\alpha,\gamma$ 之间取 $V_i$ 的这两块为
$(q_i^\gamma X_i^\alpha,-q_i^\alpha X_i^\gamma)$，其它块为零。散度及系数的方向导数只读长度，$Q$ 与 $\pi_J$ 的长度律相同。比较用 $A$ 取 $Q$ 均值及用 $J$ 取原均值的两次分部，得
$$
       |Q T_i|=\left|\int v_i
                 (q_i^\gamma B_i^\alpha-q_i^\alpha B_i^\gamma)
                                                 \,d\lambda_J\right| . \tag{5}
$$
若把 $V_i$ 对所有 $\gamma\ne\alpha$ 求和，(5) 亦按相同方式求和。

## 先分离一根符号轴

令 $\alpha$ 是单轴，$\gamma$ 是任一其它块。取 $\eta\in(0,1/4)$，令 $v_i$ 为所有邻点 $j$ 都有 $q_j^\alpha\ge1-\eta$ 的指示。记这一事件在独立先验下的概率为 $p_i$，固定 $\eta$ 时有一致正下界。则
$$
 \begin{aligned}
 \int v_i q_i^\gamma B_i^\alpha\,d\lambda_J&\ge c p_i b_i^\alpha,\\
 \int v_i q_i^\alpha B_i^\gamma\,d\lambda_J&\le C p_i\sqrt\eta\,b_i^\gamma .
 \end{aligned}                                                       \tag{6}
$$
常数不依赖 $\eta$。固定点及邻点以外的表。对第一行，在中心另限 $q_i^\alpha,q_i^\gamma$ 同时至少 $1/4$。此时第一色的各项均至少是任意原表下的固定倍数。对普通两号均值用 $\cosh,\sinh$ 展开，对号协方差用[两份号](noise.md#任意多枚边的差)的非负展开，触及这些点的耦合因子只须比较 $1,\sinh(2u),\cosh(2u)-1$，场同理。此比较对线段上的每个普通改边都一致。乘实际条件概率即得。

第二行令 $q_j^\gamma\le\eta$ 的邻点改到该块平方至少 $1/4$。触及中心的普通边直接项或响应项至少带一枚邻点振幅。若是中心场的响应，非零展开项同样至少使用一枚中心的普通边。单轴时两份的差在中心是异号变量，孤立的场幂不能补掉它。圆周时是中心的一根正弦，单靠该处场的余弦幂积分为零。圆周响应的其余重数项按[正的重数表](circuit.md#正的重数表)逐项比较。邻点原振幅至多 $\sqrt\eta<1/2$，故除已取出的一枚外其余幂只会有利。单轴用相同的两份展开。只改这些邻点时分母配分之比有界。由邻点同时落于对照区的条件概率下界及原限制的条件概率上界即得第二行。

令 $B=\sum_{\alpha\ {\rm 单轴}}\|b^\alpha\|_2$。有平面时用 $X$ 指该块。由 (4)–(6)，
$$
               B\le C_\eta\sqrt I+
                       C\sqrt\eta\,(B+\|b^X\|_2).                  \tag{7}
$$
无平面则删去末项中的 $\|b^X\|_2$，即可吸收。且 (3) 给 $\|\delta\|_2\le C B$。

## 平面边的积分

现有一块平面，写 $\ell_i=1-q_i^X$，取 $A_i$ 为半径十图球，$\rho=1/(4+1/20)$。令
$$
           v_i=\prod_{x\in A_i}\ell_x^{-\rho},\qquad
           L_i=\int v_i\ell_i B_i^X\,d\lambda_J .
$$
在 (5) 对所有其它块求和。系数可用 $\ell_x+\epsilon$ 截断后送极限，$2\rho<1/2$ 及局部密度界保证 (4) 所需的二阶矩，方向导数的绝对值至多 $2\rho v_i$。每根单轴还有
$$
          \int v_i B_i^\alpha\,d\lambda_J\le C b_i^\alpha .
$$
确实将 $A_i$ 内该色平方均改到内区间，按 (6) 第一行相同的符号比较，原响应至多为任一对照表的固定倍。对照事件的条件概率有下界，$v_i$ 的条件一次矩有上界。因而
$$
                          \|L\|_2\le C(\sqrt I+B).                  \tag{8}
$$

沿 $K(s)=K_-+s\delta$，$0\le s\le1$，令
$$
      H_{ef}(s)=\int\operatorname{Cov}_{K(s),q}(C_e^X,C_f^X)
                                                           \,d\lambda_J ,
      \qquad d=d^X=\int_0^1 H(s)\delta\,ds .
$$
注意这里始终使用旧长度律。所需的是
$$
                 \|d\|_2\le C(\|L\|_2+\|\delta\|_2).                 \tag{9}
$$
说明如何使用[三至五环的降阶](circuit.md#一个环的降阶)。在该页 (2)–(4) 的 $\mu_t$ 中，将平面配分的因子 $1/Z_X(q)$ 改成 $Z_X(J,q)/Z_X(K(s),q)^2$，$Z_Y$ 用原 $J$，普通边的重数因子用 $K(s)$。这是把原记录的正交补长度积分后，再给平面两份方向作展开的式子。改本地半径的配分比仍有界，故 (3)、(4) 以及该页整个 (10) 保留。此处只用该页的确定性转移 (10)，不用其对原记录原作用的方差结论。

对任意非负单位边表 $a$，将 (10) 乘 $a_e\delta_f$ 并求和。因该页的普通能量含边强，除以两个边强至多改变常数。距离至多十的两边直接付 $C\|\delta\|_2$。第一和的普通边项由该页 (3) 和有界重数表原像数，至多
$$
 C_n \sum_i c_i\int v_i\ell_i
       \sum_{g\ni i}K_g(s)\sum_f\delta_f
           \operatorname{Cov}_{K(s),q}(C_g^X,C_f^X)\,d\lambda_J ,
$$
其中 $c_i$ 是距 $i$ 至多十的各边 $a_e$ 之和。把 $s$ 积分，上式由 $B_i^X$ 中的普通响应项支付，至多 $C_n\|L\|_2$。第二和至多 $C(2n+1)^{C_D}16^{-n}\|H(s)\delta\|_2$。积分前保留其形式为同一个局部求和后的表与 $H(s)\delta$ 配对，故积分后可用 $\|d\|_2$ 代替 $\int\|H(s)\delta\|_2 ds$。

若平面有场，[场边与虚拟邻场](circuit.md#同向场)的三类附加项都是条件协方差，一侧的算子范数逐张表有界，另一侧是 $\sum_f\delta_f C_f^X$。故附加量至多 $C_n\sqrt{\delta^\mathsf T H(s)\delta}$，积分后至多 $C_n\sqrt{\delta\cdot d}$。取固定 $n$ 充分大，再用 $a=d/\|d\|_2$，由
$$
       \|d\|_2\le C_n(\|L\|_2+\|\delta\|_2+\sqrt{\delta\cdot d})
                            +\tfrac12\|d\|_2
$$
得 (9)。同一场边协方差界还直接给
$$
                \|b^X\|_2\le C(\|\delta\|_2+\|d\|_2+
                                      \sqrt{\delta\cdot d}) .
$$
于是 $\|b^X\|_2\le C(\sqrt I+B)$，代入 (7) 后取足够小的固定 $\eta$，得 $B+\|b^X\|_2\le C\sqrt I$。特别 (3) 及各响应的非负性给出 (1) 第一项。

## 熵与压强

给定记录，两个方向 Gibbs 律的双向相对熵之和正是作用差在两端的均值差。积分即得 (2)，并且
$$
             D(\pi_J\Vert\pi_A)=I+D(\pi_J\Vert Q).
$$
由 $\|\delta\|_2\le C\sqrt I$ 得 (1) 末项。

例如取三维偶周期图，$J_e=\beta,A_e=\beta+s$，外场齐次固定或零。记 $p_L$ 为真实每点压强，$F_{\beta,L}(v)$ 为按 $\beta$ 的记录抽样、在 $v$ 读任一块条件方向配分的每点对数均值。由 (1)–(2)，
$$
 \boxed{\quad
     |F_{\beta,L}'(\beta+s)-F_{\beta,L}'(\beta)|^2
         \le C\big[p_L(\beta+s)-p_L(\beta)-s p_L'(\beta)\big] .
       \quad}                                                       \tag{10}
$$
这里的导数是对改动后的方向温度。右边是真实压强的缺口，既可在任一正紧区间对 $\beta$ 积分得到 $O(s^2)$，也可在真实体压强有二阶展开的点先取体极限上界再令 $s\to0$，此时同样为 $O_\beta(s^2)$。第二种说法只需真实压强收敛及凸函数在极限可微点的斜率收敛。在没有二阶展开处不主张同一个二次上界。这里控制了条件能量曲线，尚未把原记录上的增强磁化转到新记录。
