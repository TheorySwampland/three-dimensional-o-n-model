# 给定纵色后的径向横色白表

**原格推导，待复核。** 三维临界最近邻零场自由 XY。给定实际的逐点第一色高斯表，以下在横向按二进环选择附加精度。全部精度可以依据已给的报告调整，调整因子有各固定阶矩，任一档都可按预给的大概率保留固定比例。由[分块重叠](bands.md)得到给定纵色后统一成立的正负密度矩，只按环数指数增长。

## 环上的条件二点

记 $R_j=2^j R_0$，$0\le j<J$，$R_0\ge1$ 为整数。记
$$
             A_j=Q_{2R_j}\setminus Q_{R_j-1}.
$$
相邻壳上若有同一格点，按较小编号归属。$g_l,a_l,X_l$ 如[局部预测](posterior.md)和[大阶尾](intense.md)。采用全格自由态，或完整保留全部环带及各自 $R_j/4$ 邻域的有限自由原格子图。给一份有限的逐点纵向报告 $D$，每处是第一色 $X_x$ 加独立高斯，等价写成 $\sqrt{v_x} X_x+N_x$。要求在每环的 $R_j/4$ 邻域内 $v_x\le C_0/X_{R_j}$，其它位置可有任意强度。

令 $0\le w_x\le C_0/X_{R_j}$ 于 $A_j$，只在这些环带给非零权，事先确定。写
$$
      \Gamma_{xy}=E[Y_xY_y\mid D],\qquad
      K_{ij}=\left(\sum_{x\in A_i,y\in A_j}
                         w_x w_y\Gamma_{xy}^2\right)^{1/2}.
$$
则对任意 $p\ge2$，
$$
           \boxed{\qquad
               \|K_{ij}\|_p \le C p^\gamma
                           e^{-c |i-j|/p},\qquad
                  \gamma=\frac{q_+}{3-q_+}<1 .
               \qquad}                                             \tag{1}
$$
常数不随 $J$、$p$、$R_0$ 变化。

