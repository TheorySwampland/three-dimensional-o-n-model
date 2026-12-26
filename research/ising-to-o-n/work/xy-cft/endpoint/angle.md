# 两份球面自旋的平面角 Gram 矩阵

**研究推导，待复核。** 取有限图、零外场、铁磁球面模型，$2\le N\le4$。记 $z_i=s_i^1+\mathrm i s_i^2=r_i e^{\mathrm i\theta_i}$。对整数荷 $L$ 定义
$$
              A(L)=\left\langle e^{\mathrm i L\cdot\theta}\right\rangle.
$$
各 $A(L)$ 非负，且为偶函数。对任意有限多个逐点同奇偶的整数荷 $L$，有
$$
         \boxed{\qquad
         \Big[A\big((L+M)/2\big) A\big((L-M)/2\big)\Big]_{L,M}
                    \succeq 0 .
         \qquad}                                                     \tag{1}
$$
$N=2$ 为[定向数内积](../pole/gram.md#有限图内积)。以下证明还适用于 $N>4$ 且满足下述余方向符号条件的模型。

## 将两份振幅排序

取两份独立球面模型，在每点记两份平面半径为 $r_i,r_i'$，垂直方向的长度为 $u_i,u_i'$，垂直单位向量为 $v_i,v_i'$。给定每点平面半径的**无序对**，在参考测度下用独立均匀符号 $\tau_i$ 选顺序。写
$$
 \begin{aligned}
       r_i'&=c_i(1+a_i\tau_i),&r_i&=c_i(1-a_i\tau_i),\\
        u_i&=h_i(1+b_i\tau_i),&u_i'&=h_i(1-b_i\tau_i).
 \end{aligned}
$$
各系数非负，因 $u_i=\sqrt{1-r_i^2}$。均为零的一对取相应参数零。两份角由独立圆周变量 $\alpha,\delta$ 经 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$ 产生，保持均匀乘积测度。边 $ij$ 上平面部分的指数为
$$
  2J_{ij}c_i c_j\Big[
       (1+a_i a_j\tau_i\tau_j)\cos\nabla_{ij}\alpha\cos\nabla_{ij}\delta
     +(a_i\tau_i+a_j\tau_j)\sin\nabla_{ij}\alpha\sin\nabla_{ij}\delta
                    \Big] .
$$
这里 $\nabla_{ij}\alpha=\alpha_i-\alpha_j$。指数展开后，角函数总是同一实函数在两组角上的乘积，前面的多项式关于 $\tau$ 各项系数非负。

还须检查垂直方向。写 $X_{ij}=v_i\cdot v_j,\ X_{ij}'=v_i'\cdot v_j'$，对应指数为
$$
 J_{ij} h_i h_j\Big[
    (1+b_i b_j\tau_i\tau_j)(X_{ij}+X_{ij}')
           +(b_i\tau_i+b_j\tau_j)(X_{ij}-X_{ij}')\Big] .
$$
需要的余方向符号条件为，在两份独立均匀方向的**乘积参考测度**下，对一切非负整数 $p_e,q_e$ 有
$$
       \int \prod_e (X_e+X_e')^{p_e}(X_e-X_e')^{q_e}\ge0 .           \tag{2}
$$
$N=2$ 时无这一项。$N=3$ 时 $v_i$ 为符号，用 $s_i=(v_i+v_i')/2,\ t_i=(v_i-v_i')/2$，则 $X_e+X_e'$ 和 $X_e-X_e'$ 分别是 $2(s_i s_j+t_i t_j)$ 和 $2(s_i t_j+t_i s_j)$。每点全部混合矩非负。$N=4$ 时垂直方向为圆周，角取 $\gamma\pm\eta$，则两种因子为 $2\cos\nabla_e\gamma\cos\nabla_e\eta$ 和 $-2\sin\nabla_e\gamma\sin\nabla_e\eta$。积分为实平方乘 $(-1)^{\sum q_e}$ 及正数，负号时由全体角反号知平方为零。

故积去垂直方向和 $\tau$ 后，平面角核仍是非负系数的同函数乘积之和。有限图的展开绝对可积。以 $\sum_L d_L e^{\mathrm i L\cdot\alpha}$ 及其在 $\delta$ 上的共轭测试，得非负二次型。每一项相位写回物理两层为
$$
            \tfrac12 (L-M)\cdot\theta+\tfrac12 (L+M)\cdot\theta' .
$$
同奇偶保证这确是两层的整数荷。除去两份配分即得 (1)。

## 与实际磁矩的比较

设每点的入射耦合之和至多 $D$。对任意实际磁腿表 $P$，记净荷为 $[P]$、实际磁矩为 $C(P)$，每枚腿仍含一份半径。则对任意固定有限 $N\ge2$ 都有
$$
                c_{N,D,|P|} A([P])\le C(P)\le A([P]).              \tag{3}
$$
事实上先展开全部平面角的边权按荷平衡积分，得到非负项。给定其中的边重数、各垂直单位方向和其余点半径，每点的径向积分是单点先验乘 $r_i^{n_i}$ 和介于 $e^{-D},e^D$ 间的垂直边因子，$n_i\ge0$。在此积分中再乘任意固定幂 $r_i^m$，比例至少为 $e^{-2D}\mathbb E_0 r_i^m$，由单变量同向单调性即得。逐点使用便得下界，上界由 $r_i\le1$。这也说明同点相反两腿在以下比较中可以按净荷取相位，其实际幅度由 (3) 控制。

## 两枚同号腿作中介

令 $P,Q,T,S$ 都是两枚正腿，点位任意，允许重合。写 $F(P,Q)=C(P-Q)$。取 (1) 中的 $L_0=P-Q$、$L_T=P+Q-2T$，相位中用净荷。由 Cauchy–Schwarz 及 (3)，对任意非负有限权 $\pi$ 有
$$
 \boxed{\quad
  \left(\sum_T \pi(T)F(P,T)F(Q,T)\right)^2
      \lesssim F(P,Q)
          \sum_{T,S}\pi(T)\pi(S)F(T,S) C(P+Q-T-S) .
 \quad}                                                             \tag{4}
$$
常数只依赖 $N,D$。其中 $A(0)=1$，交叉内积在左右两层的相位是 $P-T,T-Q$，中介之间的相位是 $P+Q-T-S,S-T$。取热力学极限时只须传递 (4) 的实际磁矩。此式不要求一般球面点积的增边单调性。对于 $N\ge5$，此处没有得到无条件的 (4)。事实上，当余方向的维数至少三时，(2) 在一般有限图上有 Sylvester 反例，见 [Tomar §1.2](https://hexagonmath.org/pdf/2611.01234v2#page=2) 对 G. S. Sylvester, *The Ginibre inequality*, Comm. Math. Phys. **73** (1980), 105–114 的说明。证明 (1) 实际只需在垂直指数全部求和后，排序符号的各项积分非负。一般有限图上的 (2) 比这个条件更强。

## 不损失外腿的真矩版

事实上 (4) 的常数可取一，且不需有界入射强度。可以把 $P,Q,T,S$ 都改为任意固定的同次数纯正荷表，表内允许任意同点。采用[普通二点和一访的逐项积](../../non-gaussianity/reconnect/product.md#有限图上的结论)与[一端移位](../../non-gaussianity/radiallaw/endpoint.md#一端移位)的半径分配，保留整套中介。具体有原格的内积表示
$$
 \boxed{\begin{aligned}
         (e,e)&=F(P,Q),\\
         (e,v_T)&=F(P,T)F(Q,T),\\
         (v_T,v_S)&=F(T,S) C(P+Q-T-S).
 \end{aligned}}                                                     \tag{5}
$$
这正是[圆模型的定向数公式](../pole/gram.md#有限图内积)的球面真腿版本。允许各点有任意确定的非负总半径。

在 (1) 的角测试内仍取 $L_0=P-Q,L_T=P+Q-2T$。关于行列指标 $0,T$，在角积分前把每个中介 $T$ 的那一行、那一列都乘 $\prod_{i\in T}r_i r_i'$，与排序符号无关。全部矩阵元都乘 $\prod_{i\in P}r_i'$。再对 $Q$ 的每枚标签 $i$，逐项乘以下列矩阵
$$
        c_i\big(\mathbf1\mathbf1^{\mathsf T}
                    +a_i\tau_i d d^{\mathsf T}\big),\qquad
                 d_0=1,\quad d_T=-1 .
$$
也就是在 $00$ 及 $TS$ 上乘 $r_i'$，其余交叉处乘 $r_i$。这些乘子的排序符号展开每项都是正半定矩阵乘一个符号单项式。逐项乘积仍满足此性质，可用张量积实现。把两组角积分、垂直方向积分及符号平均按第一节进行，仍得正半定矩阵。把各项相位写回两层时，$P$ 总在第二层，$Q$ 恰在 $0T,T0$ 时单独换至第一层。每出现一份中介，两层各有一份相应标签。故乘子正好给出每一层所有实际腿的半径，包括同点相反符号。即得 (5)。
