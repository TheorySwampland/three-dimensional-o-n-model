# 单点大磁荷相距很远时的全部变分聚点

**分析定理，研究推导待复核。** 取[一般齐次磁密度](../match/part.md#单点减除)的 $A=A(t,\cdot)$ 及单点有限部分 $\mathcal I$。物理质量参数 $t$ 固定。先给纯变分结论，后面说明它对先取单点大荷率、再增大点距的推论。这里允许平台和零源二次系数同时为零，不预设幂律。

## 实际单点的第二重缩放

沿用[有限部分 (3)](spine.md#允许测度集中)的 $\rho,x_i,b_i,\Omega_r$。令
$$
 \begin{aligned}
    \rho_T&=\sum_i b_i\delta_{T x_i},\qquad v(x)=T^2 V(Tx),\\
    d_T&=T^3 A(T^{-2}e_1),\qquad B_T(s)=A(T^{-2}s e_1)/A(T^{-2}e_1),\\
    H_T&=\sum_i4\pi\int_1^T r^2 A(|b_i|e_1/(4\pi r^2))\,dr .
 \end{aligned}
$$
$T>0$，$V$ 是第一重宏观坐标中的场。若只用分布，定义 $v(F)=T^{-1}V(F(\cdot/T))$。$d_T>0$ 由 Maxwell 二次下界。每个 $B_T$ 满足[归一化条件 (1)](spine.md)，且由[大磁密度上界](../localcost/growth.md#结论)及二次下界，$\ell_{B_T}=\infty$。

以 $i,\circ$ 标记 $0,e_1$ 处放 $|b_i|,-|b_i|$ 的参考实验，$T$ 下标仍指位置放大 $T$。定义
$$
       R_B(v)=E_B(v)-\tfrac12\sum_i\min E_B^{i,\circ}.
$$
有完全精确的式子
$$
 \boxed{\begin{aligned}
      \mathcal I_{\rho_T}(V)&=H_T+d_T E_{B_T}(v),\\
      \mathcal I_{\rho_T}(V)
                 -\tfrac12\sum_i\min\mathcal I_{\rho_T^{i,\circ}}
                            &=d_T R_{B_T}(v).
 \end{aligned}}                                                    \tag{1}
$$
确实半径 $r$ 在物理坐标为 $Tr$，扣至 $T$ 后得到 $d_T$ 倍的径向扣除，而原扣除只到 $1$，故带正号补回 $H_T$。缩放不改变散度的各端总量。奇异测度在这一步对应无穷费用，所有有限费用场都有密度。每份 $H_T$ 只读各端的荷模，在第二行恰好全部抵消。

对 $T_j\to\infty$，总可再取一列使 $B_{T_j}\to B$ 局部一致。沿任何这样的列，在强缓增分布空间有
$$
     R_{B_{T_j}}\xrightarrow{\ \Gamma\ } R_B,\qquad
     \min R_{B_{T_j}}\longrightarrow\min R_B.                       \tag{2}
$$
次水平集共同相对紧。若 $F$ 为实 Schwartz 窗，满足
$$
        r(F):=\inf_{\phi\in C_c^\infty}\|F+d\phi\|_\infty<\ell_B,
$$
则减去 $v(F)$ 后仍成立。均由[一般有限部分的连续性](spine.md#共同紧性与下界)对主实验及各参考分别使用即得。

**全列判别。** $B_T$ 有唯一聚点当且仅当对某个 $1\le p\le2$ 有
$$
       \lim_{s\downarrow0}\frac{A(t,su e_1)}{A(t,s e_1)}=u^p
                                           \qquad(u>0).            \tag{3}
$$
这是因为唯一聚点即全列收敛，$B_T(uv)=B_T(u)B_{T/\sqrt u}(v)$，连续的正乘法极限只能是幂函数，指数范围用[增长界 (2)](spine.md)。反向用预紧性。在 (3) 中，$d_T$ 是 $T^{3-2p}$ 乘一个慢变因子。无需假设慢变因子收敛。沿真子列的聚点本身不一定由这条乘法方程约束，整个聚点集则对 $B\mapsto B(u\,\cdot)/B(u)$ 不变。

## 测度的读法

用[单点大荷与格距的联合极限 (1)–(2)](../match/pointlaw.md#取极限的次序)的原齐次 GG 参数，$t_N\to t$ 为任意固定极限质量平方增量。用[单点实验 (2)](../match/summit.md#单点实验)的第二重坐标、$L^2=k$ 和
$$
       Y(F)=\frac1{T L^3}J_N(F(\cdot/(TL))),\qquad
       \Xi=\frac{z(q)}{\prod_i z(q_i^\circ)^{1/2}}\Pr_q(Y\in\cdot).
$$
各荷为整数，$n_i/k\to b_i$，位置除以 $L$ 后趋于 $T x_i$。每个参考在同一层、同一真空，距离除以 $L$ 后趋于 $T$。记 $\lim_{\rm in}$ 为每层先取任意无偏正方偶周期热力学聚点，继而 $N,L\to\infty$，此时仍固定 $T$。格距和 $L$ 可按任意相对速度取限，亦允许逐次上、下极限的任一顺序。固定 $T$ 时由所引定理，$\Xi$ 在速度 $L^3$ 有好大偏差上下界，费用为 (1) 第二行左端，按 $v(x)=T^2V(Tx)$ 读取。该未归一费用可有负值。所有实 Schwartz 窗的对数矩极限等于相应变分值。

则对 $s_{L,T}=L^3 d_T$，在 (2) 的序列上，$K$ 为闭集、$U$ 为开集，有
$$
  \boxed{\begin{aligned}
     \limsup_j\limsup_{\rm in}s_{L,T}^{-1}\log\Xi(K)
               &\le-\inf_K R_B,\\
     \liminf_j\liminf_{\rm in}s_{L,T}^{-1}\log\Xi(U)
               &\ge-\inf_U R_B,\\
     \lim_j\lim_{\rm in}s_{L,T}^{-1}\log\Xi[e^{s_{L,T}Y(F)}]
               &=\max_v\{v(F)-R_B(v)\}\quad(r(F)<\ell_B).
  \end{aligned}}                                                   \tag{4}
$$
末式等号表示上下极限相合。按该实窗倾斜后概率归一，前两式的好率为 $R_B-v(F)$ 减其最小值。

确实固定 $T$ 只将速度乘以正常数，第一式对闭集中的近极小场用共同紧性和下极限，第二式对各有限费用点用上逼近。第三式只用倾斜的极值收敛，倾斜后的上下界先固定 $T$ 以双倍剂量裁去指数尾，再同样取限。整个推论不将 $T$ 与 $L,N$ 的取限交换。

在 (4) 中可将 $d_T$ 换成任意正 $d'_T$，若 $d_T/d'_T\to a\in(0,\infty)$，则 $R_B$ 换成 $a R_B$，严格倾斜范围换成 $r(F)<a\ell_B$。按 (2) 对 $F\,d'_T/d_T$ 用[变窗估计](spine.md#实倾斜)即可。若 $r(F)>a\ell_B$，第三式的极限为 $+\infty$，见下节。取等需要另行讨论。[正平台](route.md)和[正留数](residue.md)将分别给出不再依赖曲线子列的公式。

## 实窗半径的闭路读法

有
$$
       r(F)=\sup_{\gamma}\frac{\int_\gamma F}{\operatorname{len}(\gamma)}
                                                                    \tag{5}
$$
取全部正长度分段光滑闭路，允许逆向。上确界不超过左边。反向以 $h$ 表右边，令
$$
          D_{h,F}(x,y)=\inf_{\gamma:x\to y}
                  \big\{h\operatorname{len}(\gamma)-\int_\gamma F\big\}.
                                                                    \tag{6}
$$
任一路径接返回直线给有限下界，直线自身给有限上界。$D_{h,F}$ 满足三角不等式，允许非对称和负值。函数 $\psi(x)=D_{h,F}(x,0)$ 满足
$$
     \psi(x)-\psi(y)\le D_{h,F}(x,y),\qquad
                       |F-d\psi|\le h\quad\text{几乎处处}.
$$
第一式由拼接，同时给全局 Lipschitz 界。第二式在可微点用小线段。卷积使第二式右边增加 $o(1)$，因为 $F$ 一致连续。卷积后将势减去原点值，在 $R$ 到 $R^2$ 作光滑对数截断。新增项至多 $C/\log R+\sup_{|x|>R}|F|$，因该势至多线性增长。取截断势的负值作 $\phi$ 即得 (5)。

若 $r(F)>a\ell_B$，必有闭路超过此数。以弧长定向切向量乘弧长测度的推前记为 $m_\gamma$，无散。给任一有限费用场 $v$ 加 $n m_\gamma$，其费用至多增加 $n\ell_B\operatorname{len}(\gamma)$，由[一般费用 (3)](spine.md#允许测度集中)的奇异项约定。读数增加 $n\int_\gamma F$。先固定 $n$ 用 (2) 的上逼近，再送 $n\to\infty$，便得对数矩极限发散。
