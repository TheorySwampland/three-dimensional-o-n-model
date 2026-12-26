# 内部局部有向核的坏点比例

**研究推导，待复核。** 在[正转移](carry.md)以后，给定第一层的整份割面记录。对内侧任意固定格步向量，考虑两端插入一对反号腿的条件比值。在离割足够远、也避开辅助窗的格点立方体内，该比值小于无限体积二点一半的位置，所占比例超过任一固定正数的概率在体积上指数小。常数可依赖格步向量。证明用两份有相同割面记录的内部样本和临界态的纯性。

## 有向核与权

沿用[转移能量式](carry.md#同时读出两类能量)的周期柱、非负窗 $h$ 和 $t>0$。保留总荷为零的两列计数表 $q$。写
$$
   B_R^{[a]}(q)=B_R(|z_h|^{2a};q),\qquad
     c_a=t^{2a}/(a!)^2,\qquad H_R(q)=\sum_{a\ge0} c_a B_R^{[a]}(q).
$$
这里 $R$ 的下标指转移后的右半图，$a$ 为非负整数。用 $\nu_{q,a}$ 记 $B_R^{[a]}(q)$ 的归一泛函，省略可见高斯记录。它在角展开以后给出可见自旋与各角边计数的正律，磁窗各腿所在的格点也保留。令
$$
       A_{q,a}(x,y)=\nu_{q,a}(z_x\bar z_y),\qquad
       d\mathcal M=H_L(q)c_a B_R^{[a]}(q)\,d\lambda .
$$
$\mathcal M$ 对 $a$ 求和，质量一致有界，未作概率归一。角标签比值 $A$ 是非负数，不要求小于一。

固定非零格步向量 $b$，从 $0$ 到 $b$ 选一条固定自避格路 $\gamma$。设 $\Lambda$ 为右侧边长 $l$ 的格立方体。以下要求所有 $x+\gamma$，$x\in\Lambda$，及其一格邻域都在首层之后，避开 $h$ 的支撑。记 $G(b)=\langle z_0\bar z_b\rangle$ 为原无限体积二点。对每个 $\alpha>0$ 有 $c,C>0$，一致于转移参数 $0\le v\le v_0$，使
$$
 \boxed{\quad
   \mathcal M\left\{
       \#\{x\in\Lambda:A_{q,a}(x+b,x)<G(b)/2\}
                              \ge \alpha|\Lambda|\right\}
                  \le C e^{-c|\Lambda|}.
       \quad}                                                       \tag{1}
$$
取[偶周期磁化率端点的周期极限态](../../continuity/sphere.md#定理)，如前按柱极限取上极限。结论不需 W。常数依赖 $b,\gamma,\alpha,t$ 和固定窗。

## 角边净数上的局部变量

每条边定一个方向，将两列有向副本数只在这一步合成为净数 $m_e$。给定可见自旋，记 $r_i=|z_i|$。角边的 Laurent 系数为
$$
       I_m(Jr_ir_j)=
        \sum_{u-w=m}\frac{(Jr_i r_j/2)^{u+w}}{u!w!}
        \qquad(u,w\ge0).
$$
从 $x$ 到 $x+b$ 的路给各经过边符号 $\sigma_e=\pm1$，按 $z_x\bar z_{x+b}$ 的方向。置
$$
       T_x=r_x r_{x+b}\prod_{e=ij\in x+\gamma}
             \frac{I_{m_e+\sigma_e}(Jr_i r_j)}
                  {I_{m_e}(Jr_i r_j)},\qquad U_x=\min(M,T_x).
$$
零半径的零测集可任意赋值。对应于插入 $z_{x+b}\bar z_x$，把原表沿路增加净数 $\sigma$，恰恢复逐点配平。此处净数可为任意整数，两份表双向对应。故
$$
               A_{q,a}(x+b,x)=\nu_{q,a}(T_x)\ge\nu_{q,a}(U_x).
                                                                    \tag{2}
$$

说明如何把 $U_x$ 换回自旋。以 $x=0$ 为例，在局部边的角指数内插入 $U_0$，按边的原方向取 Fourier 级数，再除以未改动的局部角指数。所得复函数记为 $u_M(s)$。具体地每项原系数 $\prod I_{m_e}$ 换成
$$
         \min\left\{M\prod I_{m_e},\
                       r_0 r_b\prod I_{m_e+\sigma_e}\right\},
$$
保留原来的角相位。该函数连续有界，因任何经过零半径而有非零净数的项由第一项控制并消失，绝对级数一致收敛。又由第二项控制，模在 $M$ 上一致有界，界可依赖整条格路。在每个半径都非零处，
$$
                        u_M(s)\longrightarrow z_b\bar z_0 .
$$
取指定临界态 $\mu$。其单点先验无零半径原子，角反射给 $\mu(u_M)$ 实数，故可固定 $M$ 使
$\lambda_0=\mu(u_M)\ge3G(b)/4$。

## 传到下一道中心割

写 $a_x=\nu_{q,a}(U_x)$。先证明对任意 $\zeta>0$，有充分小的固定 $\delta>0$ 使
$$
    \int \exp\left(\delta\sum_{x\in\Lambda}(a_x-\lambda_0)^2\right)
                 \,d\mathcal M
                     \le C_\zeta \exp(\zeta\delta|\Lambda|).        \tag{3}
$$
由[转移后相邻两割的分离](carry.md#同时读出两类能量)，给定右侧再深一格的中心割及整数 $a$，右侧诸 $U_x$ 的条件均值不再依赖原记录。其预测向量记作 $(a'_x)$。用条件 Jensen，可在 (3) 左侧改用新记录和 $a'_x$ 作上界。在这个中心割上，左右的窗反射到同侧后分别是原窗移动一格所得的 $h_1,h_2$。新记录的权为
$$
       H_c(h_1)\,c_a B_c(|z_{h_2}|^{2a})\,d\lambda .
$$
两侧记号均取新中心参数，仍限于总荷零。以下写 $B^{[a]}=B_c(|z_{h_2}|^{2a})$。由 Cauchy，(3) 左侧至多
$$
    \|H_c(h_1)\|_2\sum_{a\ge0}c_a
      \left(\int (B^{[a]})^2
          \exp\left(2\delta\sum_{x\in\Lambda}
                        (a'_x-\lambda_0)^2\right)\,d\lambda\right)^{1/2}.
                                                                    \tag{4}
$$
第一因子一致有界。对 (4) 内积分，将 $x$ 依照固定子格的剩余类分成 $m$ 色，使同色局部路的边和点均互离。取 Hölder 后只须估一色，指数系数变成 $2m\delta$。在 $(B^{[a]})^2$ 下给定新割记录，左右可见自旋及角边净数分别独立，反射且将左侧角腿共轭以后同分布。因此
$$
         (a'_x-\lambda_0)^2=
          \mathbb E[(U_x-\lambda_0)(U^\theta_x-\lambda_0)
                         \mid \text{新割记录},a].
$$
$U^\theta_x$ 用反射处反向的净数。对这一色再用一次 Jensen，便可在指数内换成两份实际局部变量的乘积。

## 两份自旋的压强比较

令 $\tau=2m\delta$。由于同色的局部路不相交，按 (2) 后面的 Fourier 做法将角净数换回原自旋时，每个局部指数
$\exp(\tau(U_x-\lambda_0)(U^\theta_x-\lambda_0))$
给出一个相乘的局部因子。系数有界，真实局部角指数一致远离零。因而对小 $\tau$，此因子的模至多
$$
          \exp\{\tau F_x+C_M\tau^2\},\qquad
 F_x=\Re\big[(u_M(s_{x+\gamma})-\lambda_0)
              \overline{(u_M(s_{\theta(x+\gamma)})-\lambda_0)}\big].
$$
这里 $s_{\theta(x+\gamma)}$ 按反射回原格路后的顺序读出。两份自旋在各自立方体内可用相同的坐标 $x$ 表示。两份独立的 $\mu$ 下 $\mathbb E F_x=0$。其余插入只剩 $|z_{h_2}|^{2a}|\theta z_{h_2}|^{2a}$，支在所需局部路之外。

为明确体积控制，可只取距 $\Lambda$ 边界大于 $\operatorname{diam}\gamma+2$ 的点作上述估计，边带共 $O_\gamma(l^2)$ 项，在最初的有界指数内直接界掉。给定两份立方体外的真实自旋，里面是最近邻的两份独立 Gibbs 图，边界任意。对每一色 $I$ 和任意 $\eta>0$，有 $\tau_0>0$，使所有充分大的 $l$ 及 $0<\tau\le\tau_0$ 满足
$$
       \log\mathbb E_{\rm in}\exp\left(\tau\sum_{x\in I}F_x\right)
                                  \le \eta\tau|\Lambda| .           \tag{5}
$$
这里 $I$ 只取上述内部点。确实左端导数是相应摄动下的均值。若在某列 $l\to\infty,\ \tau\to0$ 下按体积除过的导数仍大于 $\eta$，按该色格点作平移平均，取局部弱极限。作用有固定有限范围，局部函数连续有界，边界所占比例趋零。故极限满足未摄动的两份独立作用的 Gibbs 条件，且在该子格平移下不变。对一周期的所有平移再平均，两边缘都是[唯一的平移不变临界态](../../continuity/sphere.md#定理) $\mu$。因 $\mu$ 是纯态，每个平移前的边缘也等于 $\mu$。再给定另一整份自旋，条件律还是单份 Gibbs 态，故同样由纯性两份联合律只能是 $\mu\otimes\mu$。于是 $F_0$ 均值为零，矛盾。此论证对所有边界一致，积分导数得 (5)。

先取 $\eta$ 小再取 $\tau$ 小，合并 (5)、二次误差和边带。于是 (4) 内的积分至多
$$
     C_\zeta e^{2\zeta\delta|\Lambda|}
             \left\langle |z_{h_2}|^{2a}|\theta z_{h_2}|^{2a}\right\rangle .
$$
对小盒增大常数即可。右端磁矩的平方根至多 $(C\max(1,a))^a$，由[磁窗的次高斯界](../../continuity/response-volume.md)和宽纪录的二点控制。这一步可先对固定有限柱保留磁矩的实际二阶范数，按柱极限取一致上界后求和。由于 $c_a$ 有两份阶乘分母，(4) 给出 (3)。最后在 (1) 的事件上，由 (2) 有 $\sum (a_x-\lambda_0)^2\ge\alpha|\Lambda|G(b)^2/16$。在 (3) 取更小的 $\zeta$ 即得 (1)。
