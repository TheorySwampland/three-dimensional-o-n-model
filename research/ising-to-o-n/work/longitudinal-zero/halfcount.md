# 一根空轴的次数与另一侧的真实条件图

[次数平均](occupancy.md)中的条件图也可以直接作为开迹的未来环境。以下只展开一根无场实轴，其余分量都保留为真实球面图。两侧的预测分别由一列系数和一列横核给出，每个固定次数表上给出一张二部电网。该构造与[两份剩余图](../infrared/sharpness/split.md)及[互补半径](../infrared/radius.md)的区别是只需一根空实轴记录过去，且在未来可以直接使用原图的实场比较。因而从三分量开始适用。

## 一侧展开

有限图上取 $d\ge3$，单位球面坐标为 $(X,T,Y,V)$，$V\in\mathbb R^{d-3}$。作用取为
$$
 \tfrac12\sum_{i,j}J_{ij}s_i\cdot s_j+\sum_i(H_i T_i+g_i\cdot V_i),
        \qquad H=L+R .
$$
$J$ 对称逐项非负，$L,R$ 非负且支撑不交，$g_i$ 任意实。允许 $J_{ii}\ge0$，它在原图上只加常数。令 $Z$ 为配分，$K_{ij}=\mathbb E Y_iY_j$，$\gamma=L^{\mathsf T} K R$，$\lambda_i=\mathbf1_{\{L_i>0\}}$。

对非负整数表 $p$，令 $\mu_p$ 的第 $i$ 个自旋取 $d+2p_i$ 维单位球面，只在 $T,Y,V$ 这 $d-1$ 个坐标上用上述作用，包括对角项。其余 $1+2p_i$ 个坐标不作用。记配分为 $Z_p$，相应横核为 $K^p$，置
$$
 \begin{split}
 W_p&=Z_p\prod_i\frac{(1/2)_{p_i}}{(d/2)_{p_i}},&
 \beta_i(p)&=\frac{Z_{p+e_i}}{(d+2p_i) Z_p},\\
 u_i^D(p)&=(K^pD)_i,\qquad D\in\{L,R,H\},&
 u_i(p)&=u_i^H(p)=\mu_p(T_i).
 \end{split}
$$
$e_i$ 是点指标的单位向量，上升阶乘从下标零时的一开始。给定其余坐标只留 $Y$ 符号，由零场 Ising 比较有 $K^p\ge0$ 逐项成立。末个等号用 $T,Y$ 共同旋转，故 $0\le u_i^D\le u_i\le1$。有
$$
 \begin{aligned}
 W_{p+e_i}&=(2p_i+1)\beta_i(p)W_p,\\
 u_i^D(p)&=\beta_i(p)\left(D_i+\sum_j J_{ij} u_j^D(p+e_i)\right).
 \end{aligned}                                                       \tag{1}
$$
后式通过单点分部积分得到。对 $z=(T,Y,V)$ 的边缘先验密度正比于 $(1-|z|^2)^{p_i-1/2}$，将 $Y$ 乘这个密度写成提高一次幂后沿 $Y$ 求导再除以 $-(2p_i+1)$。边界项为零。升幂后的质量比是 $(2p_i+1)/(d+2p_i)$，故在另一因子为 $D\cdot Y$ 乘作用指数时恰得 (1)。对角项的导数是 $J_{ii}Y_i$，未因原图有固定长度而丢掉。

记
$$
 \begin{aligned}
 A(n)&=[x^n]\exp(\tfrac12 x^{\mathsf T}Jx),&
 C^D(n)&=[x^n](D\cdot x)\exp(\tfrac12 x^{\mathsf T}Jx),\\
 r_i^D(p)&=(2p_i+1) C^D(2p+e_i),&
 t_i^D(p)&=C^D(2p-e_i).
 \end{aligned}
$$
负下标系数记零，$D=H$ 时省略上标。对指数求导即得
$$
            r_i^D(p)=D_i A(2p)+\sum_j J_{ij} t_j^D(p).                \tag{2}
