# 横向报告下的椭圆方程与 Hessian 估计

**研究推导，待复核。** 任意零场有限铁磁球面图，固定 $N\ge3$。取实色 $X,Y,Z$，都带 $\sqrt2$，未列出的其它轴不读。采用[仿射磁源](../saturation/newton/affine.md)的非负窗 $f$ 及
$$
   M=X_f,\qquad V_0=\mathbb E M^2,\qquad
                    \delta=V_0^2-\mathbb E M^4/3.
$$
可只取连通图和非零窗。取任一点集 $D$，只在其中给出**一个实色**的报告
$$
           O_i=Y_i+\sqrt{s}\,\xi_i,\qquad i\in D,\quad s>0,
$$
$\xi_i$ 是独立标准正态，与所有自旋独立。令 $p$ 为报告密度，帽子表示给定报告的条件期望。设
$$
   V=\widehat{M^2},\quad
     r_i=\widehat{X_i M},\qquad
     Q_{ij}=\widehat{X_i M Z_j Z_f},\qquad
     U_{ij}=\widehat{X_i Z_i M Z_j}.
$$
这些量均非负，$Q$ 对称，$r_i,Q_{ij}>0$。给定整个 $X,Z$ 平面以外的坐标时，余平面是铁磁 XY，任意正边路径可走任意次，给出严格正性。只读 $D$ 上的报告时取该条件均值的混合即可。

## 结论

定义报告空间上的散度算子
$$
          \mathscr L \phi = p^{-1}\sum_{i\in D}
                        \partial_i(p r_i\partial_i\phi).
$$
对任意实 $\phi\in C_c^\infty(\mathbb R^D)$，
$$
    \boxed{\quad
      \mathbb E\sum_{ij\in D} Q_{ij}(\partial_{ij}\phi)^2
               \le \delta+\mathbb E(V-V_0-\mathscr L\phi)^2 .
         \quad}                                                     \tag{1}
$$
其中 $\mathscr L\phi$ 可在二阶范数下任意逼近 $V-V_0$。因此对任意确定实表 $(w_i)_{i\in D}$ 有
$$
    \boxed{\quad
      \left(\sum_{i\in D} w_i\,\mathbb E Q_{ii}\right)^2
         \le N^2\delta\sum_{ij\in D}w_i^2
                  \mathbb E\frac{(U_{ij}+s\mathbf1_{i=j}r_i)^2}{Q_{ij}} .
          \quad}                                                    \tag{2}
$$
这里不需要精度历程、积分到无穷或给定振幅以后的 Ising 预测。$\phi$ 的 Hessian 对称，故更精确时可以先将 $w_i(U_{ij}+s\mathbf1_{i=j} r_i)$ 关于 $i,j$ 对称化再平方。非对角分母 $Q_{ij}$ 带有两根不同位置的腿。

## 后验不等式的散度形式

令 $a_i,c_i$ 是报告的实光滑函数，$i\in D$，支撑紧，令
$$
        h_i=f_i+a_i+c_i(Y_i-O_i)/s .
