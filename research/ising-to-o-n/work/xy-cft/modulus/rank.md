# 实边两份方向的定量区分

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)，使用[按形状选择相位](phase.md)的记号。本页先假设外标准部分在一次空间的质量 $\eta(1)=1$，不要求内部和外部的整锥代数相同。对零半径也不另加格点条件。

## 每个测量结果的实 Gram

给定 $T\to\infty$，任取[梯度预算 (1)](phase.md#整个频档的等式)的测量 $F_l$，预算常数 $K$ 固定。可对 $t\in[T,2T]$ 可测地逐点选择测量，所取有限测量表在以下式子中可依赖 $t$。令
$$
         h_l=F_lu(t),\qquad
         a_l=\Re_j h_l,\qquad d_l=\Im_j h_l .
$$
在实 Hilbert 空间 $jv=v$ 上，记 $G_l$ 为 $a_l,d_l$ 的二阶 Gram 矩阵。则
$$
   \boxed{\quad
     \lim_{T\to\infty}\frac1T\int_T^{2T}
       \sum_l\left\|G_l-
             \frac12\begin{pmatrix}
                 \eta(F_l^2)+\rho(F_l^2)&0\\
                 0&\eta(F_l^2)-\rho(F_l^2)
             \end{pmatrix}\right\|\,dt=0 .
      \quad}                                                        \tag{1}
$$
这里的 $\eta,\rho$ 对偏移坐标取全轴。特别，若存在一份开形状上的非零模偏移，则在其内适当的实形状截断上，实部和虚部的极限 Gram 两个特征值都正。按[详细平衡](../atlas/spectrum.md#结论)，
$$
               \eta(F^2)-\rho(F^2)
                  =\int F(\sigma)^2(\cosh(\pi\lambda)-1)\,d\rho
                          \qquad(F\text{ 实}).
$$

由[复双线性实边公式 (5)](phase.md#若外标准部分占满)，只须另证
$$
    \frac1T\int_T^{2T}\sum_l
       \big|\|F_l u(t)\|^2-\eta(F_l^2)\big|dt\longrightarrow0 .       \tag{2}
$$
说明为什么开带中的[联合核](../atlas/spectrum.md#结论)允许这里的变动测试。取 $F=\sum_l s_l F_l^2,\ |s_l|\le1$ 为实组合，则 $\|F\|\le1,\ \|\Gamma(F)\|\le4KT$。固定 $y,z>0$。对每份 $T,F$，把[带统计量的差分式 (4)](../atlas/spectrum.md#带统计量的核极限)用于
$$
              K_F(Ay,Az)=\langle u(iAy),F u(iAz)\rangle,\qquad A\ge T.
$$
用[乘子的图界 (6)](resolution.md#乘子的一阶界)，差分式右边的模至多
$$
     C_{y,z}\left( c(Ay)+c(Az)
          +\sqrt{KT}\big(\sqrt{c(Ay)}+\sqrt{c(Az)}\big)\right),
                       \qquad c(x)=C[u(ix)].
$$
这里的形状乘子可为多项式或其光滑函数。因 $u$ 的二阶导数界，只用 $\|F\|\le1$ 即有同一差分到导数的误差。故 $|\partial_{\log A}K_F(Ay,Az)|$ 至多为上式加常数后除以 $A$。如[变动测量的对角估计](phase.md#变动的形状测试与固定极限律)，从 $T$ 积到无穷得到一致的 $o(1)$。于是
$$
  \langle u(iTe^v),F u(iTe^w)\rangle
       -\int F(\sigma)e^{i\lambda(w-\bar v)}\,d\rho
                           \longrightarrow0
$$
对实 $v,w$ 一致于上述 $F$。右端积分在 $|\Im v|,|\Im w|<\pi/2$ 有共同上盖，由 $\int e^{\pm\pi\lambda}d\rho=1$ 得到。正规族及两次唯一性把一致性推到任意固定的复条带紧片。

取 $v=w=\log(\epsilon-i x),\ x\in[1,2],\ \epsilon>0$，用各差符号组合便给
$$
 \sum_l\left|\|F_lu(T(x+i\epsilon))\|^2
        -\int F_l(\sigma)^2 e^{2\arctan(x/\epsilon)\lambda}d\rho\right|
                   =o(1).
$$
固定 $\epsilon$ 时可对所有 $x$ 一致。将 $\epsilon\downarrow0$，积分权变为 $e^{\pi\lambda}$，差的绝对值求和只付权之差的 $L^1(d\rho)$。向量实边的更换用[高度中点估计](phase.md#若外标准部分占满)，这一步使用标准部分质量一。故有 (2)。最后用
$$
       \|h_l\|^2=\|a_l\|^2+\|d_l\|^2,\qquad
       \langle j h_l,h_l\rangle
            =\|a_l\|^2-\|d_l\|^2+2i\langle a_l,d_l\rangle
$$
得到 (1)。

## 仅用低角能量的实一维逼近

若另有[实边总和公式 (1)](sumrule.md#结论)左侧有限，则以下是共形的一个充分条件。沿一列 $T\to\infty$ 选满足 (1) 所用预算的测量，并对每个结果选一个实单位向量 $e_l$，记 $P_l$ 为它的复直线投影。若对所有 $v\in\mathcal D$ 有
$$
           \sum_l\|(1-P_l)F_l v\|^2
                  \le o(1)\|v\|^2+\frac{K'}T C[v],                 \tag{3}
$$
其中 $K'$ 固定，则全阶磁共形。甚至只须对 $v=u(t)$ 在该频档几乎处处成立。事实上 $\lambda_{\min}(G_l)$ 是对 $a_l,d_l$ 同时用一条实直线逼近的最小平方误差，故不超过 $\|(1-P_l)F_lu(t)\|^2$。由 (1) 及谱扰动界，所有小特征值之和的频档平均趋于 $(1-\rho(1))/2$。而由 (3) 及[实边可积性 (2)](sumrule.md#结论)，该平均趋零。于是 $\rho(1)=1$，由[内部贴边取等](phase.md#整个频档的等式)得证。

可用 $C$ 的低谱投影替代 (3)。例如固定 $\epsilon>0$，只须在 $\mathbf1_{[0,\epsilon T]}(C)$ 的像上有左侧至多 $o(1)\|v\|^2$。高谱部分由平方分割及谱定理最多付 $C[v]/(\epsilon T)$，用两项平方和界即得 (3)。这不是对每个形状点作 Hilbert 谱重数断言，也没有从 W 证明 (3)。
