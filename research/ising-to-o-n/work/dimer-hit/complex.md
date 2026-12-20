# 四分量铁磁球面的平面荷源实稳定性

## 定理

取任意有限图，$J_{ij}=J_{ji}\ge0$，$J_{ii}=0$，在各点放单位球面 $S^3$ 上均匀自旋 $(X_i,Y_i,U_i,V_i)$。写
$$
   z_i=X_i+\mathrm iY_i,\qquad w_i=U_i+\mathrm iV_i .
$$
允许 $U,V$ 两轴各点有任意实场 $b_i,c_i$。定义
$$
 Z(p,q)=\int\exp\left(
    \sum_{i<j}J_{ij}\operatorname{Re}(\bar z_i z_j+\bar w_i w_j)
      +\sum_i(b_iU_i+c_iV_i+p_i z_i+q_i\bar z_i)\right)\prod_i d\omega_i .
$$
这里 $p_i,q_i$ 是互相独立的复变量，$\omega$ 是归一球面概率。则
$$
 \boxed{\qquad
       Z(p,q)\ne0\quad
        \text{若全部 }\operatorname{Re}p_i,\operatorname{Re}q_i>0 .
 \qquad}                                                             \tag{1}
$$
事实上 $Z(-\mathrm i x,-\mathrm i y)/Z(0,0)$ 是实稳定多项式的紧一致极限。这里实稳定指实系数、所有变量都在开上半平面时非零。将 $p_i z_i+q_i\bar z_i$ 写成 $h_iX_i+k_iY_i$，(1) 等价于各点 $\operatorname{Re}h_i>|\operatorname{Im}k_i|$，仍允许另两轴任意实场。

以下证明先处理一个有限次多项式，并保留另一对实场。与[三分量的平面荷源](../continuity/heisenberg.md)相比，关键是把同一复高斯的第二个分量放入随机矩阵的对角。证明没有对五个或更多分量作同样的结论。

## 一个多仿射多项式

设 $A$ 是 $n$ 阶实完全正矩阵，即
$$
             A=\sum_{\ell=1}^r d_\ell d_\ell^{\mathsf T},
                         \qquad d_\ell\in[0,\infty)^n .
$$
允许奇异。取任意 $a\in\mathbb C^n$，令 $D=\operatorname{diag}(t_i)$，$M=D(I-AD)^{-1}$。定义
$$
 F_{A,a}(x,y)=
  [t_1\cdots t_n]\,
       \frac{\exp\left(-x^{\mathsf T}M y+a^*M a\right)}
                        {\det(I-AD)^2}.                              \tag{2}
$$
这里共轭只作用在固定参数 $a$ 上。则 $F_{A,a}$ 在 $2n$ 个变量上多仿射且实稳定。无需对 $x,y$ 作超调和限制。

令 $G_{ij}$ 为互相独立的中心圆复高斯，$\mathbb E|G_{ij}|^2=A_{ij}$，包括对角及两个不同的方向。再取与 $G$ 独立的中心圆复高斯向量 $\zeta$，协方差 $\mathbb E\zeta_i\bar\zeta_j=A_{ij}$。写
$$
              W=G+\operatorname{diag}(\zeta+a) .
$$
证明分两步。第一步是恒等式
$$
 \boxed{\quad F_{A,a}(x,y)=(-1)^n
       \mathbb E\det\begin{pmatrix}
              \operatorname{diag}x & W\\
              W^* & \operatorname{diag}y
                         \end{pmatrix} .\quad}                        \tag{3}
$$
第二步用 $A$ 的完全正性分解 $W$ 的协方差，以保持实稳定性的方式逐个做完期望。

## 行列式的系数

将 (3) 的行列式按对角变量展开。选取等势两集 $I,J\subseteq[n]$，相应项为
$$
            (-1)^{n-|I|}x_{I^c}y_{J^c}\,\mathbb E|\det W_{I,J}|^2 .
$$
下标集表示变量的乘积。先给定 $\zeta$，在两个行列式的展开中，所选 $G$ 的有向位置集合必须相同，否则独立中心性使该项为零。剩下的位置都走对角，故两份置换相同，符号相乘为正。于是
$$
 \mathbb E|\det W_{I,J}|^2
    =\sum_{B\subseteq I\cap J}
          \operatorname{per} A_{I\setminus B,J\setminus B}
             \ \mathbb E\prod_{i\in B}|\zeta_i+a_i|^2 .                \tag{4}
$$
右侧是普通积和式。由圆复高斯积分，
$$
    \mathbb E\exp\Big(\sum_i t_i|\zeta_i+a_i|^2\Big)
              =\frac{\exp(a^*M a)}{\det(I-AD)} .