$$
$D$ 外只保留 $f_i$。在[仿射不等式 (1)](../saturation/newton/affine.md#后验的约束)中，报告精度为 $1/s$，$Y_i$ 的系数为 $c_i/s$。将其应用于 $h$，再对报告平均。对每个固定自旋配置，有
$$
   \partial_i p(O\mid Y)=
                  (Y_i-O_i)\,p(O\mid Y)/s ,
$$
两次导数时多出的 $-\mathbf1_{i=j}/s$ 正好对应不等式中的显式代价。故令 $A=f+a$，$D$ 外的 $a,c$ 取零，有
$$
 \begin{split}
    &\int p\left(V+\sum_i r_i a_i
                           +\sum_i c_i p^{-1}\partial_i(p r_i)\right)^2\\
    &\qquad\ge
        \int\sum_{ij}
          \left[p Q_{ij} A_i A_j+
                 2 A_i c_j\partial_j(p Q_{ij})+
                             c_i c_j\partial_{ij}(p Q_{ij})\right].
 \end{split}                                                        \tag{3}
$$
这里 $Q$ 等可用同一定义扩至全部点。式子右侧各偏导只在相应 $c$ 非零的指标上出现。取 $c_i=-\partial_i\phi,\ a_i=\partial_i c_i$。左端成为 $\mathbb E(V-\mathscr L\phi)^2$。右端分部积分后，$p Q_{ij}$ 的系数是
$$
     A_i A_j-\partial_j(A_i c_j)-\partial_i(A_j c_i)
                     +\partial_{ij}(c_i c_j)
                   = f_i f_j+(\partial_j c_i)(\partial_i c_j).
$$
常数项给 $\mathbb EM^4/3$，由内部转动。因 $\mathbb E V=V_0$，$\mathbb E\mathscr L\phi=0$，得到 (1)。同一推导允许任意光滑紧支向量 $c$，此时末项为两个偏导的乘积，取梯度才逐项为平方。

## 值域稠密

若 $u\in L^2(p)$ 与上述值域正交，则在分布意义下满足
$$
                   \sum_i\partial_i(p r_i\partial_i u)=0 .
$$
各 $p r_i$ 光滑且在紧集上一致严格正，故 $u$ 局部属一阶 Sobolev 空间。简述这一局部步骤。用光滑核将等式卷积至尺度 $\eta$，在较小紧球上得到 $u_\eta$ 的同一方程，右侧为一组二阶范数一致有界的向量的散度。确实将 $p r_i$ 移出卷积的误差中，把 $u$ 的导数分部到核及系数上，核的一阶导数的 $L^1$ 费用 $O(1/\eta)$ 被系数差 $O(\eta)$ 抵消。用截断平方乘 $u_\eta$ 测试，Cauchy 并吸收一半梯度项，得到更小球上的一阶界。取弱极限即得所述正则性。

现在取半径 $A$ 球上的截断 $\chi$，半球内为一，梯度至多 $C/A$，用 $\chi^2u$ 测试，得到
$$
        \int\chi^2 p\sum_i r_i|\partial_i u|^2
           \le 4\int u^2 p\sum_i r_i|\partial_i\chi|^2
           \le C_{\rm graph} A^{-2}\int u^2 p .
$$
末步只用每个 $r_i$ 在固定图上一致有界。令 $A\to\infty$ 得 $u$ 只能是常数，故值域在均值零的闭子空间中稠密。这里不需要图列上的一致谱隙。

## 再转动一个正交色

设 $H=\sum_{i\in D}w_i O_i^2$。在 (1) 取 $\mathscr L\phi\to V-V_0$ 的序列。对每份测试先用报告空间的分部积分，
$$
       \mathbb E[H\mathscr L\phi]=-2\sum_i w_i\mathbb E[O_i r_i\partial_i\phi] .
$$
噪声部分给 $s\mathbb E[r_i\partial_{ii}\phi]$。另对 $Y,Z$ 作共同旋转，生成元将 $Z$ 送到 $Y$、$Y$ 送到 $-Z$。在 $X_i M Z_i\partial_i\phi(O)$ 上使用，对 $\phi$ 求导时保持噪声不转，有
$$
        \mathbb E[Y_i X_i M\partial_i\phi(O)]
               =\sum_{j\in D}\mathbb E[U_{ij}\partial_{ij}\phi(O)] .
$$
另一方面
$$
       \mathbb E[H(V-V_0)]
          =-\frac2N\sum_i w_i\mathbb E Q_{ii},
$$
这是[同点旋转](../saturation/newton/window.md#让初始矩阵多一项)，噪声的两项均消失。用 $Q_{ij}$ 加权的 Cauchy 和 (1)，再取序列极限，证明 (2)。若某个费用无限，直接读作平凡界。

## 只保留一份真正的横坐标

在 (2) 中可令 $s=0$，帽子改成给定 $D$ 中 $Y_i$ 的真实值。也可以进一步给定全图所有 $Y$，乃至给定 $X,Z$ 平面以外的全部坐标。后者即给出一张零场条件 XY 图的检验。

为此先看对角项。固定给定全部平面外坐标的角图，记 $p_i^2=(X_i^2+Z_i^2)/2$。在[逐路有限图上界](../saturation/newton/dual.md#有限图上的可积性)的直接路径证明中，$\mathbb E[X_i M\mid\text{平面外}]\le C_{\rm graph}\sum_\pi d_\pi$，且 $\mathbb E[X_i M Z_i Z_f\mid\text{平面外}]\ge c_{\rm graph}\max_\pi d_\pi^2$，$d_\pi=f_k\prod_{j\in\pi}p_j^2$，$\pi$ 从 $i$ 到 $k$ 的简单路。于是
$r_i^2/Q_{ii}$ 由有限图常数控制，较粗条件下也成立。$U_{ii}=\widehat{X_i Z_i^2 M}$ 逐份非负，且不超过 $2r_i$，可先给定平面内各轴绝对值并用条件符号的非负二点。因此撤去 $s r_i$ 的误差趋零。其余项用平方除以正数的凸性，直接把报告加细到真实 $Y_D$ 或上述更大资料，再消去独立噪声。这样不要求 $U_{ij}^2/Q_{ij}$ 逐图有统一可积性。
