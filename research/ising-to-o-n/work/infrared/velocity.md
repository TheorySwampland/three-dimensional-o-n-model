# 用一条径向路径实现横向输运

有限铁磁图上给每个点 $x$ 加任意实向量场 $h_x$，假设共同垂直于两条正交单位轴 $Y,Z$。自旋属于 $S^{N-1}$，$N\ge2$。记 $\nu$ 的指数为
$$
    U(s)=\sum_{xy}J_{xy}s_x\cdot s_y+\sum_x h_x\cdot s_x,\qquad J_{xy}\ge0 .
$$
用 $Y_i,Z_i$ 表示相应坐标，$K_{ij}=\nu(Y_i Y_j)$。固定非负向量 $l$，写 $Y_l=\sum l_jY_j$，$u=Kl$。在一组点 $B$ 上取边缘 $\mu$ 和 $P=\nu(Y_l\mid s_B)$。以下给出[中段输运](hodge.md)的一个显式散度解。它的平均大小受 $u$ 控制，二次代价是两条路径删去的交互作用之间的配分交比。

## 终点读梯度

设 $q_v=p_v^2\in(0,1]$，记
$$
 W_p=\exp(U((p_vs_v)_v)-U(s)),\quad
 Z_p=\nu W_p,\qquad \nu_p=W_p\nu/Z_p .
$$
允许任意沿边的图上游走 $\gamma=(x_0,\ldots,x_k=i)$，包括 $k=0$ 的情形。给每一次访问分配份额 $t_a>0$，包括终点。取
$$
 q_v=1-\sum_{a:x_a=v}t_a>0,\qquad
 d\lambda_i=\frac{l_{x_0}}{2p_i}
        \prod_{a<k}\frac{J_{x_ax_{a+1}}}{2}
        \prod_v q_v^{N/2-1}\prod_{a=0}^k dt_a .
$$
积分符号包含对所有游走的和。令
$$
 D_i(s)=\int W_p(s)\,d\lambda_i,\qquad \bar D_i=\nu(D_i\mid s_B).
$$
则对每个只读 $B$ 的光滑实测试 $\varphi$，
$$
 \boxed{\quad
 \mu(P\varphi)=\sum_{i\in B}\mu\big(\bar D_i\,\nabla_iY_i\cdot\nabla_i\varphi\big),
 \qquad u_i=\mu\big((1-Y_i^2)\bar D_i\big).
 \quad}                                                              \tag{1}
$$
尤其 $\bar D_i\ge0$。由 $Y,Z$ 平面旋转不变性，
$$
           u_i\le d_i:=\nu D_i=\int Z_p\,d\lambda_i\le 2u_i .           \tag{2}
$$
这是一个沿各点 $Y$ 增大方向的速度，允许任意外场 $h_x$ 在其余坐标中变号。

