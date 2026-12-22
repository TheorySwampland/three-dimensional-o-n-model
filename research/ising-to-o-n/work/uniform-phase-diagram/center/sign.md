# 只隐去一个符号的投影 Poincaré 不等式

取有限图，整数 $N\ge2$，各点自旋 $s_i=(z_i,T_i)$ 在 $S^{N-1}$ 上，$z_i\in\mathbb R^{N-1}$。先验为独立均匀概率，作用为
$$
   \sum_{i<j}\big(z_i^{\mathsf T}L_{ij} z_j+J_{ij}T_i T_j\big)
                       +\sum_i U_i(z_i),
           \qquad \|L_{ij}\|_{\rm op}\le J_{ij},\quad L_{ji}=L_{ij}^{\mathsf T}.
$$
$J$ 对称，无自环，$U_i$ 是闭球邻域中的光滑凹函数，允许任意实线性场。$T$ 上无场。记 $\mu$ 为此 Gibbs 概率，$r_i=\sqrt{1-|z_i|^2}$，
$$
                    K_{ij}(z)=\mu(T_iT_j\mid z).
$$
给定 $z$ 后只剩下耦合 $J_{ij}r_ir_j$ 的零场 Ising 符号，故 $K_{ij}\ge0$。以下为研究证明，待复核。

## 结论

对支在 $S$ 上、只读 $z$ 的光滑实函数 $F$ 及任意确定的 $a_i>0$，
$$
          \boxed{\qquad
               \operatorname{Var}_\mu F
                   \le\sum_{i,j\in S}\frac{a_j}{a_i}
                                 \mu\!\left[K_{ij}(z)|\partial_i F|^2\right].
                 \qquad}                                             \tag{1}
$$
$\partial_i$ 为 $z_i$ 的欧氏梯度。若 $D_0=\max_i\sum_j J_{ij}$，有
$$
       \operatorname{Var}_\mu F
          \le (1\vee D_0)|S|\sum_{i\in S}\mu|\nabla_{s_i} F|^2 ,       \tag{2}
$$
其中用单位球面梯度。特别地，圆周自旋的全部余弦变量同时满足 (1)，一般球面允许每个点都保留除一根轴以外的全部坐标。把任何预选坐标的符号逐点忘掉，连同其它坐标一起的记录适用本页。完整自旋上的命题不由此得到。

[隐去一个平面的证明](../../center-kernel/projection.md)在两根隐轴间作差，用条件球面模型同号荷的对数凹性。本页只取该差的二阶小场系数。将它按**四枚腿的实际配对**写出后可在单根隐轴上使用。其所需矩阵符号由[实场配对路](../../continuity/real-wick.md)在 Ising 模型中的任意有符号实场给出。

## 一　四腿系数

固定 $z$。对隐方向的零场模型，暂让隐空间维数为整数 $d\ge1$，各点为半径 $r_i$ 的球面。$K$ 取一根隐轴的二点。对四枚有编号腿定义 $W_{ij|kl}$ 为按球面矩展开后只保留连接 $ij$ 及 $kl$ 的配对权之和，除以无腿配分。连接两枚腿的路不另给维数因子，闭圈给 $d$，点分母用 $d(d+2)\cdots$，每枚半边或插入腿给所在点的半径。允许重合位置。$d=1$ 时在符号的每个偶度点对所有配对取均匀平均，仍能分清三种连接。

取
$$
         m_i=(Ka)_i,\qquad
         M_{ij}=\sum_{k,l}a_k a_l W_{ik|jl},\qquad
         D=mm^{\mathsf T}-M .
$$
则
$$
                        M_{ij}\ge0,\qquad D\succeq0 .                 \tag{3}
