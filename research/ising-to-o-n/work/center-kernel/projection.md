# 隐去一个平面后任意个坐标的 Poincaré 不等式

[向量高度的四项式](../longitudinal-zero/vector-height.md)可在没有端角变化时用于方差。这里加入任意可见方向凹单点势，并写出同时读取除一个固定平面以外的全部坐标时的不等式。所得常数只需计算测试支撑内横向核的行和，允许任意实的可见方向外场。

## 一　模型和结论

取任意有限铁磁图，$N\ge3$，各点为单位球面自旋
$$
          s_i=(T_i,Y_i,z_i),\qquad z_i\in\mathbb R^{N-2}.
$$
边强 $J_{ij}=J_{ji}\ge0,\ J_{ii}=0$，作用为
$$
    \sum_{i<j}J_{ij}s_i\cdot s_j+\sum_i\big[h_i T_i+U_i(z_i)\big],
              \qquad h_i\ge0 .
$$
各 $U_i$ 是闭单位球的邻域上的光滑凹函数，特别可以是任意线性函数。下文 $\partial_i$ 为对 $z_i$ 的普通欧氏梯度。$z$ 是全部可见坐标，以 $\mathbb E$ 记 Gibbs 期望，置
$$
   m_i=\mathbb E[T_i\mid z],\qquad
   K_{ij}(z)=\mathbb E[Y_iY_j\mid z].
$$
给定 $z$ 后，剩余两坐标是半径 $r_i=(1-|z_i|^2)^{1/2}$ 的圆周自旋，$K_{ij}(z)\ge0$，且 $m_i=\sum_j h_j K_{ij}(z)$。第一条可用 $Y$ 的条件符号，第二条来自平面内共同旋转。

**定理。** 对任意支在 $S$ 上的光滑实函数 $F(z)$，若 $S$ 上 $h_i>0$，则
$$
 \boxed{\qquad
       \operatorname{Var}F\le
          \mathbb E\sum_{i\in S}\frac{m_i}{h_i}|\partial_i F|^2 .
       \qquad}                                                       \tag{1}
$$
特别地，全图有共同下界 $h_i\ge h>0$ 时可用 $1/h$ 作常数。全图 $h_i=0$ 时，任取确定的 $a_i>0$，有
$$
 \boxed{\qquad
       \operatorname{Var}F
          \le \sum_{i,j\in S}\frac{a_j}{a_i}
                       \mathbb E[K_{ij}(z)|\partial_i F|^2] .
       \qquad}                                                       \tag{2}
$$
若 $D_0=\max_i\sum_jJ_{ij}$ 有界，取 $a_i=1$ 得
$$
 \boxed{\qquad
       \operatorname{Var}F
          \le C(D_0)|S|\sum_{i\in S}\mathbb E|\nabla_{s_i}F|^2 .
       \qquad}                                                       \tag{3}
$$
最后用的是原球面切向梯度。结论也适用于少读其中若干个坐标，不要求 $F$ 整体旋转不变。它并未覆盖需要同时读取全部球面坐标的测试，也未把两张图的等权混合作成同一份 Gibbs 律。

## 二　两个分部积分式

令
$$
 M_{ij}=\mathbb E[T_iT_j-Y_iY_j\mid z],\qquad
 D=mm^{\mathsf T}-M .