$$
把原积分的 $X$ 作用展开，奇次项消失，$X_i^{2p_i}$ 升维后的先验质量是 $(1/2)_{p_i}/(d/2)_{p_i}$，因此
$$
 Z=\sum_p W_p A(2p),\qquad K=\sum_p \frac{W_p A(2p)}Z K^p .             \tag{3}
$$
这些等式没有把 $A(2p)=0$ 的次数表排除在 (1)、(2) 之外。

## 一步增加一次

用 $(i,p)$ 作状态，赋予访问、开始、停止质量
$$
 M(i,p)=\frac{W_p}Z r_i(p)u_i(p),\quad
 I(i,p)=\frac{W_p}Z H_i A(2p)u_i(p),\quad
 O(i,p)=\frac{W_p}Z \beta_i(p) r_i(p) H_i .
$$
只允许以下有向移动
$$
 \boxed{\quad
   (i,p-e_i)\ \longrightarrow\ (j,p),\qquad
                P_{ij}(p)=\frac{W_p}Z J_{ij}t_i(p)u_j(p).
       \quad}                                                      \tag{4}
$$
若 $p_i=0$ 则该项为零。即使 $i=j$，这也是不同的两个状态。

式 (2) 给出入量加开始质量等于 $M$。由
$W_{p+e_i}t_i(p+e_i)=W_p\beta_i(p)r_i(p)$ 与 (1)，出量加停止质量同样等于 $M$。上述全部质量有限。例如 $Z_p$ 在固定图上一致有界，$W_p\le Z_p$，每个所用的系数和乘以任意固定次数的次数多项式仍可和，因为系数来自非负的整级数。故从 $I$ 开始按 $P/M$ 转移、以 $O/M$ 停止给出一份有限路径测度。确实总次数每次严格增加，按总次数归纳访问量恰是 $M$，因其可和，几乎必然有限步停止。零质量状态略去。

令 $\xi,\eta$ 分别为开始、停止在左端的指示。给定一次访问，两个标签条件独立，且
$$
 \boxed{\qquad
 a_i(p)=\mathbb E(\xi\mid i,p)=\frac{r_i^L(p)}{r_i(p)},\qquad
 b_i(p)=\mathbb E(\eta\mid i,p)=\frac{u_i^L(p)}{u_i(p)} .
 \qquad}                                                            \tag{5}
$$
第一式将开始质量中的 $H_i$ 换成 $L_i$，再按次数归纳用 (2)。第二式用 (1) 向前迭代，余项受未停概率控制。条件独立即路径的 Markov 性。由 (3) 在开始时求和，得到
$$
                   \int \xi(1-\eta)=\int(1-\xi)\eta=\gamma .         \tag{6}
$$

## 每个次数表上的电网

固定 $p$，作两份顶点 $i^-,j^+$，以 $P_{ij}(p)$ 为其间电导。给右份 $j^+$ 以电导 $I(j,p)$ 接到取值 $\lambda_j$ 的端子，给左份 $i^-$ 以电导
$$
             O(i,p-e_i)=W_p t_i(p) H_i/Z
$$
接到相应端子。$p_i=0$ 时后一个电导为零。零权顶点可不赋值。两组值为
$$
     a_i^-=\frac{t_i^L(p)}{t_i(p)},\qquad a_j^+=a_j(p),\qquad
     b_i^-=\frac{L_i+\sum_j J_{ij}u_j^L(p)}
                   {H_i+\sum_j J_{ij}u_j(p)},\qquad b_j^+=b_j(p).
$$
有质量时两组左值正是 $(i,p-e_i)$ 的预测。由 (1)、(2)，$a^+$ 是给定左值和端子后的逐点调和延拓，$b^-$ 是给定右值和端子后的逐点调和延拓。