$$
第一条直接。对第二条只需证 $d=1$，给出对任意 $d$ 相同的论证。在隐模型中给一根坐标 $T$ 加任意有符号场 $t v$，令 $K^\circ_{kl}(t)$ 为 $T_k,T_l$ 两腿互连且不用场腿的权。由[实场界 (1)](../../continuity/real-wick.md#被标记的一条路)按点缩放，
$$
                K^\circ_{kl}(t)-\operatorname{Cov}_t(T_k,T_l)\ge0.
$$
$t=0$ 取等。按[两种交叉连接](../../continuity/cut.md#两个交叉配对)的求导，$t^2$ 项为
$$
                (Kv)_k(Kv)_l-\sum_{i,j}v_i v_j W_{ki|lj}.
$$
乘 $a_k a_l$ 求和恰为 $v^{\mathsf T}Dv$。这里有符号的 $v$ 在场腿上，非负的 $a$ 在测试腿上；交换这两组的角色后才得到所需的矩阵符号。

## 二　分部积分

记 $\rho$ 为 $z$ 边缘，下面的期望只对 $\rho$。对光滑向量表 $w_i(z)\in\mathbb R^{N-1}$ 记
$$
 \begin{aligned}
   g_i(w)&=\operatorname{div}_i w_i+\partial_i U_i\cdot w_i
            +\sum_k(w_i^{\mathsf T}L_{ik}z_k-J_{ik}w_k\cdot z_k),\\
   H(w)&=\sum_i a_i z_i\cdot w_i,\qquad R(w)=H(w)-m^{\mathsf T}g(w).
 \end{aligned}
$$
对光滑测试 $A$，有
$$
 \begin{aligned}
   \mathbb E[A R(w)]&=\mathbb E\sum_i m_i w_i\cdot\partial_i A,\\
   \mathbb E[A(m_j H(w)-(Mg(w))_j)]
                        &=\mathbb E\sum_i M_{ij}w_i\cdot\partial_i A .
 \end{aligned}                                                       \tag{4}
$$
先证 $d\ge2$。另取一根隐轴 $Y$，给 $T$ 加场 $h_i=t a_i$，记隐模型条件均值为 $m^t_i$，条件二阶矩差为 $M^t_{ij}=\langle T_iT_j-Y_iY_j\rangle_{t,z}$。有 $m^t=t m+O(t^3),\ M^t=t^2 M+O(t^4)$，后式的同组配对消掉，交叉两种抵消 $2!$。在可见坐标与 $T$ 间作转动得到[两次分部 (6)](../../center-kernel/projection.md#二两个分部积分式)。这里允许 $L$ 不同于 $J I$，因为转动 $\delta z_i=T_i w_i,\ \delta T_i=-z_i\cdot w_i$ 在边上的贡献就是上面 $g_i$ 的边项乘 $T_i$ 后求和。第二式再用 $Y$ 转动并作差。取两式分别在 $t,t^2$ 的系数给 (4)。

现令 $d=1$。把 (4) 乘回总配分，条件矩的分母消掉，因为 $m,M$ 各自只出现一次。先令 $A,w$ 为多项式，将 $U_i$ 也取成多项式。逐项按边强和单点势系数展开。固定一项时，在 $d$ 个隐坐标及 $N-1$ 个可见坐标上作球面配对，每个未定色的隐圈给 $d$，点分母为 $D_{d+N-1}(n)=\prod_{l=0}^{n-1}(d+N-1+2l)$。这是因为先积隐方向时的 $D_d(k)$ 恰被投影先验中的半径矩消去。指定的四腿连接在每一项上仍有意义。因此每个系数为 $d$ 的有理函数，在 $d=1$ 无极点。由所有整数 $d\ge2$ 的等式得到 $d=1$ 的等式。固定维数时各级数绝对收敛，四腿分项可由所有边取绝对强度后的总和控制。最后对 $A,w,U_i$ 作带导数的一致多项式逼近即可。此处只延拓未归一化的线性恒等式，(3) 在单维已直接证明。

## 三　平方恒等式及方差

在 (4) 中取 $w_i=\partial_i\psi$，置 $\mathcal L\psi=R(w)$。则
$$
 \begin{aligned}
  \mathbb E(\mathcal L\psi)^2=\mathbb E\bigg[&
       \sum_i a_i m_i|w_i|^2
      +\sum_{i<j} M_{ij}
         \big(J_{ij}(|w_i|^2+|w_j|^2)-2w_i^{\mathsf T} L_{ij} w_j\big)\\
     &+\sum_{ij}M_{ij}\|\partial_i\partial_j\psi\|_{\rm HS}^2
       -\sum_i M_{ii} w_i^{\mathsf T}(\partial_i^2 U_i)w_i
                                       +g(w)^{\mathsf T}Dg(w)\bigg].
 \end{aligned}                                                       \tag{5}
$$
具体地，将 $R^2$ 写为 $H R-\sum_j g_j(m_j H-(Mg)_j)+g^{\mathsf T}Dg$。前两项用 (4)。落在 $w$ 上的导数利用 $\partial_j w_i=(\partial_i w_j)^{\mathsf T}$，再用一次 (4) 第二式给 Hessian 的平方和。固定 $w$ 时对 $g_i$ 的边项作 $z_j$ 导数给 $L_{ji}w_i-J_{ij}w_j$，合并两端得到第一行。故 (5) 的各项皆非负。

在 $d=1$ 时 $m_i=r_i^2 b_i(z)$，$b_i$ 光滑且至少为 $a_i$。确实 $K_{ii}=r_i^2$，$i\ne j$ 时 $K_{ij}$ 的分子按边指数展开后含 $r_i^2r_j^2$，其余是各 $r_k^2$ 的光滑函数。$z$ 的密度相对于投影先验也光滑严格正。把 $\mathcal L$ 提升到单位球面，用[像的稠密性](../../center-kernel/projection.md#四像的稠密性)中同一算子 $B$ 和总球谐截断证明。此时只用一组生成元 $X_{i,T,\alpha}$，在每点反射 $T_i$ 平均代替隐平面平均。生成元及其交换子仍张成所有转动，(4) 首式仍给 $B=p\mathcal L$ 于投影多项式。故 $\mathcal L$ 在光滑函数上的像稠密于零均值空间。此提升避免了在球边界对奇异密度直接分部。

取 $\mathcal L\psi$ 在均方下逼近 $F-\mu F$，用 (4) 首式、Cauchy 和 (5) 第一项得
$$
       \operatorname{Var}_\mu F
                        \le\mathbb E\sum_{i\in S}(m_i/a_i)|\partial_i F|^2 .
$$
将 $S$ 外的 $a_i$ 送零得到 (1)。取 $S$ 内各 $a_i=1$。在符号系统中给定其它符号，点 $i$ 的符号均值模至多 $D_0r_i$，故 $j\ne i$ 时 $K_{ij}\le D_0r_i^2$。用 $r_i^2|\partial_i F|^2\le|\nabla_{s_i}F|^2$ 得到 (2)。
