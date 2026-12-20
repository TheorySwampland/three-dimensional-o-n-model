# 任意外自旋的得分矩阵和局部截断

沿用[球面得分](../continuity/score.md#一一个全图矩阵)。设 $D\subset\mathbb Z^3$ 为有限区域，单位球面先验，分量数 $N\ge2$，最近邻铁磁边强 $N b_{ij}$，$0\le b_{ij}\le b<G_0$。允许在 $D$ 外取任意自旋及其混合，假设 $D$ 内的单点条件核如上述模型。记
$$
      K_b=(bL+a_b)^{-1},\qquad (K_b)_{00}=1
$$
为[全格核](../continuity/many-component.md#结论)。$a_b>0$，$b=0$ 时取 $a_b=1$。令 $g_{ij}=\mathbb E[s_i\cdot s_j]$，以及
$$
 \begin{aligned}
 M_{ii}&=1+\sum_{j\sim i} b_{ij}g_{ij}+\epsilon,\qquad
 M_{ij}=-b_{ij}\quad (i\ne j\text{ 在 }D\text{ 中}),\\
 \epsilon&=C_0/N,\qquad K=M^{-1},\qquad U=g|_D-K .
 \end{aligned}
$$
对角一行包含外邻。$C_0$ 为固定足够大的绝对常数。

## 结论

对 $i\in D$ 记 $R_i$ 为到外部的最大范数距离。有
$$
  \boxed{\qquad
     |\mathbb E s_i|^2\le U_{ii}
        \le C\left(\frac1{N a_b}
                              +e^{-c\sqrt{a_b}R_i}\right).
  \qquad}                                                             \tag{1}
$$
常数绝对。若为自由图，右侧只需第一项，不论内部有多少删边或弱边。因 $K\le K_b$ 逐项成立，特别有
$|g_{ij}|\le K_b(i,j)+\sqrt{U_{ii}U_{jj}}$。对自由图的衰减，另有[钉点方法的有质量上界](../continuity/many-gap.md#二全格比较)，该方法在质量足够大时连同误差一起衰减。

在 $D$ 内全部边为 $Nb$ 时，记固定窗 $A\subset D$ 到外部距离为 $R$。则
$$
 \begin{aligned}
     \max_{i,j\in A}|g_{ij}-K_b(i,j)|
          &\le C\left((N a_b)^{-1}+e^{-c\sqrt{a_b}R}\right),\\
     W_2\big(\mu_A,\mathcal N(0,K_b|_A\otimes I_N/N)\big)
          &\le C_A\left((N a_b)^{-1/2}+e^{-c\sqrt{a_b}R}\right).
 \end{aligned}                                                       \tag{2}
$$
$W_2$ 取全部自旋连在一起的欧氏距离。$b$ 距 $G_0$ 固定正距离时，(2) 为分量数的平方根误差和边界距离的指数小量。在 $a_b=0$ 时请用[无质量也有效的估计](../continuity/score.md)。

## 核和环带

由[得分的 Gram 公式 (2)–(5)](../continuity/score.md#一一个全图矩阵)，
$$
       M\succ0,\quad U\succeq0,\quad
       |\mathbb E s_i|^2\le U_{ii}\le1,\quad
       v_i(Mv)_i\le\epsilon,\qquad v_i=\sqrt{U_{ii}} .                \tag{3}
$$
最后一式只用于不接外界的点。确实只须把该页的每条边系数换成 $b_{ij}$，局部误差估计只用度数和强度上界。还可将 $C_0$ 增大一，使 $M$ 严格大于得分 Gram 矩阵，故 $v_i>0$。因 $K_{ii}\le1$，由[固定对角与增边](../continuity/many-component.md#一一个固定对角的比较)，
$$
              0\le K_{ij}\le K_b(i,j)
                 \le \frac{C e^{-c\sqrt{a_b}|i-j|_\infty}}
                            {1+|i-j|_\infty}.                         \tag{4}
$$
最后一式可从 $i$ 出发先走到一半距离处，用[首次出球的指数估计](../continuity/score.md#二内点较大值必向外增长)，再用该文第三节的无质量型上界。小 $b$ 时也可直接用有固定杀率的最近邻级数。

写 $\|x\|_M^2=x^{\mathsf T}M x$。对任意实截断 $\chi$，按各条边直接展开有
$$
 \|\chi x\|_M^2=\sum_j \chi_j^2 x_j(Mx)_j+
          \sum_{jk\text{ 内边}} b_{jk}(\chi_j-\chi_k)^2 x_j x_k .     \tag{5}
$$
乘积 $\chi x$ 逐项取。固定 $i$，令 $w=K\mathbf e_i$。取 $\ell\ge4$，令 $\chi$ 在 $B_{\ell/2}(i)$ 为一、$B_\ell(i)$ 外为零，取值在 $[0,1]$，相邻差至多 $C/\ell$。由 $Mw=\mathbf e_i$、(4)、(5)，
$$
            \|(1-\chi)w\|_M^2\le
                           C\ell^{-1}e^{-c\sqrt{a_b}\ell} .           \tag{6}
$$
没有用 $M$ 的行和非负。

## 一个正的比较向量

令 $z>0$ 解 $Mz=z^{-1}$，右侧逐项取倒数。它是
$\frac12 x^{\mathsf T}M x-\sum_i\log x_i$ 在正象限的唯一极小点，存在性来自正定性和边界发散。置 $\rho_i=1/z_i$，于是 $z=K\rho$。对任意环带 $E=\{j:\ell\le |i-j|_\infty<2\ell\}$，以 $\rho_E$ 表示在环带外置零。则
$$
                  \rho_E^{\mathsf T}K\rho_E
                  \le\sum_{j\in E}\rho_j z_j=|E|.
$$
用 (6) 及能量的 Cauchy，
$$
  \sum_{j\in E}K_{ij}\rho_j
   =\rho_E^{\mathsf T}(1-\chi)w
      \le\sqrt{|E|}\,\|(1-\chi)w\|_M
                        \le C\ell e^{-c\sqrt{a_b}\ell}.
$$
半径四以内的点合计同理由 $K_{ii}\le1$ 得一致上界。对二进半径求和得到
$$
                             z_i\le C/\sqrt{a_b}.                    \tag{7}
$$
若 (3) 的最后一式在全部点成立，直接有 $v\le\sqrt\epsilon\,z$。事实上在 $v-\sqrt\epsilon\,z$ 严格为正的点上，施行 $M$ 后为负。用由这些点组成的主子矩阵，其逆非负，且跨界非对角元非正，即得矛盾。这就证明自由边界结论。

## 外界的截断

现取 $R_i$ 足够大，选 $\ell$ 与 $R_i$ 同阶且 $8\ell\le R_i$。令 $\psi$ 在 $B_{3\ell}(i)$ 为一，在 $B_{4\ell}(i)$ 外为零，取值及差分同前。用 (3)、(5) 得
$$
                        \|\psi v\|_M^2\le C(\epsilon\ell^3+\ell).
$$
把 $B_{2\ell}(i)$ 内的值改为 $M$ 调和延拓，所得 $h$ 非负，因这是非负边值的正定 $M$ 矩阵 Dirichlet 问题。它在固定外值下使二次型最小，故有同样的能量上界。由 $\chi$ 支撑在调和区域内，
$$
      h_i=((1-\chi)w)^{\mathsf T} M h
                 \le C(1+\sqrt\epsilon\,\ell)e^{-c\sqrt{a_b}\ell}.     \tag{8}
$$
在 $B_{2\ell}(i)$ 内比较 $v$ 与 $h+\sqrt\epsilon\,z$。外邻处后者至少为 $v$，内点处若前者严格大于后者，则 $Mv<\sqrt\epsilon/z$，仍与正部的主子矩阵比较矛盾。由 (7)、(8)，
$$
   v_i\le C\sqrt{\epsilon/a_b}+
                      C(1+\sqrt\epsilon\,\ell)e^{-c\sqrt{a_b}\ell}.
$$
最后用 $\ell e^{-c\sqrt{a_b}\ell}\lesssim a_b^{-1/2}$ 即得 (1)。

对内部全部边强相同的图，(2) 余下的步骤与[核比较和平方输运](../continuity/score.md#三核的比较)一致。具体地，记 $\delta=(N a_b)^{-1}+e^{-c\sqrt{a_b}R}$，必要时减小常数 $c$。$\delta$ 大于固定正常数的情形直接有界。否则，对 $A$ 中每个 $i$，在 $B_{\lfloor R/2\rfloor}(i)$ 内对角 $K_{jj}\ge1-C\delta$。由固定对角比较，球内 $K$ 至少为对角 $1-C\delta$ 的全格有质量格林核在球内的接地版本，质量平方至少为 $a_b$。对第 $i$ 行，接地误差至多为 $Ce^{-c\sqrt{a_b}R}$。该全格核与 $K_b$ 的差半正定且对角为 $C\delta$，故逐项差也受此控制。球外则用 (4)。再用 $|U_{ij}|\le v_i v_j$ 得第一行。

在得分分部式中，原自旋减去按 $K$ 组合的得分，平方均值逐点至多为 $U_{ii}$。对固定窗的[平方输运式 (9)](../continuity/score.md#四全自旋的平方输运)，这部分给 $C_A\sqrt\delta$，投影矩阵的误差仍为 $C_A/\sqrt N$。$K$ 与 $K_b$ 在窗内的核差给相应高斯律的 $C_A\delta$ 误差，因两者都有统一正谱下界。这样得到 (2)。
