# 两个独立端窗的同号亏损与改键响应

研究推导，待复核。有限零场铁磁单位球面图，任意 $N\ge2$。允许不齐强度和退化的点窗。以 $w,u$ 表示两张非负实表，$f$ 表示**任意实表**。写 $s_w=\sum w_i s_i$，$z_w=X_w+\mathrm iY_w$，$X,Y$ 是两个正交坐标。记
$$
 \begin{gathered}
 G_{wu}=\langle z_w\bar z_u\rangle=\frac2N\langle s_w\cdot s_u\rangle,
   \quad g=G_{wu},\quad m_w=\langle |s_w|^2\rangle,\qquad
 C=\operatorname{Cov}(|s_w|^2,|s_u|^2),\\
 D(f)=2G_{wf}G_{uf}-\langle z_w z_u\bar z_f^2\rangle,\qquad
 B_w(f)=g G_{wf}-\operatorname{Cov}(|s_w|^2,z_u\bar z_f).
 \end{gathered}
$$
$B_u$ 由互换 $w,u$ 定义。所有这些量均实。

## 结论

有
$$
 \boxed{\quad
         \begin{pmatrix}
            2 g m_w&g^2-C&B_w(f)\\
            g^2-C&2g m_u&B_u(f)\\
            B_w(f)&B_u(f)&D(f)
         \end{pmatrix}\succeq0 .
      \quad}                                                       \tag{1}
$$
特别 $D$ 关于 $f$ 是半正定二次型。若 $w=u$，其非负性也可从[同端活动比较](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md)得到。这里保留两个不同窗口及与平方模的交叉项。由 (1)，
$$
         |B_w(f)|^2\le 2g m_w D(f),\qquad
         |C-g^2|\le 2g\sqrt{m_w m_u}.                               \tag{2}
$$
令 $w$ 是一个单位点窗 $x$，则 $B_w=g G_{xf}$，故 $D(f)\ge g G_{xf}^2/2$。若另一端也是单位点窗 $y$，还有
$$
       \boxed{\qquad
         D(f)\ge\frac{g}{2(1-g^2/4)}
              [G_{xf}^2+G_{yf}^2-gG_{xf}G_{yf}] .
       \qquad}                                                      \tag{3}
$$
因为 $0\le g\le 2/N\le1$，只须在 $g>0$ 时用左上二阶块的逆，$g=0$ 直接由 (1) 成立。两窗可以重叠，允许 $x=y$。各结论在固定有限窗下经局部极限保留。

## 另加两个二次因子

引入实变量 $a,b,r,t$，考虑下列真实自旋的读数
$$
 \begin{split}
 P(a,b,r,t,f)=\big\langle e^{\bar z_f}
   (a+z_w+r|s_w|^2+ar\bar z_w)
   (b+z_u+t|s_u|^2+bt\bar z_u)\big\rangle .
 \end{split}                                                       \tag{4}
$$
由前两轴转动，只有总荷为零的一项能留下，$P$ 是实齐次二次式。关键是 $P$ 在全部变量（包括 $f$ 的各坐标）都取开上半平面时无零。

具体构造使用[单槽齐次化](chart.md#每点的锥)。在原图高斯积分中保留完整球面，另加两处各一槽，只用未除常数的二次因子。新处与旧点 $i$ 的高斯协方差分别取 $w_i/2,u_i/2$，两个新处间协方差为零，两个新点的对角元各取 $\epsilon>0$。每一对新旧点用独立非负列实现，把新点一端的对角贡献分摊为充分小的正数，旧点一端可任意大。旧点之间仍按原边给协方差 $J_{ij}/4$，增加的旧点对角只给放回单位自旋后的公共常数。新槽中的常数 $v$ 最后送到零。

在旧点只开 $p_i=f_i,\ q_i=0$，新点给 $(p,q)=(a,1/r),(b,1/t)$ 并乘 $rt$。因为 $\Im(1/r),\Im(1/t)<0$，两个新点在两荷开管中。旧点先取 $\Im q_i<0$ 再送至零。由[锥管的高斯积分](vacancy.md#多一根辅助轴)，先在有限乘积上施用，再取旧点的完整球面极限，得到无零或恒零。也可以对旧点的反演变量同时取趋正无穷的实边界值，去掉这些点的乘数。

放回旧自旋后，旧点权为 $e^{\bar z_f}$ 乘原作用。作高斯指数移位，两个新高斯向量独立，均值恰为 $s_w,s_u$，单轴方差 $\epsilon$。所以两因子平均后恰为 (4) 中的两括号，分别多出 $r(v+N\epsilon)$ 与 $t(v+N\epsilon)$。取极限便得到 (4)。整个过程中积分在复紧集上一致收敛，先对固定对角元用高斯乘线性指数支配，放回旧自旋后再取 $\epsilon\downarrow0$。每次得到的函数都非恒零，最终 $ab$ 系数为一。在取极限前也可在实正两荷处用非负系数排除恒零。

## 消去两列

将 (4) 按荷数展开，得到
$$
 \begin{aligned}
 P={}&(a+r m_w)(b+t m_u)+rt C+g(ar+bt)\\
     &+aG_{uf}+bG_{wf}
       +r\langle |s_w|^2 z_u\bar z_f\rangle
       +t\langle |s_u|^2 z_w\bar z_f\rangle
       +\tfrac12\langle z_w z_u\bar z_f^2\rangle .
 \end{aligned}
$$
于是
$$
 \begin{aligned}
 P={}&(a+r m_w+t g+G_{wf})(b+t m_u+r g+G_{uf})\\
     &-\left[g m_w r^2+g m_u t^2+(g^2-C)rt
                    +rB_w(f)+tB_u(f)+\tfrac12 D(f)\right].
 \end{aligned}                                                     \tag{5}
$$
实稳定的齐次二次式在全正方向为正时，至多有一个正特征值。确实在与该方向关于二次式正交的超平面上若存在正值，就会沿该正方向出现非实根。这里全正方向可取 $a,b$ 充分大，或用 (4) 中各系数的配对展开。第一行两个括号可以独立换作新坐标，其乘积已占一个正特征值。故方括号对每个 $r,t,f$ 非负，把 $f$ 再乘任意实数即得 (1)。

## 一条真实边

取 $w=e_i+e_j$，$i\ne j$。此处 $e_i$ 为格点指标向量。将无向边 $ij$ 的标量强度作为独立变量，包括在零处取右导数。则
$$
       \boxed{\quad
         |2\partial_{J_{ij}} G_{uf}-G_{wu}G_{wf}|
                       \le \sqrt{2G_{wu}m_w D(f)} .
             \quad}                                                \tag{6}
$$
因为 $|s_w|^2=2+2s_i\cdot s_j$。若 $f$ 也非负，则 $0\le D(f)\le2G_{wf}G_{uf}$，上界用配对展开。特别
$$
     |\partial_{J_{ij}}G_{uf}|
        \le \tfrac12 G_{wu}G_{wf}+
          2G_{wu}\sqrt{G_{wf}G_{uf}},
$$
并可互换 $u,f$。在 (6) 中还可用 (1) 的另一个交叉项同时扣费。这不是把点积协方差当作同号荷四点。即便 (1) 成立，$B_w(f)$ 的符号以及 (6) 左边在去掉绝对值后的方向仍须另证。