$$
此式可先在正定矩阵上完成平方，再由多项式矩连续性传至半正定情形。

另一方面，
$$
 [t_1\cdots t_n]\,
    \frac{\exp(-x^{\mathsf T}M y)}{\det(I-AD)}
   =\sum_{|I|=|J|}(-1)^{n-|I|}x_{I^c}y_{J^c}\operatorname{per} A_{I,J}.
$$
确实，行列式倒数的对数枚举有向圈，每个圈上各点带相应 $t_i$。指数的另一项枚举有向路，每个顶点也带 $t_i$，起点带 $-y_i$、终点带 $x_j$，这用 $M$ 对称。允许单点路径。抽取平方自由系数强制各圈、路互不相交并覆盖全部点。于是出发弧的行集为 $I$，到达弧的列集为 $J$，弧表恰为一个 $I\to J$ 的双射。路径数为 $n-|I|$。两份级数相乘，令第二复高斯所用的点集为 $B$，在其余点取刚才的弧表。所得正是 (4) 对所有 $I,J$ 求和的结果，证明 (3)。

## 协方差的正秩一分解

写 $W_0=W-\operatorname{diag} a$。由构造，
$$
 \mathbb E(W_0)_{ij}\overline{(W_0)_{kl}}
            =A_{ij}\delta_{ik}\delta_{jl}
                +A_{ik}\delta_{ij}\delta_{kl}.                       \tag{5}
$$
对 $A$ 的每个因子 $d=d_\ell$，取独立的随机复数 $z_i$，以概率 $1/2$ 取零，否则取 $\sqrt{2d_i}$ 乘均匀四次单位根。则
$$
 \mathbb E(z_i\bar z_j)\overline{(z_k\bar z_l)}
      =d_i d_j\delta_{ik}\delta_{jl}+d_i d_k\delta_{ij}\delta_{kl}.
$$
当四个下标相同时用 $\mathbb E|z_i|^4=2d_i^2$。因 $z$ 只取有限多个值，把各值的概率平方根吸收到矩阵中，再对 $\ell$ 合并，得到有限个正半定秩一矩阵 $L_s=v_s v_s^*$，使 (5) 等于 $\sum_s (L_s)_{ij}\overline{(L_s)_{kl}}$。零矩阵可以去掉。故有如下分布恒等，
$$
                      W_0\ \overset{\rm law}=\ \sum_s \xi_s L_s ,
                                                                         \tag{6}
$$
其中 $\xi_s$ 是独立的标准圆复高斯。两边都是中心圆复高斯阵列，协方差相同就足够。这里必须同时匹配普通独立元及第二个高斯向量的对角相关项。

## 积掉一个复标量

引入辅助变量 $u_s,v_s'$，令
$$
   P=\det\begin{pmatrix}
       \operatorname{diag}x+\sum_s u_s L_s &\operatorname{diag} a\\
       \operatorname{diag}\bar a &\operatorname{diag}y+\sum_s v_s' L_s
                \end{pmatrix}.
$$
这是实系数多仿射实稳定多项式。实变量时矩阵厄米，故系数实。各变量乘的矩阵都为正半定秩一，因而对各变量分别仿射。全部变量在上半平面时矩阵的虚部严格正定，故行列式非零。

