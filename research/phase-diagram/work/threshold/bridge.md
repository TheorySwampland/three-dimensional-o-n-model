# 单条贯通开迹的两点矩阵与一荷首原子

研究推导，待复核。沿用[一荷柱](cylinder.md#柱上的恒等式)的参数及实首向量 $\Psi_X$，$D=L^2$，$\Omega$ 为真空。横图为三维最近邻的偶周期截面，固定有限 $N\ge2$。时间两端各取一个均匀磁窗 $A,B$，并送远。记 $i,j$ 的时间坐标为 $t_i,t_j$，
$$
          H_{ij}=\lim C_{ij}/G,\qquad
          a_L=N|\langle X_i\Omega,\Psi_X\rangle|^2,\qquad
          r_L=(N+2)a_L/N .
$$
内积中 $X_i$ 是层上的乘法算子。$a_L$ 就是真空层均值点积的时间谱在能量 $E_L$ 处的质量。确实各个单点 $X$ 插入的首投影都相同，水平平移固定 $\Psi_X$；求点积有 $N$ 根轴。$H_{ii}=p_L$ 是真实开迹命中概率。

## 核的上下界

在时空柱上有
$$
  \boxed{\quad
      K_{ij}= r_L \cosh(E_L(t_i-t_j))-H_{ij},\qquad
                            K\succeq0 .
     \quad}                                                        \tag{1}
$$
特别对每个时空点对，
$$
     p_L\le r_L,\qquad
     |H_{ij}-r_L\cosh(E_L(t_i-t_j))|\le r_L-p_L .
$$
另有常数 $c,C>0$ 可在任意正紧温区统一选取，充分大 $L$ 上
$$
     \boxed{\quad
         D^{-1}\le p_L\le \frac{C}{D(1-e^{-E_L})},\qquad
         p_L\ge c\, a_L(\cosh E_L-1) .
         \quad}                                                     \tag{2}
$$
当 $E_L$ 充分小时还可取 $p_L\le(1-c)r_L$。第一项上界在 $E_L$ 趋零以外也适用。这里不要求 $L E_L$ 留在某个固定区间。

**证明。** 在两端尚未送远的图中，写 $G(A,i)=\langle A\cdot s_i\rangle$ 等。由[四腿正半定矩阵 (1)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，
$$
      \left(\frac{N+2}{2N}
          [G(A,i)G(B,j)+G(A,j)G(B,i)] - C_{ij}\right)_{ij}
                           \succeq0 .
$$
两端非负加权时直接将各端位置的矩阵相加即可。常数来自
$C_{ij}=\frac{N(N+2)}2\langle A_X X_i B_Y Y_j+A_X X_j B_Y Y_i\rangle$，
按四个指标的三种缩并即可算得。在每个固定有限点集上除以 $G$。首投影给
$$
        \lim\frac{G(A,i)G(B,j)}{G}=a_L e^{E_L(t_j-t_i)}
$$
以 $A$ 为较早端。端面与首态的重叠在比值里消去。再加上反向，即得 (1)。由常对角元 $K_{ii}=r_L-p_L$ 可取逐项绝对值上界。

对 $F=D^{-1/2}\sum_{i\text{ 在一层}} X_i$，真空转移除以首值记为 $T_0$。用[层差的高斯平移 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spacing.md#一复旋转后的高斯平移)于零偏移，在真空向量取二阶项，有
$$
          2\langle F\Omega,(I-T_0)F\Omega\rangle\le1/\beta .
$$
该处范数证明不需有序性。只留一荷首投影，给出
$2D a_L(1-e^{-E_L})/N\le1/\beta$，合用 (1) 及[每层必达 (3)](cylinder.md#柱上的恒等式)得 (2) 第一组。

按[一荷过根计算](cylinder.md#柱上的恒等式)有
$$
  \beta\sum_{j\sim i}(H_{ij}-p_L)
      =p_L(\theta_L+N+\beta\sum_{j\sim i}g_{ij}-6\beta)
      \in[c\,p_L,C\,p_L] .
$$
下界只用有限图角平分线及柱极限，故不要求在发散集附近。上界由指定外腿星伸缩上界。另一方面 (1) 给
$$
  2\beta r_L(\cosh E_L-1)
     \le\beta\sum_{j\sim i}(H_{ij}-p_L)
     \le 2\beta r_L(\cosh E_L-1)+12\beta(r_L-p_L).
$$
于是得 (2) 末项以及小能量时的严格上界。这个严格余量针对 $r_L$，一般未得到 $p_L/a_L$ 的正下界。

## 一荷态的纵横谱

以 $T_X(i,j)$、$T_Y(i,j)$ 分别记实一荷态 $\Psi_X$ 下的 $X_i X_j$、$Y_iY_j$ 读数，即两插入间用 $(T/\lambda_1)^{|t_i-t_j|}$ 传递。取相同时间时用同层乘积。对较早位置 $i$ 有
$$
       T_X(i,j)-T_Y(i,j)=\frac{2}{N+2}H_{ij}.
$$
确实有限长柱以 $A_X B_X$ 插入后除以 $G/N$，与上面的同一组三种缩并给出等式。送远时两边是同一份实首向量。写
$$
     T_X^{\rm rem}(i,j)=T_X(i,j)-\frac{a_L}N e^{E_L|t_i-t_j|},
$$
这是扣去两插入间的真空投影。那么
$$
         \left(\frac{a_L}N e^{-E_L|t_i-t_j|}
                         +T_Y(i,j)-T_X^{\rm rem}(i,j)\right)_{ij}
                                   \succeq0.                       \tag{3}
$$
这是 (1) 的另一种写法。任何逐层零和的时空测试中，可同时去掉两份指数项。此处得到按正定核的比较，未断言纵横的转移谱测度逐能级比较。
