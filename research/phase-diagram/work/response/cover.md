# 单轴反射、两层换接与无色次数的条件检验

研究推导，待复核。有限零场铁磁 XY，$Y=\cos\theta,\ X=\sin\theta$。沿用[单轴奇偶](../solid/orthogonal.md)的两份展开，只给定每条边 $e=ij$ 上两份、两色合计的次数 $k_e$。这里读出整张反号表。在二荷中只数连接源点的两条路会漏掉一项。另给真空中两张反号表相互影响与同时奇绕的闭迹之间的关系。

## 一张表的投影

设 $A$ 为一组底边，$\epsilon_e=(-1)^{\mathbf1_{e\in A}}$。只将 $X$ 键改为 $\epsilon_e J_e$，故每个未改的 $Y$ 键和相应的 $X$ 键合起来给
$J_e\cos(\theta_i-\epsilon_e\theta_j)$。记该配分与全正配分 $Z$ 之比为 $D_X(A)$。定义
$$
 \begin{aligned}
 L_{A,k}(\alpha)&=\prod_{ij}\cos(\alpha_i-\epsilon_{ij}\alpha_j)^{k_{ij}},\\
 V_A(k)&=\int L_{A,k},\\
 U_{A,\pm}(k)&=\int L_{A,k}\cos(n(\alpha_x\pm\alpha_y)),\qquad
                         U_0(k)=U_{\varnothing,-}(k).
 \end{aligned}
$$
$x\ne y$，$n=1,2$，积分均用圆周概率。以上数全非负，由 Fourier 展开即知。令
$T_i=\sin(n\theta_i)$，$K_n=\langle\cos(n(\theta_x-\theta_y))\rangle_0$。假设两点相通。取第一份有 $T_xT_y$，第二份真空，记 $\mathbb E_n$；两份皆为真空记 $\mathbb E_0$。两种 $T$ 的实色展开都非负。记 $b(A)$ 为 $A$ 内全部 $X$ 色次数，包括两份。则在相应支撑上
$$
 \boxed{\quad
   \mathbb E_0[(-1)^{b(A)}\mid k]=v_A(k)^2,\qquad
   \mathbb E_n[(-1)^{b(A)}\mid k]=
                 \frac{U_{A,-}^2-U_{A,+}^2}{U_0^2},
       \qquad v_A=\frac{V_A}{V_\varnothing}.
       \quad}                                                       \tag{1}
$$
因此 $\mathbb E_0 v_A^2=D_X(A)^2$。特别对单荷，若 $u_A=(U_{A,-}+U_{A,+})/U_0$，则
$$
             \mathbb E_1[(-1)^{b(A)}\mid k]
                      =(-1)^{\sum_{e\in A}k_e}u_A^2,\qquad
                              0\le u_A\le1 .                         \tag{2}
$$

确实用 $\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$，保持积 Haar 测度。两份作用之和在每条边上给两个相同余弦的乘积乘 $2J_e$。固定 $k$ 的系数因子为 $p_k=\prod_e(2J_e)^{k_e}/k_e!$。真空权为 $p_k V_\varnothing^2$，$T_x T_y$ 权为 $p_k U_0^2/2$，均未归一。改动后 $2T_xT_y$ 的差角和和角给所列两项平方。全体 $\alpha$ 加 $\pi/2$ 可见单荷两项至多一项不为零，余下的断言也可由下节看出。

## 路和圈

每支副本有独立编号。在 $x,y$ 各添 $n$ 条编号腿，规定每端的腿都是同号。每点作完全配对。给定配对，非测试腿组成闭迹或接两条测试腿的路。初始走向沿正边传递，过 $A$ 中的边时反向。因此

* 一条闭迹须在 $A$ 上有偶数步，成立时有两种走向。
* 在 $U_{A,-}$ 中，$x,y$ 的测试腿符号相反，从 $x$ 到 $y$ 的路须过 $A$ 偶次。在 $U_{A,+}$ 中须过奇次。连回同一端的路在两种情形都须过奇次。符号相容时每条路只有一种走向。