令 $\mathcal E_p$ 为这张网的电导乘端值差平方对所有边的和，含两类接到端子的边，每条只计一次。则
$$
           \boxed{\qquad
                  \sum_p\mathcal E_p(a)=
                  \sum_p\mathcal E_p(b)=2\gamma .
                   \qquad}                                         \tag{7}
$$
事实上 $b$ 是正向开始后预测终止标签的鞅。第一类端子边支付起始预测与 $\xi$ 的平方差，第二类支付最终揭示 $\eta$ 的最后一步。其余是途中各次平方差。故总和等于 $\int(\xi-\eta)^2$，即 (6) 的两项之和。$a$ 取反向遍历，给定当前状态后以前驱入量占比为转移核，反向同理。

## 还原有向移动和标量化

有逐条边的质量公式，对 $D,E\in\{L,R,H\}$，
$$
   \frac1Z\sum_p W_p t_i^D(p)u_j^E(p)
          =\mathbb E\big[X_i(D\cdot X)Y_j(E\cdot Y)\big].
                                                                        \tag{8}
$$
因为 $X$ 轴作用的幂级数中额外的 $X_i(D\cdot X)$ 正给 $t_i^D$，其余积分用 (3) 的同一升维。取 $D=E=H$，先对 $Y,T$，再对 $X,T$ 整体分部，得到
$$
        \sum_p P_{ij}(p)=J_{ij}\mathbb E[T_iT_j-X_iX_j]
                         \le J_{ij}m_i m_j,\quad m_i=(KH)_i .
                                                                        \tag{9}
$$
最后一步用[实向量场比较](../continuity/real-wick.md#被标记的一条路)，因为 $X$ 是空轴。也可先在 (8) 把 $(H\cdot Y)Y_j$ 换成 $T_j$，自环同样成立。

对只读位置的 $f$，在左、右端分别为一和零，由 (6) 逐迹望远镜及 (5) 得
$$
            2\gamma=\sum_{p,i,j}P_{ij}(p)(f_i-f_j)(a_i^--b_j^+).
                                                                       \tag{10}
$$
其中 $a_i^-$ 和 $b_j^+$ 都可按此步到达后的同一个 $p$ 计算。置
$$
 \mathcal C(f)=\sum_{p,i,j} P_{ij}(p)(f_i-f_j)^2 .
$$
若选取正的自环强度 $J_{ii}$，由 (7) 对每个普通点已有
$$
        \sum_{p,i}\frac{W_p J_{ii}}Z\, t_i(p) u_i(p)
           [(a_i^--a_i^+)^2+(b_i^--b_i^+)^2]\le4\gamma.               \tag{11}
$$
自环可任意增大，(9) 右端的 $m$ 及所有非自环边的总质量都不变。但自环只控制同一个预测在两份顶点上的差，未控制两个预测之间的差。另可在 (10) 中将 $a_i^-$ 逐边换成 $a_j^+$，误差至多为 $\sqrt{2\gamma\mathcal C(f)}$，故只剩同点预测差乘有向到达量。

对于[自由柱的显著样本](../infrared/hodge.md#两个不同平面的整体旋转)，将两端方向都取同一个正交于两根空轴且在端场轴 $T$ 有固定正投影的方向，中段小场取在 $V$ 中。与[同向条件图](../infrared/orientation.md#自由柱上的后果)相同，令 $H$ 吸收该投影，便有 $\sum_{i\in B}m_i=o(n^2\gamma)$。无需先固定 $V$。由 (9)，对只在 $B$ 内变化且斜率 $O(1/n)$ 的剖面有 $\mathcal C(f)=o(\gamma)$。因此异常样本对任一固定或依赖柱长的非负自环表都必须满足
$$
          (2+o(1))\gamma
           =\sum_{p,i,j}P_{ij}(p)(f_i-f_j)
                     \left(\frac{r_j^L(p)}{r_j(p)}
                                -\frac{(K^pL)_j}{(K^pH)_j}\right).
$$
这里已经把未来信息完全压成一张真实图的两点函数。尚无估计把同点的两项差在这一有向加权下控制到 $o(\gamma)$。
