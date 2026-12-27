# 边缘标量的同能角矩和应力检测

**研究推导，待复核。** 取[每个共形不动场](fixed.md)的真磁词空间。$\mathcal E$ 为能量三、内部 $O(2)$ 与空间全正交群均不变的实态。按[维三子空间](../isolation/resonance.md#维数三的对称子空间)，空间只要求全立方不变也给同一个空间，且全部为标量初级。记 $\Pi_d=\mathbf1_{\{d\}}(D)$，$\omega$ 为单位球面面积测度，总量 $4\pi$。给定 $A\in\mathcal E$。以下所有点插入均先在互离的球内外有限能态上取矩阵元。

## 没有角权的同能部分

定义代数直和上的算子
$$
               Z_A=\bigoplus_d
                      \int_{S^2}\Pi_d A(n)\Pi_d\,d\omega(n).
$$
则 $Z_A$ 在每个有限带自伴，与 $D$、平移 $P_i$、特殊共形 $K_i$、转动和内部正交变换均对易。具体有
$$
 \boxed{\begin{aligned}
      Z_A\Omega&=0,\qquad Z_A\Phi^a=4\pi\lambda_A\Phi^a,\\
      Z_A J_i&=0,\qquad Z_A T_{ij}=0,\\
      \langle C,Z_A B\rangle&=4\pi\,\mathcal C(A,B,C)
                                       &&(B,C\in\mathcal E).
 \end{aligned}}                                                    \tag{1}
$$
$\lambda_A$ 为[参照扣除的三点系数 (2)](../isolation/insertion.md#单磁腿附近)，$\mathcal C$ 为[三点响应](../isolation/resonance.md)。所有平移后裔的矩阵都由原初级的矩阵决定，包括与别的初级塔在同一能量相遇的情形。

事实上反演固定单位球面即给自伴性。取有限能态 $u,v$ 的能量差 $d_u-d_v=1$，记 $f(x)=\langle u,A(x)v\rangle$。由伸缩律，$f$ 齐次次数为 $d_u-d_v-3$。按[有缓冲的生成元作用](../stress/radial.md#两个任意径向态的分离配对)，
$$
       \langle u,[P_i,Z_A]v\rangle
            =\int_{S^2}\partial_i f(n)\,d\omega(n)
            =(d_u-d_v-1)\int_{S^2}n_i f(n)\,d\omega(n)=0 .
$$
第二个等号沿球面分部，切向项给二倍的 $n_i$。不同能差的矩阵元自动为零。由伴随性也与 $K_i$ 对易，有限带运算均在代数直和。故初级空间不与后裔混合。真空、一荷及标量三点部分随即得到。

对任一守恒初级 $H_{iI}$，在同能的任一初级 $u$ 上记
$$
                  f_{iI}(x)=\langle u,A(x)H_{iI}(0)\rangle .
$$
把 $u$ 放在无穷远。因其为初级，共同平移不改值，$H$ 的守恒给 $\partial_i f_{iI}=0$。函数 $f_{iI}$ 齐次次数为 $-3$。在 $1<|x|<2$ 对 $x_j f_{iI}$ 取散度，两个球面项由齐次性相消，所以 $f_{jI}$ 的球面平均为零。这证明 (1) 的守恒两行，无须考察张量三点的结构常数。特别，常数标记的一阶共振不能从应力或角流的受保护能量上读出新的标量限制。

## 二次球谐正好检出所有边缘标量

对实对称无迹 $M$ 置
$$
    w_M(n)=\frac{15}{8\pi}\,n^t M n,\qquad
    Z_A^{(2)}(M)=\int_{S^2} w_M(n)\,\Pi_3 A(n)\Pi_3\,d\omega(n).
$$
以 $T(M)=M:T$ 表应力极化，则
$$
 \boxed{\quad
       Z_A^{(2)}(M) B=
          -\frac{9}{8\pi C_T}\langle A,B\rangle\,T(M),
                                      \qquad B\in\mathcal E .
 \quad}                                                             \tag{2}
$$
因此对 $M:M=1$，$\mathcal E$ 上压缩的正算子为
$$
         \Pi_{\mathcal E}\big(Z_A^{(2)}(M)\big)^2\Pi_{\mathcal E}
                 =\frac{81}{64\pi^2 C_T}\,|A\rangle\langle A| .
                                                                    \tag{3}
$$
左边先取能量三的中间投影，未对同一球面两枚无缓冲点算子直接相乘。由[统一正定标](fixed.md#统一常数与旋转筛选)，(3) 的系数在全体不动场有统一有限正上下界。即使 $\mathcal C(A,\,\cdot\,,\,\cdot\,)=0$，这一二次角权也能读出 $A$ 的范数。

证明 (2)。$B$ 为标量，故输出只能落在能量三、内部单态、空间反演偶的自旋二。按[单态重数](../stress/single.md)该空间恰为 $T(M)$ 的极化空间。按共形律和[应力的 Ward 定标](../stress/diagonal.md#非零性与-ward)，
$$
     \langle A(\infty)\, T_{ij}(x)\, B(0)\rangle
          =-\frac9{8\pi}\langle A,B\rangle
                      |x|^{-3}(\hat x_i\hat x_j-\delta_{ij}/3).
$$
确实形状由两个标量和无迹性确定，取一次伸缩通量，$\int n_i n_j(n_i n_j-\delta_{ij}/3)\,d\omega=8\pi/3$，作用于球心的能量为三，号与所引 $-3\Delta/(8\pi)$ 相同。对 $B$ 的作用可先在球内磁词上用共形速度，再按有限能投影和正缓冲传播；伸缩作用在有限带上即为 $D$。将 $|x|=1$ 的点 $n$ 与无穷远交换，用以 $n$ 为心的单位球反演，它保持原点不动，按无穷远的反演坐标张量方向在 $n$ 处不变。于是
$$
      \langle T(N),A(n) B\rangle
         =-\frac9{8\pi}\langle A,B\rangle\, n^t N n .
$$
最后 $\int w_M(n)n^t N n\,d\omega=M:N$ 且 $\langle T(N),T(M)\rangle=C_T M:N$，得 (2)、(3)。上述伸缩通量的取极限也可先把 $B$ 在单位球的磁多项式准备上按 $[0,3]$ 精确匹配，缩小倍率 $s$ 后乘 $s^{-3}$。其径向误差和作用一次 $D$ 后的误差均由谱隙及留一段正传播趋零。

## 互离实模板的对数读数

取支在半径 $1/2$ 内、避开原点的磁多项式 $F_B,F_N$，使能量不超过三的径向投影分别恰为 $B,T(N)$。这样的准备由[有限带稠密性](../isolation/band.md#带任意精度的准备)得到。记 $\Theta$ 为单位球反演，$\mathscr D_r$ 为磁单位伸缩。则
$$
 \boxed{\begin{aligned}
      &\int_{r<|z|<1}
          w_M(\hat z)\,E[(\Theta F_N) A(z)(\mathscr D_r F_B)]\,d^3z\\
      &\quad=-\frac9{8\pi}\langle A,B\rangle(M:N)
                            r^3\log(1/r)+O(r^3).
 \end{aligned}}                                                    \tag{4}
$$
只用分离配对，窗与积分域之间各有固定相对余量。在半径 $u$ 上切开，内、外两组准备的能量三项各付 $(r/u)^3,u^3$，点 $A$ 的因子 $u^{-3}$ 与体积元合为 $du/u$。用[有限能插入的两端乘积率](../isolation/band.md#外测存在时仍可截断谱)或在两侧各留固定正缓冲，带外余项比 $r^3$ 多付 $O((r/u)^\eta+u^\eta)$，其中 $\eta>0$ 由有限谱带给出。两项按 $du/u$ 积分均有界。用 (2) 得 (4)。

若只关心实际磁点，可将 $A(z)$ 也用[有限能带准备](../isolation/band.md#带任意精度的准备)在直径 $\epsilon |z|$ 的小球中逼近，先在固定 $r$ 取 $\epsilon\downarrow0$。式 (4) 所需的是有方向的中间标记。对整个空间以常密度插入的[原标量变分](../isolation/insertion.md)，内外模板不变时以上应力对数项由 (1) 正好消失。尚不能直接以 (2) 代替[三点响应的核条件](../isolation/countable.md)。
