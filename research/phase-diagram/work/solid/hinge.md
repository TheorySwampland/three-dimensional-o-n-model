# 整键删除控制单轴反射后的两种荷比例

研究推导，待复核。三维最近邻零场 XY。这里每条边的余弦项都取正系数，允许其角度为两端的差或两端的和。翻转一根轴时可以先把整条键删去，再按另一种符号恢复。这样，两端之间两种荷的相对权重变化只付**各自原背景的整键热响应**。检验不依赖反射后的荷矩和与反射前相当。

## 两种荷

有限图上给每条真键 $f=ij$ 定 $\epsilon_f=\pm1$，强度 $0<J_f\le B$，其指数项为
$$
        J_f\cos(\theta_i-\epsilon_f\theta_j)
             =J_f(Y_iY_j+\epsilon_f X_iX_j),
        \qquad Y_i=\cos\theta_i,\quad X_i=\sin\theta_i .
$$
反号键集记为 $A$。记 $\langle\cdot\rangle_A$ 为相应概率期望，$c_A(a)=\langle\cos(a\cdot\theta)\rangle_A$，允许总荷非零。对不同的 $x,y$ 及 $n=1,2$，置
$$
 \begin{aligned}
        u_A&=c_A(n x-n y),\qquad v_A=c_A(n x+n y),\\
        H_A&=u_A+v_A=2\langle\cos(n\theta_x)\cos(n\theta_y)\rangle_A,\\
        W_A&=u_A-v_A=2\langle\sin(n\theta_x)\sin(n\theta_y)\rangle_A,\\
        r_A&=u_A/H_A,\qquad b_i(A)=J_i\partial_{J_i}\log H_A .
 \end{aligned}
$$
$H_A>0$ 时才取最后两个量。每个 $c_A(a)\ge0$ 且随每个实际键强度不减。前者由指数的 Fourier 展开。后者用[双角平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)的证明，逐边把角差换成相应整数角度即可。具体地，设 $C_a=\cos(a\cdot\theta)$，若 $d$ 为待测键角度对应的整数荷，则
$$
  Z_A^2\operatorname{Cov}_A(C_a,C_d)=
   2\sum_n\prod_f\frac{(2J_f)^{n_f}}{n_f!}
       \left(\int \sin(a\cdot\theta)\sin(d\cdot\theta)
                \prod_f\cos(\theta_i-\epsilon_f\theta_j)^{n_f}
                                                     \,d\theta\right)^2 .
$$
在乘积内 $i,j$ 是该 $f$ 的两端。特别整个未归一导数关于所有真实强度的系数都非负。