由 (6)，(3) 中的期望行列式等于
$$
                \left.\prod_s(1-\partial_{u_s}\partial_{v_s'})P
                                         \right|_{u=v'=0}.            \tag{7}
$$
事实上在两个对角块上分别取列向量 $l=(v_s,0)$、$r=(0,v_s)$，对任意矩阵 $H$ 先计算
$$
 \mathbb E_{\xi_s}\det(H+\xi_s l r^*+\bar\xi_s r l^*)
  =\left.(1-\partial_u\partial_v)\det(H+u l l^*+v r r^*)\right|_{u=v=0}.
$$
两个秩一加项的混合系数交换右边行向量恰好反号，常数项不变，一次项期望为零。也可先对可逆 $H$ 用二阶行列式引理，再连续延拓。逐个积分即可，式中其余变量与微分均可保留。

对多仿射实稳定多项式，$(1-\partial_u\partial_v)|_{u=v=0}$ 保持实稳定性或给零。为直接证明，将其余变量固定在开上半平面，给 $u,v$ 同时代入 $z+\mathrm i\epsilon$，$\epsilon>0$。所得一元多项式次数至多二，所有根的虚部都严格负。常数项不可能等于二次项系数，否则二次情形的两根乘积为一，而一根与其倒数的虚部异号。低次情形用常数项非零即可。故在该平移后应用所述操作，结果对其余变量在开上半平面时非零。取 $\epsilon\downarrow0$，由 Hurwitz 定理得结论。式 (7) 中 $\prod_i x_i y_i$ 的系数始终为一。这证明 (2) 的实稳定性。

## 从高斯矩回到单位球面

取充分大正整数 $m$，记 $A=(m I-J/2)^{-1}$。它完全正，因为
$$
       (m I-J/2)^{-1/2}
          =m^{-1/2}\sum_{k\ge0}\binom{2k}k
                               \frac{(J/(2m))^k}{4^k}
$$
逐项非负，取该矩阵的各列为完全正分解即可。此后 $n$ 取原格点数。以两支互相独立的中心圆复高斯 $z,w$ 为先验，协方差矩阵均为 $A$。各点置 $R_i=|z_i|^2+|w_i|^2$，$\rho_i=(b_i+\mathrm i c_i)/2$。高斯积分给
$$
 \begin{aligned}
  &\mathbb E\exp\left(p^{\mathsf T}z+q^{\mathsf T}\bar z
                +\rho^* w+\rho^{\mathsf T}\bar w+\sum_i t_i R_i\right)\\
  &=\exp(p^{\mathsf T}Aq+\rho^* A\rho)\,
     \frac{\exp\left((Ap)^{\mathsf T}M(Aq)+(A\rho)^*M(A\rho)\right)}
                   {\det(I-AD)^2}.
 \end{aligned}                                                       \tag{8}
$$
这用 $(A^{-1}-D)^{-1}=A+AMA$。复源可由实场完成平方后解析延拓。

用 $\prod_i R_i^m$ 重权，对应取 (8) 中 $\prod_i t_i^m$ 的系数再乘 $(m!)^n$。将每个指标重复成 $m$ 个有编号克隆，在克隆间复制 $A$ 的行列及 $Ap,Aq,A\rho$ 的行，记复制为上标 $\# $。$A^\#$ 仍完全正。复制在 (2) 的级数中等于用每组 $m$ 个独立变量之和代替原变量，因为圈与路径上每次经过该指标都独立地选择一个克隆。故 (8) 经此重权后的值恰为
$$
    \exp(p^{\mathsf T}Aq+\rho^* A\rho)\,
      F_{A^\#,(A\rho)^\#}\left(\mathrm i(Ap)^\#,\mathrm i(Aq)^\#\right).
                                                                        \tag{9}
$$
克隆的平方自由系数已包含 $(m!)^n$。各个 $A_{ii}>0$，所以 (1) 的开半平面条件保证 (9) 两组多项式变量的虚部均正。

最后将 (9) 除以其在 $p=q=0$ 的值。在原高斯密度中暂时去掉非对角作用，则乘上 $\prod_i R_i^m$ 后，独立的 $R_i$ 服从形状 $m+2$、率 $m$ 的 Gamma 律，方向独立均匀，$R_i\to1$ 依概率成立。恢复非对角作用正好是各实分量上的 $J_{ij}$ 相互作用。在固定复源紧集上，全部相互作用与源的指数权模长至多为 $\exp(C+C\sum_i R_i)$，其二阶矩对充分大的 $m$ 一致有界。由此比值紧一致收敛到 $Z(p,q)/Z(0,0)$。因为 $\|A\|\to0$，也可去掉 $\exp(p^{\mathsf T}Aq)$ 再取极限。令 $p=-\mathrm i x,q=-\mathrm i y$，剩下的是实稳定多项式的紧一致极限。极限在原点为一，故由 Hurwitz 定理得到 (1)。

## 非圆复高斯的厄米行列式

还有一个独立的随机矩阵推论。这里改用[锥管波算子](../continuity/cone-heat.md)。保留 $A=\sum_\ell d_\ell d_\ell^{\mathsf T}$ 和 $G$，取独立的标准圆复高斯 $\xi_\ell$，与 $G$ 独立。将原 $\zeta$ 换为
$$
   \zeta_i=\sum_\ell d_{\ell i}
      (\alpha_{\ell i}\xi_\ell+\gamma_{\ell i}\bar\xi_\ell),
       \qquad |\alpha_{\ell i}|+|\gamma_{\ell i}|\le1 .
$$
特别允许每个复标量的实线性收缩，系数可随位置改变。仍写 $W=G+\operatorname{diag}(\zeta+a)$。则在全部 $2n$ 阶厄米矩阵组成的实空间上，
$$
   H\longmapsto \mathbb E\det\left(
     H+\begin{pmatrix}0&W\\W^*&0\end{pmatrix}\right)                   \tag{10}
$$
沿正定锥双曲，这里按常规齐次化，即把随机项乘一个实变量。原先的 (3) 是对角 $H$ 的特例，这里不要求 $A^{-1}$ 的符号条件。

**一个波算子。** 以迹配对写二阶常系数算子的符号，$K$ 为 $2n$ 阶厄米对偶变量，分为 $11,12,21,22$ 四块。对任意两个 $n\times2$ 复矩阵 $L,R$，置
$$
   p=\operatorname{tr}L^*K_{11}L,\quad r=\operatorname{tr}R^*K_{22}R,
   \quad B=L^*K_{12}R,\quad
   q(K)=pr-\|B\|_{\rm HS}^2-2\operatorname{Re}\det B .
$$
这是允许的波算子符号。事实上
$$
 \|B\|_{\rm HS}^2+2\operatorname{Re}\det B
        =|B_{11}+\bar B_{22}|^2+|B_{12}-\bar B_{21}|^2 .
$$
当 $K\succeq0$ 时，右侧至多为 $B$ 的两个奇异值之和的平方，因 $B$ 是 $\sqrt K\binom L0,\sqrt K\binom0R$ 的交叉 Gram 矩阵，该平方至多为 $pr$。故取 $(p+r)/2$ 为时间分量，$(p-r)/2$ 及上列两个复数的实虚部为五个空间分量，在正半定 $K$ 上满足 Lorentz 锥条件。由对偶性，波算子的方向满足所引定理的式 (1)。

在行列式上，交换两个求导矩阵元的列会使结果反号。下式中的符号等价指其差对应的微分算子消去行列式。因此
$$
   pr\equiv-\|B\|_{\rm HS}^2,\qquad
   \det B\equiv2B_{11}B_{22},\qquad
   -q/2\equiv\|B\|_{\rm HS}^2+2\operatorname{Re}(B_{11}B_{22}).       \tag{11}
$$
这些恒等式可先把厄米空间复化到所有矩阵上，再对两个秩一方向使用列交换。常系数微分可交换，故替换也适用于指数。

**配准协方差。** 逐个 $\ell$ 计算，省去该下标。独立为每个 $i$ 选取一个符号 $\sigma_i$ 和一个复相位 $\theta_i$，使
$$
  \mathbb E(\theta_i\mathbf1_{\sigma_i=+})=\alpha_i,\qquad
  \mathbb E(\theta_i\mathbf1_{\sigma_i=-})=\gamma_i .
$$
可分别用概率 $|\alpha_i|,|\gamma_i|$ 选对应符号和相位，余下概率选正号及等概率相反相位。再独立取各个 $z_i$，相位均匀取四次单位根，且
$$
       \mathbb E |z_i|^2=d_i,\qquad
       \mathbb E |z_i|^4=d_i^2(1+|\alpha_i|^2+|\gamma_i|^2).
$$
只须使模平方在零和一个正值之间取值，$d_i=0$ 时直接取零。$L$ 的第 $i$ 行只在 $\sigma_i$ 所指的列取值 $z_i$，正号指第一列，负号指第二列。$R$ 的第 $i$ 行为对应 $L$ 行乘 $\bar\theta_i$。

写 $T=K_{12}$、$\eta_i=d_i(\alpha_i\xi+\gamma_i\bar\xi)$，其中 $\xi$ 是一个标准圆复高斯。展开 (11) 的右侧再平均得
$$
 \begin{aligned}
  \mathbb E\|B\|_{\rm HS}^2
     &=\sum_{i,j}d_i d_j |T_{ij}|^2
                        +\mathbb E\Big|\sum_i\bar\eta_i T_{ii}\Big|^2,\\
  2\mathbb E(B_{11}B_{22})
     &=\mathbb E\Big(\sum_i\bar\eta_i T_{ii}\Big)^2
                         -\sum_i\mathbb E(\bar\eta_i^2)T_{ii}^2 .
 \end{aligned}
$$
第一式中互异指标的对角交叉项只在符号相同时保留，四个指标全相同的情形由指定的四阶矩补足。第二式只收相反符号。最后一项的算子消去行列式，因为同一矩阵元求了两次导数。故对所有 $\ell$ 求和，平均后的 $-q/2$ 等价于
$$
          \tfrac12\mathbb E\left(
              2\operatorname{Re}\operatorname{tr}
                  \big((G+\operatorname{diag}\zeta)^* T\big)\right)^2 .
$$
这恰为 (10) 的中心高斯平移算子取指数前的符号，由实高斯矩母函数即可验证。所有波算子只用有限个可能值，故可依次应用其指数，齐次化时同乘齐次变量的平方。最后平移常数厄米项，得到 (10)。
