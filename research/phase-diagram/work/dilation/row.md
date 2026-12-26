# 多添一行得到全部有限分量的真实磁重权点积

研究推导，待复核。任意有限零场铁磁单位球面图，整数 $N\ge3$。取
$$
   T=\sum_i s_i,\qquad
   \Gamma=\langle |T|^2\rangle,\qquad
   G_{ij}=\langle s_i\cdot s_j\rangle,\qquad
   G_{ij}^{\star}=\langle(s_i\cdot s_j)|T|^2\rangle/\Gamma .
$$
用[固定边重数的关联矩阵](../inequality/incidence.md#每条边给一列)及[任一点的压缩](../inequality/compress.md#从二阶到一阶)。这次从一阶样本出发，添一行得到一根新的零向量，用它和原零向量在两处的长度计算 $G^\star$。两个零向量的混合系数都严格为正。投影到较低维时仍给整个 $N$ 维的读数，保留了[对角收缩 (2)](collision.md#对角收缩)里的二荷修正。

## 结论

以下任选一组 $m\le N$，
$$
  (m,\mathbb F,\delta)=(3,\mathbb H,4),(4,\mathbb C,2),
                        (6,\mathbb R,1),\qquad k=\delta+1 .
$$
记 $h_i$ 为前 $m$ 个分量的投影长度。它是样本的一部分，这里没有加外场。下节给出一份公共的概率表 $\ell$ 及在指定 $i$ 添行后的另一份概率表 $\nu$，具有 $\nu_i>0$。置
$$
   \lambda=\frac{N-2}{2N},\quad \lambda_0=\frac{m-2}{2m}
                       =\frac1{k+1},\qquad
   x_i=\frac{\ell_i-\nu_i}{\ell_i+\nu_i},\qquad
   A_i=\frac{1-\lambda}{1-\lambda_0}(1+\lambda_0 x_i),
$$
并令
$$
      t_i=\frac{A_i-\lambda}{A_i+\lambda},\qquad
        W_i=\frac N m h_i^2(A_i-\lambda x_i).
$$
则
$$
   \boxed{\quad
     G_{ij}=\Gamma\,\mathbb E\ell_i\ell_j,\qquad
     G_{ij}^{\star}=\mathbb E\left[
                 W_i\frac{\nu_j+t_i\ell_j}{\nu_i+t_i\ell_i}
                             \right] .\quad}                        \tag{1}
$$
这里 $j$ 可以任取，包括 $i$。特别地
$$
         \mathbb E W_i=1,\qquad
         0\le W_i\le N/m,\qquad
         2/N\le t_i\le N/(2N-2).
$$
后两界只用 $1-\lambda\le A_i\le1+\lambda$ 和
$0<A_i-\lambda x_i\le1$。当 $m=N$ 时 $W_i=1$，并有
$$
          t_i=\frac{\ell_i+(2/N)\nu_i}{(2-2/N)\ell_i+\nu_i}.
$$
每个固定 $i$ 都可用同一张一阶样本，再分别添行。式 (1) 没有对新旧两根向量的坐标取交叉内积。

设回到三维最近邻偶周期，$j$ 为 $i$ 的近邻，$X=\chi_L$。则 $\Gamma=V X$，
$$
 \boxed{\qquad
      \frac{X'}{3 X^2}=\frac V X
       \left(\mathbb E\left[W_i\frac{\nu_j+t_i\ell_j}{\nu_i+t_i\ell_i}\right]
             -\frac{\mathbb E\ell_i\ell_j}{\mathbb E\ell_i^2}\right).
          \qquad}                                                   \tag{2}
$$
括号只用当前边强的随机表，未对其抽样律求导。若要证明一次倒数的正向增温粗界，还需把括号上界做到 $O(X/V)$。

## 一阶样本和加行规则

设 $\alpha=m/2$。将余下 $N-m$ 个实分量记为 $y_i$，$h_i=(1-|y_i|^2)^{1/2}$。未加相互作用时 $y_i$ 服从单点球面投影律，给定后活动方向独立均匀。以下以 $y$ 的先验作为起始测度，再乘
$$
        \exp\sum_{i<j} J_{ij}(y_i\cdot y_j-h_i h_j).
$$
按每条原边的非负整数重数 $n_{ij}$ 作和，乘
$\prod_{i<j}(J_{ij} h_i h_j)^{n_{ij}}/n_{ij}!$。给每份副本编号，总列数为 $s=\sum n_{ij}$。这是把活动方向的相互作用按 $1+$ 点积展开。

对 $r=1,2$，再对 $\sum_i d_i=s+r$ 的行数表求和。矩阵 $B$ 在每点 $i$ 有 $d_i$ 行，每列是上述一份边副本。各列在两端的行上取独立标准 $\mathbb F$ 高斯，其余为零。标准高斯的每个实坐标方差都是 $1/\delta$。写 $D_h$ 为按行放 $h_i$ 的对角阵，$E_i$ 为第 $i$ 组行的投影。乘上
$$
       \frac{H_B(h)^2}{2^{s+r}\prod_i d_i!(\alpha)_{d_i}},\qquad
       H_B(h)=\det D_h\,\det(B^*D_h^{-1}B).
$$
上升阶乘用 $(\alpha)_d$。零列时取空行列式一。几乎处处 $h_i>0$，$B$ 在非零权上满列秩。在四元数上正阵行列式为 Moore 行列式。这一有限测度记作 $\Omega_r$，包括原球面零场配分的公共逆因子。

取 $\ker (D_h^{-1/2} B)^*$ 的任一标准正交基 $U$，令 $M_i=U^* E_i U$。在一阶，$U$ 只有一列，$\ell_i=M_i$。在 (1) 左侧的期望中，先在 $\Omega_1$ 归一后取样。指定 $i$，添一行 $g$，仅在接触 $i$ 的列上放独立标准高斯，其余为零。新行仍属 $i$。记
$$
    C=D_h^{-1/2}B,\qquad
    v=\frac{(-C(C^*C)^{-1}g^*/\sqrt{h_i},\,1)}
             {\sqrt{1+g(C^*C)^{-1}g^*/h_i}} .
$$
空列时上段向量取零。把新行放在最后，并把原来的 $U$ 末尾补零。$v$ 是新核中与原来一列正交的单位向量，$\nu_j$ 就是它在组 $j$ 上的平方长度，组 $i$ 包括末行。

## 两阶的质量和核

沿用 $z_i=s_i^1+\mathrm i s_i^2,\ S=\sum_i z_i,\ \Lambda=\langle |S|^4\rangle$，未除 $\sqrt2$。则
$$
        \Omega_1(1)=\Gamma/N,\qquad \Omega_2(1)=\Lambda/16 .           \tag{3}
$$
事实上[逐列展开 (1)](../inequality/incidence.md#每条边给一列)用的是 $z/\sqrt2$，还要除以 $(r!)^2$。取按 $h_i$ 加权的端窗，系数行列式正是 $H_B(h)$，因为
$\det(D_h+B\operatorname{diag}(u)B^*)$ 的所有列变量的积系数等于上述 Gram 公式。对任意端窗 $p$ 再逐点将 $h_i$ 乘 $p_i$，比值为 $\det(\sum_i p_i M_i)$。这是将 $D_h^{1/2}$ 提出后按 $C$ 的像与其正交补分块得到。故一阶给出 (1) 首式，二阶按 $\Omega_2$ 归一的律 $\mathbb E_2$ 满足[行分布式 (1)](collision.md#一份随机矩阵)。将二阶矩阵写成
$$
       M_l=a_l\begin{pmatrix}1+z'_l&y'_l\\
                                 \bar y'_l&1-z'_l\end{pmatrix},
       \qquad \xi_l=(z'_l,y'_l)\in\mathbb R^k .
$$
这里 $a_l\ge0,|\xi_l|\le1$，$a_l=0$ 时可取 $\xi_l=0$。于是
$$
        G^\star_{ij}
          =\frac{N^2\Lambda}{4\Gamma}\,
                  \mathbb E_2 a_i a_j
                      (1-\lambda+\lambda\,\xi_i\cdot\xi_j).           \tag{4}
$$
这是[对角收缩 (2)](collision.md#对角收缩)的第二式，不需要平移不变。

## 加行后用哪个偏置

若 $B'$ 是添行后的矩阵，则 $H_B(h)/H_{B'}(h)=s_i'/h_i$，其中 $s_i'$ 是新核正交投影在末行的对角元，即 $|v_{\rm end}|^2$。由一次秩一更新直接得到。固定二阶的行数表 $d'$，指定组 $i$ 最后一条行为新加行。将一阶测度加行改写为二阶测度时，乘子为
$$
          2d_i'(\alpha+d_i'-1)(s_i')^2/h_i^2 .
$$
若删去该行后不满列秩，则 $s_i'=0$，无贡献。若 $d_i'=0$，按零处理。

在二阶表内，组 $i$ 的行律在该组的共同酉变换下不变，因每列在该组恒零或为各向同性高斯，Gram 权也不变。因此可用该行空间中的均匀单位向量代替指定末行。在二阶核内看它的投影，方向为新增向量，压去这根向量后的正交补对应旧的一阶核。由于 $d_i'(\alpha+d_i'-1)$ 恰为该行空间中标准高斯长度的四阶矩，令 $w$ 为给定 $M_i$ 后协方差 $M_i$ 的标准化高斯，则对任意有界测试 $\Psi(\ell,\nu)$ 有
$$
       \mathbb E[h_i^2\Psi(\ell,\nu)]
        =\frac{2\Omega_2(1)}{\Omega_1(1)}
          \mathbb E_2\mathbb E_w |w|^4\Psi(\ell,\nu).                 \tag{5}
$$
右边的 $\nu_l=w^*M_l w/|w|^2$，$\ell_l=\operatorname{tr}M_l-\nu_l$。$w=0$ 时记整项为零，不要求核基可测选择的唯一性，只需选取任一可测版本。式 (5) 也适用于非负测试。

## 只用新增方向的前两个读数

在 (5) 右边写 $x_l=(\ell_l-\nu_l)/(\ell_l+\nu_l)$，零分母时取零。记 $c_*=4k/\delta$。由[方向均值 (3)](shadow.md#压缩所选的方向)或直接算高斯四次矩，
$$
 \begin{aligned}
     \mathbb E_w |w|^4&=c_* a_i^2(1+|\xi_i|^2/k),\\
     \mathbb E_w |w|^4 x_l&=-c_* a_i^2\frac{k+1}{k}\,\xi_i\cdot\xi_l .
 \end{aligned}                                                       \tag{6}
$$
第二式只须用于 $a_l>0$。确实 $x_l=1-\nu_l/a_l$，而
$\mathbb E_w |w|^2 w w^*=(\operatorname{tr}M_i) M_i+(2/\delta)M_i^2$。
这是用 $(\ell,\nu)$ 代替原二阶矩阵的关键。

按 $t_i$ 的取法，
$$
      (A_i-\lambda x_i)\frac{\nu_j+t_i\ell_j}{\nu_i+t_i\ell_i}
               =\frac{a_j}{a_i}(A_i-\lambda x_j).
$$
若 $a_j=0$ 两边取零。将右侧乘 $|w|^4$ 再给定矩阵取均值，由 (6) 得
$$
       \frac{c_*}{1-\lambda_0}\,
                   a_i a_j(1-\lambda+\lambda\,\xi_i\cdot\xi_j).
$$
$a_i=0$ 时此等式按整个乘积为零延拓。因 $c_* /(1-\lambda_0)=2m$，代入 (5) 并用 (3)–(4) 得到 (1) 第二式。最后沿周期的全部无向边求和，$X'=3\Gamma(G_{ij}^\star-G_{ij})$，故有 (2)。

(5) 中根依赖的 $h_i^2$ 必须保留。投影降维后通常不能直接声称忘掉新增方向的表在每个指定根上都有相同的无偏律。