若 $A'=A\mathbin\triangle\{e\}$ 只差一条反号，删去 $e$ 后记下标为 $-$。则有
$$
 \boxed{\begin{aligned}
      |W_A-W_{A'}| &\le H_A+H_{A'}-2H_- ,\\
      |r_A-r_{A'}| &\le
        \frac{H_A-H_-}{H_A}+\frac{H_{A'}-H_-}{H_{A'}}
                       \le e^{2B}[b_e(A)+b_e(A')] .
 \end{aligned}}                                                       \tag{1}
$$
确实向量 $(u_A,v_A)$ 与 $(u_{A'},v_{A'})$ 都逐项大于等于 $(u_-,v_-)$。若 $H_->0$，将各向量归一时都有质量 $H_-/H_A$ 或 $H_-/H_{A'}$ 来自同一比例 $r_-$。若 $H_-=0$，第二行第一步自动成立。最后一步用上一式的系数非负性把删键后至原强度的导数上界成末值乘 $e^{2B}$，配分比由角积分逐项比较。

## 穿过一张面

取 $x=0,y=4Re_1$，自由盒 $Q_{a R}$，$a\ge 10$ 固定。取整数 $R\le s\le 2R$，切面 $D$ 为从第一坐标 $s$ 到 $s+1$ 的全部穿边。每条真键取同一 $\beta$。对 $A\subseteq D$，把 $y$ 所在整侧的角反号即互换 $u_A,v_A$ 并把反号集换成 $D\setminus A$。故
$$
             H_{D\setminus A}=H_A,\qquad
               r_{D\setminus A}=1-r_A,\qquad r_\emptyset=1.
$$
最后一个等式来自普通图的整体转角不变性。

在假设开温带内的紧区间，存在统一 $C$，对任意上述 $A$ 均有
$$
          H_A\ge R^{-C},\qquad
    \int_{\beta_1}^{\beta_2}\sum_{e\subset Q_{a R}} b_e(A)
                                          \,d\log\beta\le C\log R . \tag{2}
$$
只留横坐标为零的一条穿边，把其余穿边全部删去。这时可在必要时反射整侧，得到普通图的 $n$ 阶荷矩。两侧全强纵段可用[强段 (5)](onset.md#每次把子层数加倍)，再用三角乘积及穿边的单键下界，普通点积至少为 $cR^{-8}$。由[双荷的四次方下界](complete.md#同时横移的子层)，双荷也有固定幂下界。用刚证单调性恢复全部键即得第一式。第二式对 $\log H_A$ 积分，用 $H_A\le 2$。

沿任意从空集到全 $D$、每步只翻一条键的途径，写 $A_i$ 为第 $i$ 步以前的反号集，$e_i$ 为所翻的键。由 (1)
$$
              1\le e^{2B}\sum_i
                      [b_{e_i}(A_i)+b_{e_i}(A_{i+1})].             \tag{3}
$$
这是有源荷比例检验。特别按均匀随机排列依次翻过所有键，$N=|D|$，$\mathbb E_j$ 取均匀 $j$ 元子集 $A$，由补集对称可写成
$$
           \sum_{j=0}^{N-1}\frac1{N-j}\,
                 \mathbb E_j\sum_{e\in D\setminus A} b_e(A)
                                               \ge \tfrac12 e^{-2B}. \tag{4}
$$
同一图若在多张平行切面有未补齐的反号，反射整个半空间仍能只换当前一面的补集，此时 (3) 左侧可换成起始的 $|2r_A-1|$。如果这些背景早已令 $r_A$ 接近一半，下界也会减小。

## 带有部分反号的单面局部要求

对任意与 $\beta$ 无关的切面及路径分布，若每份路径按任一次序翻过每键一次，在每条路径上再均匀取随机一步 $i$，则
$$
    \mathbb E\,[b_{e_i}(A_i)+b_{e_i}(A_{i+1})]\ge c R^{-2}.
$$
由 (2) 及二进求和，在开带内几乎每个 $\beta$，对同一个随机步两端的背景 $A_i,A_{i+1}$，全盒的 $\mathbb E\sum_e b_e$ 都至多 $C_\beta\log^3 R$。因此所翻一条键的平均响应，是全盒均匀取键的平均响应的至少 $c_\beta R/\log^3 R$ 倍。这里所比较的真实背景保留了已反号的部分。还需将这种放大限制在更小量级，或控制许多切面同时变化时 $|2r_A-1|$ 的下降。

## 一荷允许任意反号表

当 $n=1$，即使 $A$ 是全图任意反号表也有
$$
                  H_A=2\langle Y_xY_y\rangle_A\ge G(x,y).
$$
确实给定 $r_i=|X_i|$，$Y$ 轴绝对值为 $\sqrt{1-r_i^2}$。由[两种轴反号的比较 (4)](../response/cover.md#换层与正交)，给定 $r$ 后，$X$ 轴的有符号配分与普通配分的比值随 $r$ 递减。$Y_xY_y$ 的条件均值也随 $r$ 递减，因为 $Y$ 轴的符号仍为铁磁 Ising。用普通振幅的格条件即得结论。因此 (2) 对任意 $A$ 成立。归一比例差 $2r_A-1$ 恰为 $\langle X_x X_y\rangle_A/\langle Y_x Y_y\rangle_A$，每个点反射只在该点为一端时使它反号。

注意 (1) 控制的是两个不同背景所付的费用。遍历全部可能翻转时不能直接用 (2) 代替 $\sum_e b_e(A\mathbin\triangle\{e\})$ 的上界。
