# 披露比例在中点处的熵 Hessian

**研究推导，待复核。** 采用[中点似然与箭数之差](likelihood.md)的模型。这里让每条边的披露比例分别变化。两份流的披露律之间的相对熵在中点处有半正定 Hessian，以对称的比例差计恰为箭数差的条件均值矩阵的两倍。把这条式子改作沿温度的导数时，还会出现一项总箭数与对数似然平方的协方差。这个协方差的大小尚未确定。

## 逐边改变观察比例

有限连通图上 $J_e>0$，用 $f_t(b)$ 表示逐边强度 $t_eJ_e$ 的 XY 未归一 Fourier 系数，$b$ 是总和零的整数荷表。取一对点荷 $p=x-y$。观察比例 $0<t_e<1$，令
$$
   Q_t(b)=\frac{f_t(b)f_{1-t}(b-p)}{f_1(p)},\qquad
   P_t(b)=\frac{f_t(b)f_{1-t}(b)}{f_1(0)},\qquad
   I(t)=D_{\rm KL}(Q_t\Vert P_t).
$$
这是有源流和真空流分别逐箭独立抽取后，已抽部分的净流出表。$I$ 在每个坐标不减，因为减少披露量也可在已披露的流内再抽稀，而在给定 $b$ 时已披露的流有相同的条件律。

以下不带比例下标时取全部 $t_e=1/2$。令 $f=f_{1/2}$，$Q=Q_{1/2}$，$G=f_1(p)/f_1(0)$，
$$
   L(b)=\log\frac{f(b-p)}{f(b)},\qquad
   H_e(b)=\left.\partial_{t_e}\log f_t(b)\right|_{t=1/2}/2,\qquad
   S_e(b)=H_e(b-p)-H_e(b).
$$
$H_e$ 即半份强度的有向表在给定散度下该边总箭数的均值。对 $I$ 有
$$
 \boxed{\qquad
   I(1/2)=\log(1/G),\qquad
   \partial_e I(1/2)=-2\mathbb E_Q L S_e,\qquad
   \partial_e\partial_j I(1/2)=8\mathbb E_Q S_e S_j .
       \qquad}                                                     \tag{1}
$$
故 Hessian 为[箭数条件均值矩阵](likelihood.md#只用指定时刻的三个式子)的八倍，若改用 $2t-1$ 为自变量则是两倍。

确实令 $L_t(b)=\log[f_{1-t}(b-p)/f_{1-t}(b)]$，则 $I(t)=\log(1/G)+\mathbb E_{Q_t}L_t$。对合 $b\mapsto p-b$ 使 $L_t$ 对每个 $t$ 都变号，使 $Q_t$ 变为 $Q_{1-t}$，故 $Q$ 与二阶导后的 $Q_t$ 在中点都在该对合下不变。又
$$
   \left.\partial_e L_t\right|_{1/2}=-2S_e,
         \qquad \left.\partial_e Q_t\right|_{1/2}=-2S_e Q.
$$
乘积的两项二阶导数都在积分后消掉，剩下交叉项就给出 (1)。这里及下文可局部逐项微分。对数似然按[真键移荷 (1)](../xy/coin.md#结论)至多随 $\|b\|_1$ 线性增长。在各比例固定于开区间内的紧集时，给定 $b$ 后箭数的一切固定矩至多为 $\|b\|_1$ 的多项式。事实上给 $b$ 选一份沿树走的表作分母下界，取 $M=1+\|b\|_1$，下界至少 $e^{-C M\log(2M)}$，而总箭数超过 $CM$ 的部分用无条件阶乘尾，取足够大的系数。$Q_t$ 自身仍有阶乘尾。

由 (1)，任意实列 $a$ 有
$$
    (a\cdot\nabla I)^2\le \tfrac12\mathbb E_Q L^2\,
                                 a^{\mathsf T}\nabla^2 I\,a ,
             \qquad \mathbb E_Q L^2\le C(1+\log^2(1/G)).
$$
最后一项用 $\mathbb E_Q e^{\pm L}=1/G$ 再积尾。这里的导数只在中点读。中点以前的熵梯度有[时间积分预算](bridge.md#不加卷积而改读数时刻)，(1) 仍没有给出整个区间上的凸性。

## 改逆温度时的协方差

把普通图 $J_e$ 改为 $\beta J_e$，以下下标 $\beta$ 只提示这个变化。仍在中点对有源有向表逐箭抛币，记 $N$ 为原表的总箭数，$V_\beta=\mathbb E_Q L^2$。有
$$
    \boxed{\qquad
      \partial_{\log\beta} V_\beta
           +\mathbf1\cdot\nabla I_\beta(1/2)
          =\operatorname{Cov}_{p,\beta}(N,L^2)
          =\operatorname{Cov}_{p,\beta}
                 (N,\operatorname{Var}(L\mid\text{原表})) .
            \qquad}                                                \tag{2}
$$
对表权微分给第一个协方差，对 $L$ 本身微分则给 $\sum_e S_e$，用 (1) 即得。给定原表时把抛币全部取补，$L$ 变号，故条件均值为零。

特别取三维最近邻 XY，$J_e=1$，若 $[a,b]$ 是假设中间开温带内的紧区间，取相距 $R$ 的两点和足够大的有限自由盒，令 $G_a$ 至少是全格 $G_a$ 的一半。由[多项式下界](../../../ising-to-o-n/work/infrared/scale.md)及温度单调性，
$$
  \left|\int_a^b
      \big[\mathbf1\cdot\nabla I_\beta(1/2)
           -\operatorname{Cov}_{p,\beta}(N,L^2)\big]d\log\beta
        \right|\le C_a\log^2(2+R).
$$
这里所用有限盒允许依赖于 $R$，选定以后在整个积分中不变。若要把相同比例上的梯度估到对数的固定幂，因而也可以只估这个总箭数协方差的温度积分。

## 二阶导的点态条件矩

另取半强度下的 $V_{ej}(b)=\operatorname{Cov}(N_e,N_j\mid b)$。在 $Q$ 下，以 $N_e$ 表示整份表的边总数，由[条件方差的分解](likelihood.md#只用指定时刻的三个式子)，
$$
        \tfrac18 \nabla^2 I(1/2)=
             \operatorname{diag}(J_e\partial_{J_e}\log G)
                     -2(\mathbb E_Q V-\mathbb E_P V).
$$
这里 $P=P_{1/2}$。若积分前即有
$$
        \mathbf1^{\mathsf T}(\mathbb E_Q V-\mathbb E_P V)\mathbf1
                         \ge -C\sum_e J_e\partial_{J_e}\log G
$$
就能对 $\mathbf1\cdot\nabla I(1/2)$ 使用该页的 (1) 末行上界，再用 (2) 换成温度积分。二阶导的半正性自身仅给条件方差差的另一侧。
