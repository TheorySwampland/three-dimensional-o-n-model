# 有限多个方向的缩放自旋差

研究推导，待复核。沿用[超过立方根的尺度](limit.md)的 $G,L,M_N$，固定 $|\beta-NG_0|\le C_0$。本页对任意 Gibbs 态，或有限窗距任意确定性边界至少 $2M_N$ 的情形，比较放大 $\sqrt N$ 以后的局部取向差。不对测试方向作随机旋转。

## 结论

取含 $0$ 的固定有限窗 $F$、其中无重复的无向非自环边表 $\mathcal A$（可为空）以及任意指定的 $k$ 个正交单位方向 $v_1,\ldots,v_k$，$k$ 固定。取两个独立的中心高斯阵 $Z,\Phi$，其中 $Z$ 是[点积涨落](fluctuation.md)的 $S_{\mathcal A}$ 协方差高斯，$\Phi$ 的 $k$ 列相互独立，每列协方差为 $G$。则
$$
 \boxed{\begin{aligned}
   &d_{\rm TV}\left(
    \operatorname{Law}\left(
       \big(\sqrt N(C_{ij}-G(i-j))\big)_{\mathcal A},
       \big(\sqrt N\, v_a\cdot(s_i-s_0)\big)_{i\in F\setminus\{0\},a}
                       \right),
    \operatorname{Law}\left(Z,(\Phi_i^a-\Phi_0^a)_{i\in F\setminus\{0\},a}\right)
   \right)\\
   &\hspace{40mm}\le C_{F,k} N^{-1/4} L^6 .
 \end{aligned}}                                                       \tag{1}
$$
特别可给前文的点积总变差改用此误差。这里没有给出 $\sqrt N\,v_a\cdot s_0$ 自身的同类比较。场在整个有限窗的共同偏移被差分去掉了。

## 小盒均值的梯度

