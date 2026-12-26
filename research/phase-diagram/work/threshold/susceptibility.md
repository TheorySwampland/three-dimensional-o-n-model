# 一荷过点概率与真空二次场的磁化率

研究推导，待复核。沿[过点核](bridge.md)，取任意固定有限 $N\ge2$，三维最近邻零场、偶周截面面积 $D=L^2$ 的无限时间柱。真空平稳层转移记为 $P$，层律为 $\pi$，$r=e^{-E_L}$，$b=1-r$。在一层内，令 $A$ 是任意实对称矩阵，
$$
     Z_A=\sum_{i,j} A_{ij}(X_i X_j-Y_iY_j),
 \qquad
     \mathcal X(A)=\sum_{t\in\mathbb Z}
                  \langle Z_A,P^{|t|}Z_A\rangle_\pi .
$$
每个固定 $L$ 上级数收敛。

当 $b$ 充分小时有
$$
 \boxed{\quad
       \left|\sum_{ij} A_{ij} H_{ij}\right|^2
                 \le C_N b\,\mathcal X(A).
          \quad}                                                    \tag{1}
$$
特别以 $o$ 为第零层原点，$e$ 为任一水平格轴单位向量，置
$$
 \begin{gathered}
     W_x=X_x^2-Y_x^2,\qquad
     V_x=(X_x-X_{x+e})^2-(Y_x-Y_{x+e})^2,\\
     \chi_2=\sum_x\langle W_o W_x\rangle,\qquad
     \chi_{\rm diff}=\sum_x\langle V_o V_x\rangle ,
 \end{gathered}
$$
其中对整个时空柱求和。则在正紧温区
$$
 \boxed{\quad
      \frac{1}{D b}\le\frac{D p_L^2}{b}
                   \le C\min(\chi_2,\chi_{\rm diff}),\qquad
      \chi_2\le C_N\sum_x \langle s_o\cdot s_x\rangle^2 .
        \quad}                                                      \tag{2}
$$
差分先作用于一次自旋，再作平方。$\chi_{\rm diff}$ 未使用各项的正号。

## 证明

$\Psi_X/\Omega$ 记为 $f$，是均方为一的实一荷首函数。它就是[第一荷的矩 (1)](../doubling/moment.md#结论)中协变向量的一个分量乘 $\sqrt N$，故 $\pi f^4\le C_N$。这里取小 $b$，对 $N=2$ 可用该处反号偶隙。令 $(s,t)$ 是平稳相邻层，由
$$
    (u^2-v^2)^2\le \tfrac43 (u^3-v^3)(u-v)
$$
和 $P f=r f$ 得
$$
   \langle f^2,(1-P)f^2\rangle_\pi
             \le \tfrac43\langle f^3,(1-P)f\rangle_\pi
             \le C_N b.
$$
由[同层纵横之差](bridge.md#一荷态的纵横谱)，
$$
    \sum_{ij} A_{ij} H_{ij}
       =\frac{N+2}2\,\langle f^2,Z_A\rangle_\pi .
$$
$Z_A$ 真空均值为零。在常数正交补上用 $1-P$ 作 Cauchy，因 $P\ge0$，
$$
      \langle Z_A,(1-P)^{-1}Z_A\rangle_\pi
                 \le\mathcal X(A).
$$
即得 (1)。

取 $Z_A$ 为 $W$ 的层均值，左侧是 $p_L^2$，右侧的 $\mathcal X(A)=\chi_2/D$。换成 $V$ 的层均值，左侧是 $4(H_{o,o+e}-p_L)^2$。在[反射换标 (1)](cylinder.md#两枚标签可以互换)的证明中，给定该对近邻的条件量 $q-xp\ge0$，故单条水平键就有 $H_{o,o+e}-p_L\ge c p_L$。再用 $D p_L\ge1$ 得第一组。最后，$W$ 是 $(X+\mathrm iY)^2$ 的实部，由[四腿正半定矩阵 (1)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)的对角元
$$
       0\le\langle W_o W_x\rangle
          =4\langle X_oY_o X_xY_x\rangle
          \le 4\langle X_o X_x\rangle^2 .
$$
得到最后一项。

例如在 $E_L\asymp1/L$ 的柱列上，若某个 $\delta>0$ 满足 $p_L\ge L^{-3/2+\delta}$，则两种二次场的磁化率同时至少为 $c L^{2\delta}$。反向由磁化率下界推出过点概率下界尚缺步骤，(1) 只用了两个读数的内积。
