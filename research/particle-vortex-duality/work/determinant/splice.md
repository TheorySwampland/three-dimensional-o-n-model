# 在指定外流下恢复球内原格 XY

**研究推导，待复核。** 取[合并端球的外部样本](wire.md#保留一份可接回的外面)，固定有序 $\beta$。这里处理单个球，格心平移到零，宏观坐标为格点除以 $L$。给定外流后，只允许改变球内边，所有跨边的整数流必须保持。按[原格开盒](xy.md)使用 $w(n)=I_n(\beta)$、$B(s)=s\log(2+s)$ 和 $A=G^*$。

## 条件和结论

固定 $D\ge1$。在 $\Omega_D=\{1.2D<|y|<3.8D\}$ 给整数边流 $n^o$，在内部无散，各格球的净出量为同一个整数 $l_L$。在 $B_{D/10}$ 给任意站点整数表 $q_L$，
$$
       \sum_x q_L(x)=l_L,\qquad
       L^{-2}\sum_x |q_L(x)|\le K,\qquad
       \rho_L=L^{-2}\sum_x q_L(x)\delta_{x/L}\rightharpoonup \rho .
$$
设在 $\Omega_D$ 中 $L^{-3}\sum B(|n^o_e|)\le K D^3$，分胞场局部弱一次趋于 $u$，满足
$$
        \operatorname{div}u=0,\qquad
        \int_{|y|=s}u\cdot\omega\,dS=\int d\rho\quad\text{几乎处处},
                  \qquad \int_{\Omega_D} A(u)\le K/D .
$$
不需知道比 $\Omega_D$ 更远的 $n^o$。

取 $r\in[2.6D,3D]$，$0<\delta<1/100$，假设
$$
       L^{-3}\sum_{\left||x_e|/L-r\right|<4\delta D}
                                B(|n^o_e|)\le K\delta D^3,          \tag{1}
$$
$x_e$ 为起点。以 $I_L=\{x:|x|<rL\}$ 为内站，两端都在内站的边称为内边。固定所有跨界边的 $n^o$。令 $Z^{\rm in}$ 为内边整数表的 $\prod_e w(n_e)$ 之和，要求合并跨边后在全部内站有净出量 $q_L$。再要求内流的有限个紧支光滑窗读数落在给定开集 $\mathcal O$ 内，窗支在 $B_D$ 中，以[原体积单位](flow.md#结论)读数。取任一全空间试场 $v$，$\operatorname{div}v=\rho$，$\int A(v)<\infty$，且读数在 $\mathcal O$。

则对充分小的 $\delta$ 有
$$
 \boxed{\quad
 \liminf_{L\to\infty}L^{-3}\log Z^{\rm in}
   \ge |B_r|P(0)-\int A(v)
            -C\left[D^{-1}+\int_{|y|>D}A(v)\right]
            -o_{\delta\downarrow0;D,v}(1).
       \quad}                                                       \tag{2}
$$
最后的误差对符合条件的 $r,u$、样本列一致，允许先固定 $D$ 和试场。$C$ 只依赖 $\beta,K$。所有窗都可为空。

## 宏观场和跨面实表

先构造 $W$ 在 $B_{3.5D}$ 上有散度 $\rho$，在 $B_{1.5D}$ 取 $v$，在 $2D$ 外取 $u$。过渡环上两份场的法向总量相同，故对 $v-u$ 用[球面截断](flow.md#让外壁自由耗尽)，再加上 $u$ 即可。具体取由一到零的 $\chi(s)$，$|s\chi'(s)|\le K'$，在环上置
$$
          W=u+\chi(v-u)-s\chi'
                  \nabla_{S^2}\Delta_{S^2}^{-1}((v-u)\cdot\omega).
$$
按该截断的费用界，
$$
       \int_{B_{3.5D}} A(W)\le
            \int A(v)+C\left[D^{-1}+\int_{|y|>D}A(v)\right].
                                                                    \tag{3}
$$
在环 $||y|-r|<4\delta D$ 内，$W=u$，其 $B$ 积分由 (1) 及弱下半连续性至多 $C K\delta D^3$，可先在严格内缩的环上计算。

取一份实格流 $b_L$，在 $B_{3.4D}$ 内有精确散度 $q_L$，且在 $B_{3.3D}$ 上按起点分胞后
$$
                        \int B(|b_L-W|)\longrightarrow0 .           \tag{4}
$$
给出构造。将 $W$ 在原开球外延零，取半径 $\eta$ 光滑单位核 $\xi_\eta$。按[点表实修正 (2)](weave.md#把点表误差放进一份小的实表)，用
$$
     b_L=P_L\left[\xi_\eta*W+D_0(\rho_L-\xi_\eta*\rho)\right].
$$
其中 $D_0$ 是该处的紧支散度解，在半径 $D/2$ 内完成截断，$P_L$ 按对偶面通量乘 $L^2$。先取 $\eta$ 充分小，在 $B_{3.4D}$ 的格站胞读散度不受延零边界影响。由 $B(2s)\le4B(s)$ 和 $B(|W|)$ 可积，$\int B(|\xi_\eta*W-W|)\to0$，只需先把 $W$ 截到有界，余下用 Jensen。固定 $\eta$ 时光滑部分的分胞一致逼近，取 $\eta=\eta_L$ 下降充分慢即得 (4)。

## 过渡环的精确格切口

给出实格流 $\widetilde b_L$ 满足同一站约束，在 $|x|/L<r-3\delta D$ 取 $b_L$，在 $|x|/L>r-\delta D$ 一直到跨界边均取 $n^o$，且
$$
      \limsup_L L^{-3}
             \sum_{r-3\delta D\le |x_e|/L\le r+1/L}
                      B(|\widetilde b_L(e)|)\le C K\delta D^3 .
                                                                    \tag{5}
$$

沿[整数样本切口 (4)–(5)](xy.md#壳内的无散修正)把 $n^o-b_L$ 作对偶面线性插值，得 $\omega_L$。在 $2.2D<|y|<3.2D$ 上闭，穿量为零，且局部弱星趋零。穿量精确为零可先以半径 $2.5D$ 的格球闭表计算，各自按格站散度计量。弱收敛由 (4) 及 $W=u$。要在 $2.3D<|y|<3.1D$ 的格键上求实一上链 $P$，使
$$
        d_{\rm lat}P=*^{-1}(n^o-b_L),\qquad
                   L^{-3}\sum_e |P_e/L|^p\to0
                          \quad(1<p<3/2).
                                                                    \tag{6}
$$

按[环带原函数](../wallfield/annulus.md#为差取原函数)的卷积和扫面办法，先固定很小的 $\lambda>0$。$\omega_L^\lambda$ 表半径 $\lambda$ 的卷积，在稍大内环上光滑闭，穿量仍为零，任意固定阶导数一致趋零。确实对小平移后的格球闭表用 Stokes，插值表在每个公共面的切向迹一致，故可先更细磨光后恢复。该页 (4) 在这只固定环上给出 $\omega_L^\lambda$ 的一形式原函数，一致范数趋零。键积分乘 $L^2$，已满足 (6) 的小量条件。

再对 $\omega_L-\omega_L^\lambda$ 用该页的平移扫面，给出键值
$$
        -L^2 \int_e\int \xi_\lambda(z)
                     \int_0^1\iota_z\omega_L(x+t z)\,dt\,dz .
$$
$\xi_\lambda$ 取偶。外差分是所余二形式在该面的通量乘 $L^2$。键积分之前的一形式由支在 $|x-y|\le\lambda$ 上的 $C|x-y|^{-2}$ 核控制，常数独立于 $\lambda$。这由 $y=x+t z$ 后积分 $\lambda^{-3}|x-y|t^{-4}$，$t\ge |x-y|/\lambda$ 即得。故按[格键核的求和 (5)](xy.md#壳内的无散修正)，这份键值除以 $L$ 后的归一 $p$ 次范数至多 $C_{D,K}(\lambda+1/L)^{3/p-2}$。使用的只是插值前两张表在环上的一次和乘 $L^{-3}$ 有界。逐个 $L$ 的磨光可先撤掉，因当前表有界，核可积。最后令 $\lambda$ 充分慢地趋零，得到 (6)。

在过渡区取径向切口 $\theta$ 从零升到一，格差至多 $C/(\delta DL)$，两端留 $\delta D/4$ 余量，用 $b_L+*d_{\rm lat}(\theta P)$ 接合。因 (6)，两端在整带上分别就是规定的表。过渡项由邻近 $|P_e|/(\delta DL)$ 的固定倍控制，其 $B$ 代价除以 $L^3$ 趋零，因先固定 $\delta,D$。其余只用 (1)、(4) 和这份带内的 $B(|W|)$ 界。故有 (5)，包括跨界边。

## 内边体积率

现在在 $B_{r-3\delta D}$ 中按[可微常流的混合 (3)](weave.md#可微点给出的常流和混合)铺有限个小立方，覆盖至任意小体积误差。目标取 $W$，当其不光滑时先在 $B_{3.5D}$ 作卷积，按 (4) 的同一 $B$ 逼近及 Jensen 选择。于是可以在这只内球中取光滑紧支无散修正 $W'$，以及分片常流 $a_*$，使
$$
 \begin{gathered}
       \int_{B_{r-3\delta D}} B(|W+W'-a_*|)\le\gamma,\qquad
        \sum_\nu |Q_\nu| A(a_\nu)\le
                            \int_{B_{3.5D}} A(W)+\gamma .
 \end{gathered}
$$
$W'$ 的各指定读数也可小于 $\gamma$。取 $\gamma$ 充分小，对该内球的第一式按 (4) 换成 $\widetilde b_L+P_L W'$ 的格和，只多固定倍数和消失误差。这里不在 $W'$ 中加入额外的散度修正，已有整份真实散度表 $\widetilde b_L$。

各立方独立取[精确拼接中的样本](weave.md#保留足量的整数样本)，在 $\widetilde b_L+P_L W'$ 上加入每只立方内部支撑的 $r^\nu$。未铺满的部分在原样本里取零。以 (5) 控制球外带，用 (3) 控制总费用，于是原样本的总权满足
$$
 \liminf_L L^{-3}\log Z_*
       \ge |B_r|P(0)-\int_{B_{3.5D}} A(W)
                              -C_\beta(\gamma+\delta D^3).
$$
样本自身的 $\sum B(|n|)$ 可如该页 (5) 限在 $K_{D,v} L^3$ 内，常数与 $u,r,\delta$ 和所选倾斜无关。选各小立方自己的过渡带足够窄，使改动表与原样本的总 $B$ 差除以 $L^3$ 不超过 $C(\gamma+K\delta D^3)+o(1)$。

只在内边上作[保持散度的整数化](xy.md#保持散度的整数化)。给定跨边均为原来的整数，每个内站所需的剩余散度为整数，非整数边上的回路操作保持该值。选择总 $B$ 差不超过上述上界固定倍数的像。由同一计数和 Bessel 比值界，先固定 $D$，令 $\gamma\le\delta$，则在 $\delta\downarrow0$ 时配分及重数造成的体积损失趋零，对给定 $D,v$ 一致。所有目标窗在 $B_D$ 内，故差代价及 $W'$ 的小读数保证整数像落在 $\mathcal O$ 中，因 $W$ 在此就等于 $v$。结合 (3) 得 (2)。每份 $r,u$ 可以分别选铺分和光滑化，所用损失只含共同的数值上界。