证明用[带标号积分](../continuity/return.md#带标号的球面积分)的试验函数版本。设
$$
      H_i(q)=p_i\prod_v q_v^{N/2-1}\,\nu(W_p Y_i\varphi).
$$
则
$$
 \partial_{q_i}H_i=
     \frac12\sum_{j\sim i}J_{ij}H_j+
     \frac1{2p_i}\prod_v q_v^{N/2-1}
                 \nu(W_p\,\nabla_iY_i\cdot\nabla_i\varphi).             \tag{3}
$$
确实对球面上切向量 $\nabla_iY_i=e_Y-Y_i s_i$ 分部积分。其散度为 $-(N-1)Y_i$，作用到指数上的径向项由左边 $W_p$ 的导数产生，且 $h_i\cdot e_Y=0$。$H_i$ 在 $q_i=0$ 的边界值为零。从零积分到当前 $q_i$，以减少的量作 $t_a$，先取 $q=\mathbf1$ 并用 $l_i$ 加权，再对第一项迭代，第二项在最终访问给出所述密度。

这些级数在固定有限图上绝对收敛。事实上 $W_p$ 有一致上界。点 $v$ 有 $r_v$ 份额时该点单纯形体积为 $1/r_v!$。额外的 $1/p_i$ 最多将终点体积放大 $2r_i+1$ 倍，由积分 $(1-\sum t)^{-1/2}$ 或逐次分部积分即得。用 $\prod_v(r_v!)^{-1}\le |V|^{k+1}/(k+1)!$ 即可，也使迭代余项趋零。取 $\varphi=Y_i$ 得 (1) 第二式。因 $W_p$ 在 $Y,Z$ 平面共同旋转下不变，$2\nu(Y_i^2D_i)=\nu((Y_i^2+Z_i^2)D_i)\le\nu D_i$，即 (2)。

## 二次代价和独立的两条路径

固定 $u_i>0$，定义路径概率 $d\mathcal P_i=d_i^{-1}Z_p\,d\lambda_i$。其余点的 $D_i$ 恒为零，略去。由 (1) 和 Cauchy–Schwarz，
$$
 \begin{aligned}
 {\cal A}(P)
  &\le\sum_{i\in B}\mu((1-Y_i^2)\bar D_i^2)
    \le\sum_{i\in B}\mu(\bar D_i^2),\\
 \mu(\bar D_i^2)
  &=d_i^2\,
    \mathbb E_{\mathcal P_i\otimes\mathcal P_i}
       \frac{\mu\big(\nu(W_p\mid s_B)\nu(W_r\mid s_B)\big)}{Z_p Z_r}
    \le \nu(D_i^2),\\
 \nu(D_i^2)
  &=d_i^2\,
    \mathbb E_{\mathcal P_i\otimes\mathcal P_i}
       \frac{\nu(W_p W_r)}{Z_p Z_r}.
 \end{aligned}                                                       \tag{4}
$$
$r$ 是第二条独立路径的半径，不表示另一组自旋。中间的不等式是在对路径取完期望后用条件 Jensen。这里的 ${\cal A}$ 是[负一次范数平方](hodge.md#中段边缘律)。若用 $s_B$ 的全部数据试验，这个问题只需控制两条**同终点**路径在 $B$ 上产生的密度二次矩。

## 消去没有重叠损失的部分

设存在单位向量 $T\perp Y,Z$ 和常数 $b>0$，使各点 $h_j\cdot T=b l_j$。对第一条路径的半径 $p$，在 $\nu_p$ 中把 $l$ 换为 $p l$，再作相同的路径积分，记新测度为 $\lambda_i^p$。第二条路径写作 $\omega=(y_0,\ldots,y_k=i)$，其各次访问仍有份额并产生半径 $r$。置
$$
 \begin{aligned}
     B_p(\omega)&=p_{y_0}\prod_{a<k}p_{y_a}p_{y_{a+1}},\\
     W_r^p&=W_{pr}/W_p,\qquad
     d\mathcal R_{i,p}=\nu_p(W_r^p)\,d\lambda_i^p
                       = B_p(\omega)\frac{Z_{pr}}{Z_p}\,d\lambda_i .
 \end{aligned}
$$
这里 $pr$ 是逐点相乘。这次允许未归一化。**不论第一条路径多长**，
$$
              \|\mathcal R_{i,p}\|\le 2/b .                            \tag{5}
$$
在削弱图上 (2) 给出的上界是 $2\sum_j K_{ij}^p p_j l_j$。在 $T,Y$ 平面作一次共同旋转，即知这是 $2\nu_p(T_i)/b$，证毕。

定义非负数
$$
 \begin{aligned}
 C(p,r)={}&\sum_{xy}J_{xy}(1-p_xp_y)(1-r_x r_y)
             +\sum_x |h_x|(1-p_x)(1-r_x),\\
 A(p,\omega)={}&-\log B_p(\omega)+C(p,r).
 \end{aligned}
$$
第一项 $-\log B_p$ 按第二条路径实际访问计罚。$C$ 只付两条路径都改变的边和源。没有共同点且两条路径互不相邻时 $A=0$。逐项相除有
$$
 \begin{aligned}
 \nu(D_i^2)
    &= d_i\,\mathbb E_{\mathcal P_i}
       \int \frac{\nu(W_p W_r)}{B_p(\omega) Z_{pr}}\,d\mathcal R_{i,p},\\
     \frac{\nu(W_p W_r)}{B_p(\omega) Z_{pr}}
    &\le e^{A(p,\omega)} .
 \end{aligned}                                                       \tag{6}
$$
第二行只需把 $\log(W_pW_r/W_{pr})$ 中的各负系数乘自旋读数后按绝对值控制。由 (2)、(5)，(6) 第一行中 $A\le a$ 的贡献至多为 $4e^a u_i/b$。这个估计不依赖两条路径的总长度。

## 任意次局部重访

可不计固定区域里的访问次数。允许仅在看到第一条路径后选出任意点集 $S=S(p)$，包括由第一条完整记录决定的可测选择。令
$$
             \delta_S(p)=
          \sum_{x\in S}(1-p_x)\Big(|h_x|+\sum_y J_{xy}\Big),
$$
在 $S$ 上把 $p_x$ 改为一，其余保持，所得列为 $\tilde p$。此时 (6) 的贡献只要限制到
$$
                2\delta_S(p)+A(\tilde p,\omega)\le a                   \tag{7}
$$
仍至多为 $4e^a u_i/b$。事实上，给定第一条路径后，第二条的积分为 $\int\nu_p(W_r)d\lambda_i$。$\nu_p$ 相对 $\nu_{\tilde p}$ 的密度比至多为 $e^{2\delta_S(p)}$。因而用 $\tilde p$ 作 (5)–(6) 的比较就得到结论。允许在 $S$ 上任意多次访问和任意接近零的半径，第二条路径无需因第一条的选择重新抽取。

还有一个不计两路径在 $S$ 内任何交叠的表达。记
$$
 M(p,\omega)=\{x:p_x<1,\quad
       x\text{ 位于第二条路径上或与第二条路径相邻}\}.
$$
若 $M(p,\omega)\subset S$，则 $A(\tilde p,\omega)=0$。取 $S$ 为以终点 $i$ 为心、半径固定的球，场与耦合度在那里一致有界时，两条路径只在该球里相遇或相邻的部分在 $\nu(D_i^2)$ 中至多为 $C u_i$，常数与体积和路径长度无关。

## 在自由柱中的必要条件

采用[中段的两种旋转 (4)–(7)](hodge.md#两个不同平面的整体旋转)的记号，$N\ge5$，$m_*(\beta)=0$。分别用 $l=L,R$，相应取 $T,U$ 作为场方向，$B$ 为中间三分之一，记两类密度为 $D_i^l$。若普通自由柱中心有不平移不变的聚点，则在该文选出的同一批实际样本上
$$
 \sum_{l=L,R}\sum_{i\in B} \nu((D_i^l)^2)
       \ \ge\ c n^2\gamma\ \ge\ c' b_n\sum_{i\in B}(u_i+v_i),\qquad
                    b_n\longrightarrow\infty .                       \tag{8}
$$
第一步由 (4) 及两个输运代价的几何平均下界得出，第二步用该文 (6)。第一步甚至只须取条件平均后的 $\bar D_i^l$。

在 (8) 左侧的每个完整二次矩中，用正测度
$$
                 \nu(W_pW_r)\,d\lambda_i(p)d\lambda_i(r)
$$
表示，然后将全部项之和归一为概率。对每个 $i,l$ 可预先任取一种上述规则 $S$。以 $a=\tfrac12\log b_n$ 代入 (7)，所得事件的概率为 $O(b_n^{-1/2})$。对调两份路径也一样。特别是把 $S$ 取为原格距离 $\lfloor(\log b_n)^{1/4}\rfloor$ 的终点球，每个这样的球都远离两原端且有 $\delta_S(p)=o(\log b_n)$。于是概率趋于一时，两条路径**在这个增长的终点球外**仍有相遇或相邻，并在球外的 $A(\tilde p,\omega)$ 上付出至少 $\tfrac13\log b_n$，两个次序同时成立。

这最后一份概率是由二次代价加权的路径对。它与 (4) 中独立抽取的两条路径不同。目前没有证明增长的交叠代价足够罕见，也没有证明这里的显式解已是最小二次范数的解。
