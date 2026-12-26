# 二叉分割奇数通量给出整张弱面的响应下界

研究推导，待复核。三维最近邻零场 XY。只对一个实际切面改键。若横幅为 $R$、穿边强度为 $\alpha$、全格临界点积上界为 $C(1+r)^{-p}$，则在 $\alpha R^{2-p}$ 的每个有界区间，跨面的奇数外荷对这张面的对数响应有正常数下界。常数不要求区间很短，也不要求原荷矩有幂次下界。用到[两列定向](../neutrality/euler.md#两套方向)，在第二列上选读一个函数，第一列给出真实的温度导数。

## 结论

在有限连通三维格子子图上取任意正键强 $J\le\beta_c$。取一张坐标平面切口，所有穿面键 $E$ 统一从左指向右，横坐标在边长 $R\ge2$ 的格正方形内，允许只占其中一部分，$J_e\le\alpha\le\beta_c$。两侧除此以外没有连接。取总和为零的整数荷 $q$，其左侧荷的总和为奇数。记 $c(q)=Z(q)/Z(0)$ 为归一化荷配分。取 $1<p<3/2$ 使[全格临界点积的严格幂](../xy/endpoint.md#结论)成立，置 $\kappa=\alpha R^{2-p}$。则
$$
   \boxed{\quad
      B=\sum_{e\in E} J_e\partial_{J_e}\log c(q)
                           \ \ge\ c_0\exp(-C_0\kappa^2).
         \quad}                                                       \tag{1}
$$
常数不依赖图、强度、$q,\alpha,R$。特别当穿边同取 $\alpha$ 时，左边就是 $\alpha \partial_\alpha\log c(q)$。多张平行切面都满足条件时，可将每一张的下界直接相加。

## 真空的通量代价

在一份有向 Taylor 流中用 $I_e$ 表示净流，$n_e$ 表两向总数。用 $\mathbb E_a$ 表示散度为 $a$ 的条件律，置
$$
           \phi_a(t)=\mathbb E_a \exp(\mathrm i t\cdot I),
               \qquad t\in\mathbb R^E .
$$
$\phi_0(t)$ 是角积分加入实相位后的配分比，实且严格正。对任意 $t$ 有
$$
                \phi_0(t)\ge
                        \exp[-\tfrac12\operatorname{Var}_0(t\cdot I)] .
                                                                    \tag{2}
$$
事实上取两份真空，给定合计无向次数表 $k$ 后，和方向、差方向独立同律。因此
$$
              K(u,v)=\phi_0(u-v)\phi_0(u+v)
$$
是正半定核。具体就是把一列方向给出的净流取特征函数，所得条件期望在 $u,v$ 的 Gram 矩阵。取 $u=(t+w)/2,\ v=(t-w)/2$ 用双点 Cauchy，
$$
       \phi_0(t+w)\phi_0(t-w)\ge \phi_0(t)^2\phi_0(w)^2 .
$$
故 $\log\phi_0$ 在任何点的 Hessian 均不小于原点的 Hessian，后者是真空净流协方差矩阵的相反数。积分即得 (2)。

令 $S$ 为横向边长可比于 $l$ 的方块，允许矩形长宽比在 $[1/2,2]$，取穿边落入其中的部分，用 $I(S)$ 表其净数和。记 $\gamma=4-2p>1$。则
$$
           \operatorname{Var}_0 I(S)\le C\alpha^2 l^\gamma .          \tag{3}
$$
确实 $I(E)=0$，且异键有
$$
    \mathbb E_0 I_e I_f
          =-J_eJ_f\langle \sin(\nabla_e\theta)\sin(\nabla_f\theta)\rangle .
$$
由普通四腿配对及 Ginibre，右侧绝对值至多 $C\alpha^2(1+|e-f|_\infty)^{-2p}$。具体地把正弦积写成两个余弦矩之差的一半，两矩各自比同组配对 $G(e)G(f)$ 多至多一项跨组配对，两矩之和至少为同组配对的两倍。于是方差由 $e\in S,f\notin S$ 的绝对和控制。距矩形外 $h$ 步的内点至多 $C l$ 个，每点支付 $C\alpha^2 h^{2-2p}$。对 $1\le h\le C l$ 求和，正给 (3)。

## 从第二列预测第一列

独立取散度为 $q$ 和零的两份流，其净流分别记为 $U,V$，和、差净流记为
$$
                      \sigma=U+V,\qquad \xi=U-V .
$$
给定 $k$ 后两列独立同律。写 $m_e=\mathbb E[\sigma_e\mid k]$，则[准确平方表示](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)给
$$
                  B=\mathbb E\sum_{e\in E}m_e^2/k_e .
$$
因此对只看 $\xi$ 的任意实函数表 $T_e(\xi)$，
$$
       \left|\mathbb E\sum_e \sigma_e T_e(\xi)\right|^2
                         \le B\,\mathbb E\sum_e k_e T_e(\xi)^2.     \tag{4}
$$
本节构造一个使左边等于一的测试。

令 $F(t)=\Re[\phi_q(t)/\phi_0(t)]$。直接微分给
$$
       -\partial_{t_e}F(t)
           =\frac{\mathbb E[\sigma_e\sin(t\cdot\xi)]}{\phi_0(t)^2}.
                                                                    \tag{5}
$$
确实 $\mathbb E[V_e e^{-\mathrm i t\cdot V}]=\mathrm i\partial_{t_e}\phi_0(t)$，因此商求导恰给和方向 $\sigma_e$。对任意 $A\subset E$，写 $\widehat\mu(A)=F(\pi\mathbf1_A)$。用 Walsh 反演得到总质量一的实有符号测度 $\mu$，其变量为 $x\in\{0,1\}^E$，特征为 $(-1)^{\sum_{e\in A} x_e}$。由于两份净流穿面总数分别恒奇、恒偶，有 $\widehat\mu(E\setminus A)=-\widehat\mu(A)$，故 $\mu$ 支于奇数表。下面不要求 $\mu$ 非负。

将横窗补为边长在 $[R,2R]$ 的二次幂正方形，逐次交替二分两个横向坐标，直到单点。对奇数表从根向下每次选唯一奇数子块，最后得到一条键。给每个叶 $e$，沿该叶的祖先链记各步未通向它的子块为兄弟块，记它们在 $E$ 上组成的列表为 $\mathcal S_e$，包含可能的空块。该键被选中的指标正是
$$
    \frac{1-(-1)^{x_e}}{2}
                 \prod_{S\in\mathcal S_e}
                        \frac{1+(-1)^{\sum_{f\in S}x_f}}{2}.
$$
对每个 $e$ 以独立公平选择取列表中一部分块，$A$ 为被取各块的并。上式对 $\mu$ 求和，得到
$\tfrac12\mathbb E_A[F(\pi\mathbf1_A)-F(\pi\mathbf1_A+\pi\mathbf1_e)]$。
对所有叶求和得一。故由 (5)，下式满足 $\mathbb E\sum_e\sigma_e T_e(\xi)=1$，
$$
       T_e(\xi)=\tfrac12\mathbb E_A\int_0^\pi
             (-1)^{\xi(A)}\sin(v\xi_e)\,
                   \phi_0(\pi\mathbf1_A+v\mathbf1_e)^{-2}\,dv ,
                    \qquad \xi(A)=\sum_{f\in A}\xi_f.                \tag{6}
$$

## 最深的奇兄弟块

在 (6) 所有相位处，按 (3) 和二阶范数三角不等式，
$$
    \sqrt{\operatorname{Var}_0(\pi I(A)+v I_e)}
          \le C\alpha\left(1+\sum_{j\ge0}(R2^{-j})^{\gamma/2}\right)
          \le C'\kappa .
$$
每个二进长度至多有常数个兄弟块。故 (2) 给分母下界 $e^{-C\kappa^2}$。另一方面，将一个兄弟块 $S$ 的取舍反过来，$\phi_0$ 的变化至多
$$
         2\Pr_0(I(S)\text{ 为奇数})
                         \le 2\operatorname{Var}_0 I(S).
$$
若只改 $v$，变化至多 $2\Pr_0(I_e\ne0)\le C\alpha^2$。

固定任意奇数总和的整数表 $\xi$。令 $M=C e^{C\kappa^2}$，常数可随行增加。对 (6) 逐项估计如下。

* $\xi_e$ 为偶数时，将分母的 $v$ 换成零，积分为零。故 $|T_e|\le M\alpha^2$。
* $\xi_e$ 为奇数，且所有兄弟块均为偶数时，只有一条这样的键，$|T_e|\le M$。
* 其余奇数叶，取从根到它最深的奇数兄弟块 $S$。若其长边可比于 $l$，反过来取舍这一个块，符号抵消，故 $|T_e|\le M\alpha^2 l^\gamma$。在同一二进长度内这类叶至多 $C(R/l)^2$ 个。因为从这次二分中包含该叶的子块开始，所有更深的兄弟块都是偶数，该叶必是子块中向下递归选出的唯一奇数叶。

由 $\gamma>1$，逐表有
$$
 \begin{aligned}
     \sum_{e\in E}|T_e|^2
       &\le M^2 \left(1+C R^2\alpha^4+
                   C\alpha^4\sum_{l\le 2R\ {\rm 二进}}(R/l)^2 l^{2\gamma}\right)\\
       &\le C e^{C\kappa^2}(1+\kappa^4)
         \le C'e^{C'\kappa^2}.                                      \tag{7}
 \end{aligned}
$$
此处用的是真空二阶方差本身作幅度界。若先开平方，再按叶计算，就不能得到同一估计。

## 最大重数

当 $B>1$ 时 (1) 直接成立。以下取 $B\le1$。令
$$
       b_e=J_e\partial_{J_e}\log c(q)\ge0,\quad
       \mathbb E_q n_e=J_eG(e)+b_e\le\alpha+b_e,\qquad \sum_{e\in E} b_e=B .
$$
对任一方向的箭头数 $n_e^\pm$，第 $j$ 阶下降阶乘矩至多为均值的 $j$ 次方，因删去指定支后得到沿同一偶极的移荷配分比，用[任意背景整数荷对数凹](../xy/interval.md#不同边权及任意荷)即可。真空均值至多 $\alpha$，故四种方向和归属的下降阶乘矩合计对面求和至多
$$
                      C_j (R^2\alpha^j+1).
$$
利用 $\max n\le j+(\sum (n)_j)^{1/j}$，得到
$$
          \mathbb E\max_{e\in E} k_e
                     \le C_j'(1+R^{2/j}\alpha)\le C_j'' (1+\kappa),
$$
最后取固定 $j$ 使 $2/j\le2-p$。将此式与 (7) 代入 (4)，即得 (1)。