记 $m=M_N$，$\ell=\lfloor cN^{1/3}\rfloor$。在包含中心半径 $m$ 的观察盒应用[小盒同时事件](patch.md#同时使用的小区域)。如外部更远，可先条件于该盒外部。在中心固定比例的 $m$ 盒内，有
$$
     |C_{ij}-G(i-j)|\le C/m,\qquad
     |D_i^A|\le C/m^2                                                  \tag{2}
$$
对所有相应深度至少 $2\ell$ 的小区域 $A$ 同时成立，见[反例长度与取平均](limit.md#取平均及固定距离)。对一个指定方向 $v$ 写 $X_i=v\cdot s_i$，$x_i^A=\langle X_i\rangle_A$。补入同一类事件
$$
       \left|\frac1{|I|}\sum_{i\in I}(X_i-x_i^A)\right|
                    \le C\epsilon\,t^{-1/2},
   \qquad \epsilon=L^2/\sqrt N ,
$$
其中 $I$ 为深点中的任意边长 $t\le\ell$ 立方体。由[小盒矩 (2)](cell.md#线性读数在小区域内的矩)仍只去掉 $C e^{-c L^2}$ 的概率。固定 $k$ 个方向可同时使用。另对中心区内边长 $1\le t\le m$ 的任意立方体，
$$
                    |I|^{-1}\sum_{i\in I}|X_i|\le C/\sqrt t.         \tag{3}
$$
确实左侧至多为 $|I|^{-1}|\sum_{i\in I}\operatorname{sgn}(X_i)s_i|$，平方后用 (2) 对 $C_{ij}$ 的绝对值求和。

取[分割](patch.md#两个指标的光滑分割)中以原点为特殊中心的一份，只用单个小盒 $A(a)$。记 $A_0=Q_{10\ell}(0)$，$\widetilde x_i=\sum_a \xi_a(i)x_i^{A(a)}$，故中心 $Q_{\ell/2}$ 内等于 $x_i^{A_0}$。由球面分部及[方向协方差 (6)](cell.md#协方差中的一枚远端)，
$$
      G_0\mathcal L_i\widetilde x_i
          =P_i+A_i+\sum_{j\sim i} B_{ij},\qquad
      |P_i|\le C\{m^{-2}(|X_i|+\epsilon)+1/(N\ell)\}.               \tag{4}
$$
$A,B$ 是前文 (5) 的单指标版本，将 $Z^{ab}_{ij}$ 换成 $x_i^{A(a)}-X_i$，去掉第二指标的单位分割。故 $B$ 反对称且 $|B|\le C\epsilon/\ell$。$A$ 的绝对值至多 $C\epsilon/\ell^2$，对尺度 $s$ 的光滑权取空间平均时还可再乘 $C/\sqrt{\min(s,\ell)}$，由单指标事件及[二进分格](patch.md#同时使用的小区域)得到。

用 (4) 在中心区作格林反演，取半径为 $m$ 一小固定倍的光滑截断格林核。解在观察点的值和一阶差分，各由一个平滑平均及右端与核的卷积给出，正如[六维平滑](patch.md#六维平滑和弱方程)的证明。对平滑平均用 (3)，两项分别至多 $C m^{-1/2}$、$C m^{-3/2}$。对半径 $s$ 的二进环带，格林核的 $a$ 阶差分为 $O(s^{-1-a})$，$a=0,1$。对 $P$ 用 (3)，对 $A$ 用光滑平均，对 $B$ 分部一次，三项代价之和至多
$$
 C\sum_{s\lesssim m}s^{2-a}
 \left[
    m^{-2}(s^{-1/2}+\epsilon)+\frac1{N\ell}
     +\frac{\epsilon}{\ell^2\sqrt{\min(s,\ell)}}
     +\frac{\epsilon}{s\ell}\right]\le C m^{-1/2-a}.
$$
因此对于 $i$ 在 $Q_{\ell/3}$，有
$$
         |x_i^{A_0}|\le C m^{-1/2},\qquad
               |\nabla x_i^{A_0}|\le C m^{-3/2}.                     \tag{5}
$$
条件律的点积均值也满足
$$
           |g^{A_0}_{ij}-G(i-j)|\le C_F m^{-2}\qquad(i,j\in F).      \tag{6}
$$
确实在半径 $\ell$ 内有 $|g^{A_0}-G|\le C/m$ 及 (2)，由[小盒方程 (1)](cell.md#结论)有 $|\mathcal L_i(g^{A_0}-G)_{ij}|\le C m^{-2}/\langle i-j\rangle$。对固定距离应用[混合差分 (3)](interior.md#局部方程的反演)即得，因为 $1/(m\ell^2)\le 1/m^2$。以上 (5)、(6) 等关于 $A_0$ 内条件均值的结论本身只依赖该盒外的样本，故可按好外部条件使用。

## 两类读数的联合分部

在满足上述结论的 $A_0$ 条件律下工作。写 $Y_{ij}=\sqrt N(C_{ij}-g_{ij}^{A_0})$，
$T_i^a=\sqrt N(v_a\cdot s_i-x_i^{A_0,a})$，其中 $x^{A_0,a}$ 按 $v_a$ 取。以 $f$ 为 $(Y_{\mathcal A},(T_i^a-T_0^a)_{i\ne0,a})$ 的光滑实函数，假设其自身及一阶偏导均至多一。以下期望均取条件律。

对 $Y$ 的 Stein 式沿用[点积涨落 (3)–(4)](fluctuation.md#条件律的-stein-等式)。对 $R_{ij}=\mathbb E[Y_{ij} f]$ 的方程，新增的方向导数项只在 $i\in F$ 出现，每项是
$$
          \mathbb E[(v_a\cdot s_j-C_{ij} v_a\cdot s_i)
                                         \partial_{T_i^a}f] .
$$
把差分看成 $T$ 的线性函数后微分，故原点的导数为相应各偏导的负和。在半径 $O_F(N^{1/4})$ 内由 (5) 和方差界，新增项均为 $O_F(m^{-1/2})$，常数也允许依赖 $k$。该处测试的每个指定行绝对和有界，不产生半径因子。对角提取给 $\sup|D'_i|\le C_F(N^{-1/4}+m^{-1/2})$。末步的六维混合差分反演中，半径 $s$ 的层上新增项最多 $C_F s^3$ 个，离观察窗远的层乘 $C_F s^{-6}$，故在原文 (4) 右侧只多 $C_F m^{-1/2}$。

对 $R_i^a=\mathbb E[T_i^a f]$，同样减去平均等式再乘 $\sqrt N$，得
$$
 G_0\mathcal L_i R_i^a
   = \mathbb E[\partial_{T_i^a}f]
             +O_F(N^{-1/2}+m^{-2}+m^{-1/2}|\mathbb E[\sqrt N(e_i-\mathbb E e_i)f]|)
             +\mathbf1_{i\in F}O_F(m^{-1/2}).                         \tag{7}
$$
前面非接触余项中的最后一项来自 $e_i$ 与自旋乘积一次展开，系数为 $b x_i^{A_0,a}$。二次余项用[小盒矩 (2)](cell.md#线性读数在小区域内的矩)即可。接触项中 $v_a\cdot P_i v_b-\mathbf1_{a=b}$ 与 $v_a\cdot P_i s_j$（$P_i=I-s_i s_i^{\mathsf T}$）由 (5) 和方差界控制。首项在 $F$ 外约定为零。

说明如何处理 (7) 的非接触余项。用上段对 $Y$ 的方程，写 $L_i=b\mathbb E[\sqrt N(e_i-\mathbb E e_i)f]=D'_i-B_i$。已有 $|D'_i|\le C_F m^{-1/2}$ 于半径 $cN^{1/4}$ 内，且 $\|B\|_{\ell^2}\le C_F$。因此 (7) 的前一组余项为 $O_F(m^{-1}+m^{-1/2}|B_i|)$。从 $R_i^a$ 减去 $\sum_{j\in F}G(i-j)\mathbb E[\partial_{T_j^a}f]$，剩下的函数一致有界。半径 $r=cN^{1/4}$ 内用三维格林差分求解，计算 $F$ 内各点与原点的差。截断项至多 $C_F/r$，常数误差用 $\sum_{Q_r}|\nabla G|\le Cr$，$B_i$ 项用 $\sum|\nabla G|^2\le C$，得到
$$
 \left|\mathbb E[(T_i^a-T_0^a)f]
       -\sum_{j\in F}(G(i-j)-G(j))\mathbb E[\partial_{T_j^a}f]\right|
         \le C_F(r^{-1}+r/m+m^{-1/2})\le C_F N^{-1/4}L^4 .
$$
右边偏导组合正对应高斯差分的协方差行，且没有点积读数的偏导。

联合比较高斯非退化，条件下的联合读数为增广 Gram 阵的仿射像，仍有对数凹密度。两类等式合用[高斯平滑与总变差](fluctuation.md#从光滑测试到总变差)，得按条件均值中心化时的误差 $C_F N^{-1/4}L^5$。按 (5)–(6) 改用结论中的中心，最多增加 $C_F\sqrt N(m^{-3/2}+m^{-2})$。对外部取平均、加上坏概率，证得 (1)。
