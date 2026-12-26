# 单缝流在密度一尺度上的条件中心极限

**条件推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，**假定标准柱曲率一致有界**。记全格同缝时间键在切向位移 $z$ 的真实角流二点为 $U(z)$，约定见[单缝方差 (2)](../../ward/trace.md#同缝的正性)。令
$$
       M(R)=\tfrac14\sum_{0<|z|_\infty\le R}|z|_2^2 U(z),\qquad
       Q_R(f)=\sum_{x\in\mathbb Z^2} f(x/R)I_{(0,x),(1,x)},
                 \qquad f\in C_c^\infty(\mathbb R^2;\mathbb R).
$$
有 $M(R)\asymp\log R$。以下用 $R=2^n$，$n$ 趋于无穷。

## 结论

存在一组与测试无关的自然密度一的整数 $n$，在这些尺度上，
$$
   \boxed{\quad
       M(R)^{-1/2} Q_R
              \ \Longrightarrow\ \mathcal G ,\qquad
       \mathbb E[\mathcal G(f)\mathcal G(g)]
                       =\int_{\mathbb R^2}\nabla f\cdot\nabla g .
    \quad}                                                          \tag{1}
$$
$\mathcal G$ 是中心高斯广义场。收敛指任意固定有限张测试的联合分布和所有矩。若附加
$U(z)\le C(1+|z|_\infty)^{-4}$，则可取全部 $n$；一般情形尚未去掉例外尺度或证明 $M(R)/\log R$ 有极限。

还有条件版本。置 $d_n=\lfloor\sqrt n\rfloor$、$m=2^{n-d_n}$。以边长 $m$ 的格点正方形平铺时间缝，向缝两侧各延长 $m/2$ 张完整层，得到顶点不交的立方盒。令 $\mathcal E_n$ 记录这些盒的全部内边**以外**的流。允许仅取与给定测试族支撑相交的盒，其余也读入 $\mathcal E_n$。则任意固定测试 $f$、$t\in\mathbb R$ 都有
$$
   \mathbb E\left|\mathbb E\left[
     e^{\mathrm i t Q_R(f)/\sqrt{M(R)}}\mid\mathcal E_n\right]
               -e^{-t^2\|\nabla f\|_2^2/2}\right|\longrightarrow0 .   \tag{2}
$$
因而任意有界外流记录可同时保留作检验。这里不把角自旋与整数流当作同一概率空间。

## 去掉少量尺度

零场同缝不同边的整数协方差为 $-U(z)\le0$，整行和为零。因此
$$
  V_R(f):=\operatorname{Var} Q_R(f)
    =\tfrac12\sum_z U(z)\sum_x [f((x+z)/R)-f(x/R)]^2 .               \tag{3}
$$
[单缝对数矩](../screen/gauge.md)给 $V_R(f)\le C_f\log R$。取固定非零测试，小位移差分平方和在 $|z|_\infty\le bR$ 上至少为 $c_f|z|_2^2$，因此 $M(R)\lesssim\log R$。反向由[正下密度的好壳](../../ward/trace.md#每个好壳的贡献)得到。

令 $a_j=M(2^j)-M(2^{j-1})\ge0$，$j\ge1$，$a_0=M(1)$。由立方对称，Taylor 展开与 Riemann 和比较给
$$
      |V_{2^k}(f)-M(2^k)\|\nabla f\|_2^2|
             \le C_f D_k,\qquad D_k=\sum_{j\ge0} 2^{-|k-j|}a_j .
                                                                        \tag{4}
$$
确实 $|z|_\infty\le2^k$ 时将 (3) 的内和换为
$\int(z\cdot\nabla f)^2$，误差至多 $C_f |z|_2^3/2^k$，其余位移用 $C_f 2^{2k}$。主项中两个对角方向相等，交叉项消失，得到所写系数。

有 $\sum_{k\le N}D_k\le C N$，因为 $\sum_{j\le 2N}a_j\le C N$，更远尾项按 $a_j\le C(j+1)$ 求和。记 $j_n=n-2d_n$。该整数列的每个值只重复有界次，且
$$
     \sum_{n\le N}\left[D_n+D_{j_n}
                 +\sum_{j_n<j\le n}a_j\right]\le C N^{3/2},
$$
这里及以下忽略有限个小 $n$。删去括号超过 $n^{3/4}$ 的 $n$，在每个二进段内计数即知删去的密度为零。余下尺度令 $s=2^{j_n}$，则 $s/m\to0$，$m/R\to0$，并且
$$
        V_R(f)=M(R)\|\nabla f\|_2^2+o(\log R),\qquad
        V_s(f)=M(R)\|\nabla f\|_2^2+o(\log R).                       \tag{5}
$$
若有题述 $U$ 四次上界，则 $a_j$ 一致有界，以上不删尺度。

## 从内支撑窗读自由盒中的线性权

在单个边长 $m$ 的自由零场立方盒 $B$ 中，记
$$
       v_m=\operatorname{Var}_{B,0}
               \sum_{x\text{ 在缝上}}(x_1/m) I_{(0,x),(1,x)}
$$
其中 $x_1$ 是第一个切向坐标。换坐标或平移原点不改变这个数。我们证明
$$
                          v_m\ge M(R)-o(\log R).                     \tag{6}
$$
这是使各小盒的条件方差之和逼近全方差的步骤。取固定非零 $g\in C_c^\infty(\mathbb R^2)$，将 $g((x-y)/s)$ 的中心 $y$ 在缝上连续平移。用[有限盒同缝正性](seam.md#有限盒上的对数下界)，对各对位置用
$$
    \int_{\mathbb R^2} [g((x-y)/s)-g((x'-y)/s)]^2dy
                        \le\int [(x-x')\cdot\nabla g]^2
$$
得
$$
     \int_{\mathbb R^2}\operatorname{Var}_{B,0}
              \sum_x g((x-y)/s) I_{(0,x),(1,x)}\,dy
                   \le m^2 v_m\|\nabla g\|_2^2 .                     \tag{7}
$$
上式用沿线积分和 Jensen，不需要对边缘点作离散差商估计，末步用方盒切向对称性及缝流行和为零。

取 $y$ 距边界至少 $\sqrt{sm}$，其面积为 $(1-o(1))m^2$。由[局部流表的比较 (3)](restriction.md#柱曲率有界时)，(7) 的被积函数为 $V_s(g)+o(\log R)$，实中心与整数中心的差只把 (4) 的 Riemann 和换成格距内平移，误差同阶。故 (5) 给 (6)。

## 给出外流后的全部局部误差

只需用 $O_f((R/m)^2)$ 个盒。记 $Y_B$ 为 $Q_R(f)$ 中来自盒 $B$ 的缝流。给定 $\mathcal E_n$，各盒条件独立，内部流是指定散度的无偏移流。此项先在有限盒成立，条件分布只用紧邻的有限条外边，故在全格极限亦成立。由[任意指定荷的协方差下界 (2)](domination.md#模长协方差及整值读数)，每个条件方差至少等于对应自由盒方差。写 $y_B$ 为盒中心。将 $Y_B$ 的测试换成在 $y_B$ 的一次 Taylor 多项式时，常数项在给定外流后确定。在自由盒中，一次部分的方差为
$$
                   v_m (m/R)^2 |\nabla f(y_B/R)|^2 .
$$
余项的自由方差至多为 $C_f(m/R)^4\log(2m)$。事实上把余项乘在该盒恒为一、支于二倍盒的平滑截断，除以 $(m/R)^2$ 后是尺度 $m$ 上一致有界且 Lipschitz 的表。用增边比较和[单缝上界](../screen/gauge.md)即可。对各盒的方差和取平方根作三角不等式，再用 (6) 和 Riemann 和给
$$
    A_n:=\sum_B \operatorname{Var}(Y_B\mid\mathcal E_n)
                   \ge M(R)\|\nabla f\|_2^2-o(\log R).
$$
误差是确定量。另一方面 $\mathbb E A_n\le V_R(f)$。因此
$$
   \frac{A_n}{M(R)}\longrightarrow \|\nabla f\|_2^2\text{ 于 }L^1,
       \qquad
   \frac{\mathbb E[Q_R(f)\mid\mathcal E_n]}{\sqrt{M(R)}}
                             \longrightarrow0\text{ 于 }L^2 .         \tag{8}
$$

令 $Z_B=Y_B-\mathbb E[Y_B\mid\mathcal E_n]$。在二倍盒中取一个测试 $\tilde f_B$，在原盒上等于 $f(x/R)-f(y_B/R)$，向外平滑截断。它在尺度 $m$ 上的大小和 Lipschitz 常数均为 $O_f(m/R)$。整张缝的相应读数给定外流并中心化以后，是 $Z_B$ 加上其它盒中若干个独立的中心化读数。因此其条件四阶矩至少为 $Z_B$ 的条件四阶矩。由[局部测试矩界](restriction.md#柱曲率有界时)，
$$
          \mathbb E\sum_B Z_B^4\le
               C_f(R/m)^2(m/R)^4\log^2(2m)=o(M(R)^2).
$$
于是条件三阶绝对矩之和除以 $M(R)^{3/2}$ 也在均值中趋零，用 Cauchy 和 (8) 即得。各个条件特征函数用二阶 Taylor 及三阶余项比较于同方差高斯，乘积误差至多为各误差之和。再用 (8) 得 (2)。线性组合给联合收敛，全部固定阶矩由[单缝对数矩](../screen/gauge.md)一致可积，证明 (1)。