先设 $i\le j$，$d=1\vee|x-y|_\infty$。若 $j-i\le1$，按[大阶预测 (2)](intense.md#选取目标的半径)的确定性版本，
$$
             \|\Gamma_{xy}\|_p\le C(g_d+p^\gamma g_{R_i}).
$$
若两点未落入同一只所需大小的盒，分别取各自的 $R_i/8$ 邻域即可，证明只用两个目标各自的小半径。由 $2q_+<3$，
$\sum_{y\in A_j}g_d^2\lesssim R_i^3 g_{R_i}^2$，故对 $K_{ij}$ 用 Minkowski 得 $C p^\gamma$。

若 $j-i\ge2$，则两个目标有分别与 $R_i,R_j$ 可比的不交邻域。按[不均匀点精度 (1)](posterior.md#不均匀精度)，每个半径都按自身的尺度收缩到 $X_l/X_{R_i}$ 或 $X_l/X_{R_j}$ 为小常数倍 $1/p$ 的档位。可用的普通磁单位至多为 $C p^{\gamma/2}$ 乘各自原单位，理由同[选取半径](intense.md#选取目标的半径)，半径小于一时按单点有界性处理。因此
$$
      \|\Gamma_{xy}\|_{2p}\le C p^\gamma a_{R_i}a_{R_j}.
$$
这也是[原格匹配预测](../witten/lattice.md#模型与位置)按两根分别限制点精度的版本。给定全部第一色时横向是零场铁磁 Ising，故 $\Gamma_{xy}\ge0$；再用无场二点比较，
$\|\Gamma_{xy}\|_1\lesssim g_{R_j}$。在这两项间插值，一阶的权重为 $1/(2p-1)$，得
$$
      \|\Gamma_{xy}\|_p
           \le C p^\gamma a_{R_i} a_{R_j}
                           (a_{R_j}/a_{R_i})^{1/(2p-1)} .
$$
两份权的总和分别至多为 $C/g_{R_i},C/g_{R_j}$。由 $a_{R_j}/a_{R_i}\lesssim 2^{-q_-(j-i)/2}$ 及 Minkowski 得 (1)。此处跨远环的严格下降用到了第一色记录下的非负性。

## 依据第一色调整

固定 $d_0>2$，令
$$
        P_{ij}=(1+|i-j|)^{-d_0},\qquad
        D_i=1+\max_j K_{ij}/P_{ij}.
$$
这里 $D_i$ 由全部 $D$ 决定。由 (1)，
$$
   \boxed{\qquad
        \|D_i\|_p\le C p^{\gamma+d_0},\qquad
        \Pr(D_i>u)\le C e^{-c u^{1/(\gamma+d_0)}} .
        \qquad}                                                     \tag{2}
$$
确实，最大值的 $p$ 次矩可用总和上盖，得到
$(C p^\gamma)^p\sum_{l\ge0}(1+l)^{d_0 p} e^{-cl}
 \le(C' p^{\gamma+d_0})^p$。
尾界由取矩阶得到。

在 $A_i$ 上追加逐点横色报告，信号是
$$
                   \sqrt{\delta w_x/D_i}\,Y_x ,
$$
各加独立标准高斯。给定 $D$ 后，任两环间的条件二点块范数至多
$\delta K_{ij}/\sqrt{D_iD_j}\le\delta P_{ij}$。因为 $P$ 满足[卷积条件 (1)](bands.md#条件和结论)，对于任一预定实数 $s$，取 $\delta\le\delta_s$，有
$$
        \boxed{\qquad
               \int p_D^s\,d\gamma_{\rm noise}
                                \le \exp(C_s\delta^2 J) .
               \qquad}                                             \tag{3}
$$
这里 $p_D$ 是全部追加报告给定第一色后的密度，参考为相应维数的标准高斯。结论由[条件密度 (6)](bands.md#条件高斯密度)逐份应用。若从每一环的点白表再作任意线性高斯降级，只要纯噪声仍送到标准高斯，也有同一界。全格自由态可先作有限自由图穷竭，固定有限纵向输出值时各条件矩都由连续的局部似然比收敛，(3) 用 Fatou 传递。

## 保留确定增益的输出集

由 (2)，给每一环都有 $\Pr(D_i>B)\le C e^{-c B^{1/(\gamma+d_0)}}$，不依赖环数。若要同时保留确定的横色精度 $\delta w_x/B$，令 $\mathcal G_B=\{\max_i D_i\le B\}$。则
$$
            \Pr(\mathcal G_B^c)
                         \le C J e^{-c B^{1/(\gamma+d_0)}} .          \tag{4}
$$
在 $\mathcal G_B$ 中，这份确定精度的报告总可由上面的自适应表降级，故 (3) 仍成立。

具体设有一份更强的逐点第一色表 $D_*$，降级为 $D$。给强端再加确定精度 $\delta w_x/B$ 的独立噪声横色表 $R$，其信号仍取自同一自旋。将 $R$ 作小系数的标准高斯降级得 $S$。两个降级相互独立，第一色的降级不使用 $R$。给 $1<p<\infty$，取 $q=(1+p)/2$。若事件 $H$ 只读 $D$ 且对任意实函数 $u$ 有
$$
              \|\mathbf1_H E[u(D_*)\mid D]\|_{p/q}
                        \le \epsilon\|u(D_*)\|_{p/q},
$$
则 $\delta$ 和横色降级系数按 $p$ 取得充分小，对任意 $g=g(D_*,R)$ 有
$$
      \|\mathbf1_{H\cap\mathcal G_B} E[g\mid D,S]\|_p
                 \le \exp(C_p\delta^2 J)\epsilon^{1/q}\|g\|_p .    \tag{5}
$$

这是[偏转号的转移 (3)](../column/flip.md#一般转移)中把公平号超收缩改成高斯超收缩。给定 $D$ 后，对 $R$ 相对纯噪声的密度在 $\mathcal G_B$ 上用 (3) 的一正一负两次。其余计算原样成立，最后对 $D$ 求积时将 $\mathbf1_{H\cap\mathcal G_B}$ 上盖为 $\mathbf1_H$ 即可。高斯超收缩的指数由[高斯降级](thinning.md#小信噪比)给出。

(4) 本身没有给出 $\mathcal G_B^c$ 上的同阶得分费用。另可把 (1) 用到[横向重叠的算子条件](../column/trade.md)中，按平方根行和调整，替代这里的逐项权。