为说明计数，每点半边包括测试腿，数目记为 $2d_i$。每个守恒配置恰有 $\prod_i d_i!$ 种逐点异号配对。故各积分均为相容配对的 $2^{\#\text{闭迹}}$ 加权和乘 $2^{-\sum k_e}/\prod_i d_i!$，奇数半边处为零。真空同样只去掉测试腿。因此 $v_A$ 是普通真空配对中所有闭迹过 $A$ 偶次的概率。单荷时另有一条开路，$u_A$ 是其余闭迹全偶的概率，证明 (2)。

二荷时以普通 $U_0$ 的配对为概率，即有两条 $x$ 到 $y$ 的路。记 $P$ 为其中等概选取的一条，$\mathcal E_A$ 为所有闭迹过 $A$ 偶次。则
$$
 \boxed{\qquad
       \frac{U_{A,-}-U_{A,+}}{U_0}
         =\mathbb E_{k,2}
             \left[\mathbf1_{\mathcal E_A}(-1)^{\#(P\cap A)}\right].
       \qquad}                                                       \tag{3}
$$
路步数按重数计。两条路奇偶相反时，随机选择使贡献恰好消失。两路各自连回同一端的配对在差中消去，但**在和中要算两次**。明确地，$(U_{A,-}+U_{A,+})/U_0$ 等于普通配对下 $\mathcal E_A$ 且两路同奇偶的概率，再加上两倍的自返配对比值。后者的分子是所有闭迹全偶、两条自返路各自过 $A$ 奇次的配对权和，分母是普通两路配对的权和。这一比值没有用一作上界。故 (3) 只给 (1) 的一个因子。

## 换层与正交

记 $S(A)$ 为将两张全正图在 $A$ 上换接、保持正键所得的配分除以 $Z^2$。按上述双角变换，换接只在 $\gamma$ 图反射。于是
$$
 S(A)=\mathbb E_0 v_A,\qquad D_X(A)^2\le S(A)\le D_X(A).
$$
给定无色表还可比较两种真空检验。用普通守恒定向 $\sigma$，在参考方向上记 $\pm1$，置
$$
  w_A(k)=\mathbb E_{\sigma\mid k}
      \exp\left(\frac{\mathrm i\pi}2\sum_{e\in A}\sum_{a\text{ 在 }e}\sigma_a\right).
$$
给定配对后，每圈独立翻向给余弦；奇绕给零，偶绕还可给负一。故 $|w_A|\le v_A$。两份定向一同读出这份相位，等于仅在第一物理图将 $A$ 内整条点积反号，所以[整键真空比](../solid/real.md#必须有的放大)为 $\mathbb E_0 w_A^2$。

现在给 $X,Y$ 各自指定反号表 $A,B$，真空配分比记为 $D(A,B)$。置 $C=A\triangle B$。有
$$
 \begin{aligned}
  D(A,B)^2
    &=\mathbb E_0[(-1)^{\sum_{e\in B}k_e}v_C^2],\\
  D(A,B)&\le D_X(A) D_X(B).
 \end{aligned}                                                       \tag{4}
$$
第一式先按 $C$ 反射，再对 $B$ 两色一起反号。第二式给定 $r_i=|X_i|$，全正模型中两根轴的符号是独立铁磁 Ising，半径满足[格条件](../resample/spray.md)。每一轴的有符号配分与全正配分之比，是对应普通 FK 图不存在反号奇圈的概率。确实逐边展开 $e^{J\sigma_i\sigma_j}=e^{-J}(1+(e^{2J}-1)\mathbf1_{\sigma_i=\sigma_j})$，反号时等号改为异号，只有约束相容的开边组保留同样的权。此事件递减，故两轴条件比值分别随 $r$ 不增和不减。取回平均给 (4)。

按 $v_C^2/D_X(C)^2$ 改权普通真空 $k$，再给定 $k$ 抽一份以 $\mathcal E_C$ 为条件的配对。令 $p$ 为至少一条闭迹对 $A,B$ **都奇绕**的概率。若 $p<1/2$，(4) 给
$$
         \boxed{\qquad
           \frac{D_X(C)}{D_X(A)D_X(B)}
                       \le(1-2p)^{-1/2}.
               \qquad}                                              \tag{5}
$$
因为 $k(B)$ 为奇数必有这种闭迹。这里的概率含有改权；没有把普通真空的闭迹估计直接用于它。对整键反号，相应的精确奇偶检验用 $w_C^2$ 取代 $v_C^2$，其几何解释仍有偶绕符号。

## 一键的移动

还可在两份物理图的指数中都用
$\sum_e (a_e X_i X_j+b_e Y_iY_j)$，$\ b_e\ge |a_e|$。取 $C_i=\cos(n\theta_i)$。则任一 $\eta=\pm1$ 都有
$$
 \left|(\partial_{b_e}+\eta\partial_{a_e})\langle T_xT_y\rangle\right|
      \le(\partial_{b_e}+\eta\partial_{a_e})\langle C_x C_y\rangle .
                                                                    \tag{6}
$$
确实边作用为两种角的余弦乘 $(b_e\pm a_e)/2$ 求和。两端 $2T_xT_y$ 读出两种荷余弦之差，$2C_x C_y$ 读出和。各荷余弦的导数都是两余弦协方差。乘配分平方后，给定其它因子及本键剩余因子的合计重数，双角变换给相同两份正弦乘余弦幂的积分平方，故逐项非负。此处允许整数 $n\ge1$。(6) 比较的是同一背景，不能直接以全正图上的导数代替。