$$
由[条件平面荷的符号](../longitudinal-zero/balance.md#实场与记录)，逐个 $z$ 有
$$
      m_i\ge0,\qquad M_{ij}\ge0,\qquad D\succeq0 .                   \tag{4}
$$
这里给定后的模型就是平面，边强为 $J_{ij}r_ir_j$，场为 $h_ir_i$，插入时乘回半径。特别 $M$ 是逐项非负；下文不需要它在矩阵序下半正定。

记 $z$ 的密度为 $\rho$，关于单位球乘积上的 Lebesgue 测度。单点先验在这些坐标上为常数，因恰好还剩两维。$\rho,m,M$ 在闭球乘积上光滑且 $\rho$ 有严格正下界。事实上积分掉平面角后每个 $r_i$ 只剩偶次幂，有限图指数展开及各阶导数在紧集绝对收敛。若每点 $h_i>0$，还有
$$
          m_i=(1-|z_i|^2)b_i(z),\qquad \inf b_i>0 .                 \tag{5}
$$
分子中只保留 $T_i$ 插入和该点一条场腿即可得到下界，其余项非负。此处的正下界可以依赖图和各场。

对任意光滑向量表 $w=(w_i(z))$，每个 $w_i$ 与 $z_i$ 同维，定义
$$
 \begin{aligned}
 c_i(w)&=\sum_kJ_{ik}(w_i-w_k)\cdot z_k+\partial_i U_i\cdot w_i,\\
 g_i(w)&=\operatorname{div}_{z_i}w_i+c_i(w),\quad
 H_j(w)=\sum_i h_i z_i\cdot w_i\,m_j,\\
 R(w)&=\sum_i h_i z_i\cdot w_i-\sum_i m_i g_i(w).
 \end{aligned}
$$
则对任意光滑实测试 $A$，
$$
 \begin{aligned}
     \mathbb E[A R(w)]&=\mathbb E\sum_i m_i w_i\cdot\partial_i A,\\
     \mathbb E\!\left[A\left(H_j(w)-\sum_i M_{ij}g_i(w)\right)\right]
                       &=\mathbb E\sum_i M_{ij}w_i\cdot\partial_i A .
 \end{aligned}                                                       \tag{6}
$$
证明时取单点无穷小旋转 $\delta z_{i\alpha}=T_i,\ \delta T_i=-z_{i\alpha}$，作用于 $A w_{i\alpha}$ 积分，按 $i,\alpha$ 求和，得到首式。作用于 $T_j A w_{i\alpha}$，再减去将旋转轴及乘子的 $T$ 全换成 $Y$ 后的等式，$i=j$ 时微分乘子的项互消。场只在 $T$ 轴，故得次式。此证明不需在单位球边缘写边界条件。

## 三　梯度方程给出的平方恒等式

对光滑 $\psi$ 取 $w_i=\partial_i\psi$，记
$$
        \mathcal L\psi=R(w)
              =-\rho^{-1}\sum_i\operatorname{div}_{z_i}(\rho m_i\partial_i\psi).
$$
最后的等式由 (6) 得到。有精确公式
$$
 \boxed{\begin{aligned}
   \mathbb E(\mathcal L\psi)^2
      =\mathbb E\bigg[&
         \sum_i h_i m_i |w_i|^2
           +\sum_{i<j}J_{ij}M_{ij}|w_i-w_j|^2\\
        &+\sum_{ij}M_{ij}\|\partial_i\partial_j\psi\|_{\rm HS}^2
           -\sum_i M_{ii}\, w_i^{\mathsf T}(\partial_i^2 U_i)w_i\\
        &+g(w)^{\mathsf T}Dg(w)\bigg].
 \end{aligned}}                                                      \tag{7}
$$
按 (4) 和凹性右侧各项非负。

线性势时 (7) 就是[向量高度公式 (1)](../longitudinal-zero/vector-height.md#结论)的 $\lambda=0$ 情形。给出非线性势的微分细节。简记 $H=\sum_i h_i z_i\cdot w_i,\ g=g(w)$。展开 $R^2$ 后在 $HR$ 上用 (6) 首式，余下部分写成
$-\sum_j g_j(H_j(w)-(Mg)_j)+g^{\mathsf T}Dg$，用 (6) 次式即得
$$
  \mathbb E R^2
   =\mathbb E\left[\sum_j m_j w_j\cdot\partial_j H
          -\sum_{ij} M_{ij} w_j\cdot\partial_j g_i
          +g^{\mathsf T}Dg\right].
$$
固定 $j,\alpha$，置 $v_i=\partial_{j\alpha}w_i$。则
$$
 \begin{aligned}
  \partial_{j\alpha}H
     &=h_j w_{j\alpha}+\sum_i h_i z_i\cdot v_i,\\
  \partial_{j\alpha}g_i
     &=g_i(v)+J_{ij}(w_i-w_j)_\alpha
              +\mathbf1_{\{i=j\}}\big[(\partial_i^2 U_i)w_i\big]_\alpha .
 \end{aligned}
$$
含 $v$ 的两项合并后再用 (6) 次式，测试 $A=w_{j\alpha}$，恰得 $\mathbb E\sum_iM_{ij}|\partial_i w_{j\alpha}|^2$，因为 $v_i=\partial_i w_{j\alpha}$。其余项按对称性合并，证明 (7)。

## 四　像的稠密性

先设全部 $h_i>0$。为使 (7) 能直接用于方差，只要 $\mathcal L$ 在光滑函数上的像稠密于 $L^2(\rho)$ 的均值零子空间即可。多维可见坐标时，下述提升算子在球面上可能退化，故给出不要求一致椭圆性的证明。

将 $z$ 提升回各点的单位球面，使用乘积均匀概率。对 $a=T,Y$ 记 $X_{i,a,\alpha}$ 为第 $i$ 点在 $a,z^\alpha$ 两坐标的转动生成元。将 $\rho$ 除以单点投影先验密度的乘积，改成相对于投影先验的密度，记为 $p$。置
$$
        B=-\sum_{i,a,\alpha}X_{i,a,\alpha}
                                (p b_i X_{i,a,\alpha}).
$$
在只读 $z$ 的光滑函数上，$B=p\mathcal L$。这可由二次型看出，因为对 $a$ 求和产生 $r_i^2$，而 $B$ 与各点隐藏平面内的旋转交换。

设 $u(z)$ 垂直于 $\mathcal L$ 的像。把 $u$ 按相同方式提升到球面，属于乘积先验下的 $L^2$。对任意球面多项式 $\varphi$，
$\langle u,B\varphi\rangle=0$，因为可先对各点的隐藏平面转角平均，所得函数是 $z$ 的多项式。以下沿用[球谐截断](../longitudinal-zero/variational.md#逼近极小值)的双交换子方法。

以 $P_k$ 表示总球谐次数恰为 $k$ 的正交投影，转动生成元与这些投影交换，在第 $k$ 层范数至多 $C(1+k)$。对任意光滑乘子 $d$ 和任意 $m$，有
$$
            \|P_k d P_l\|\le C_{d,m}(1+|k-l|)^{-m}.
$$
确实乘子总次数小于 $|k-l|$ 的各项都没有贡献，其余球谐展开的一致范数余项任意幂衰减。取实光滑 $\zeta$ 在 $[0,1]$ 为一，在 $[2,\infty)$ 为零，置 $A_R=\sum_k\zeta(k/R)P_k$。双交换子 $[A_R,[A_R,B]]$ 的 $k,l$ 块是
$$
    \big(\zeta(k/R)-\zeta(l/R)\big)^2 P_k B P_l .
$$
在非零块上 $\min(k,l)\le2R$，所以平方系数乘 $(1+k)(1+l)$ 至多 $C(1+|k-l|)^2$。故双交换子范数一致有界，且在有限次向量上趋零，因而强收敛到零。此处固定图和场，常数无需一致。

以 $A_R^2u$ 作多项式测试，得到
$$
      \langle A_Ru,B A_Ru\rangle
          =-\tfrac12\langle u,[A_R,[A_R,B]]u\rangle\longrightarrow0 .
$$
由 (5)，所有 $X_{i,a,\alpha}A_R u$ 皆在二阶均方下趋零。于是分布意义下 $X_{i,a,\alpha}u=0$。这些生成元及其交换子包含每点的全部坐标转动，故 $u$ 在每点的任意旋转下不变，等于常数。也可先对 $u$ 作 $P_k$ 投影，再在光滑层上用上述交换子。这样即证像的稠密性。

## 五　方差

取光滑 $\psi_l$ 使 $\mathcal L\psi_l\to F-\mathbb E F$ 于 $L^2$。用 (6) 首式和 (7) 第一项，
$$
 \begin{aligned}
 |\mathbb E[F\mathcal L\psi_l]|^2
   &=\left|\mathbb E\sum_{i\in S}m_i\partial_i F\cdot\partial_i\psi_l\right|^2\\
   &\le\mathbb E\sum_{i\in S}\frac{m_i}{h_i}|\partial_i F|^2
             \cdot\mathbb E(\mathcal L\psi_l)^2 .
 \end{aligned}
$$
送极限即得 (1)。$S$ 外允许场为零，由先加小正场再送零即可。取 $S$ 内 $h_i=\epsilon a_i$，其余点 $h_i=0$，用第一节的 $m_i$ 公式送 $\epsilon\downarrow0$，得到 (2)。

最后当 $h_i=0$ 于全图，逐个 $z$ 有 $K_{ij}(z)\le C(D_0) r_i^2$。若 $j=i$ 直接成立；若 $j\ne i$，在条件圆周图再给定其余所有自旋，点 $i$ 的场模长至多 $D_0$，故其 $Y_i$ 均值绝对值至多 $D_0r_i^2$，从零场积分协方差界即可。再用
$$
      |\nabla_{s_i} F|^2=|\partial_i F|^2-(z_i\cdot\partial_i F)^2
                   \ge r_i^2|\partial_i F|^2
$$
即得 (3)。

对[整带判别](ramp.md#五整个带上的确定测试)的两根自由柱，若能在单根柱中用只读上述可见坐标的测试同时达到非消失方差和 $O(1/(L^3\log L))$ 的平均梯度能量，则与 (3) 矛盾。现有判别既用全部分量，也在两根柱的混合下计算方差。把其中一项移到 (3) 的范围，并不能自动解决另一项。
