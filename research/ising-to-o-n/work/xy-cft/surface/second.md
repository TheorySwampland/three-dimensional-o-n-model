# 从实重叠中提取跨副本的无迹二阶导数

**条件引理，研究推导待复核。** 沿用[任意多枚实重叠 (1)](overlap.md)，反设有第一次荷线性等号，端态 $P,M,T$ 的能量为 $m-d,m,m+d$，$d>0$。记
$$
 \begin{aligned}
   D(z,w)&=Z(z)\bar Z'(w)+Z'(z)\bar Z(w),\qquad
           Q(x)=D(x,x)/2 ,\\
   A_i(x)&=\partial_{z_i}D(z,w)|_{z=w=x},\\
   R_H(x)&=\sum_{i,j} H_{ij}
               (\partial_{z_i}-\partial_{w_i})
               (\partial_{z_j}-\partial_{w_j})D(z,w)|_{z=w=x}
 \end{aligned}
$$
其中 $H$ 为任意实对称无迹矩阵。则对互异非零点 $x,u$，
$$
        \boxed{\qquad
           \mathcal N(R_H(x)Q(u))=0,\qquad
           \mathcal N(A_i(x)R_H(u))=0 .
               \qquad}                                             \tag{1}
$$
此处 $A_i$ 与 $\tfrac12(\partial_{z_i}-\partial_{w_i})D$ 在 (1) 中等价，因为两导数之和是 $2\partial_i Q$。这里的手段是让一对实重叠先产生单层中性标量，再由它提取一份单层磁腿的无迹二阶平移。即使普通磁场中没有可见的守恒流，所用二阶平移的系数仍严格非零。

## 必有一个低于两倍二荷的中性标量

记 $y=L_2$，有 $1<q=2h<y\le3/2$。下证存在
$$
         \lambda\in[y,2y),\qquad
         E\text{ 为能量 }\lambda\text{ 的中性偶标量初级态},\qquad
                 \langle E\, Z\bar Z\rangle\not\equiv0 .            \tag{2}
$$

为证 (2)，在零和无穷远两端写
$$
 \begin{gathered}
     F_j(z,w)=\langle j; Z(z)\bar Z(w);j\rangle\quad (j=P,M,T),\qquad
     H_+(z,w)=\langle P; Z(z)Z(w);T\rangle,\\
     f_j=F_j/G,\qquad u_0=(f_P+f_T)/2,\quad v=(f_P-f_T)/2,\qquad
     a=\frac{H_+(z,w)}{\sqrt2\,G(z,w)(|z||w|)^d},\qquad
                   \tau=\log(|z|/|w|).
 \end{gathered}
$$
$f^-$ 表交换 $z,w$。由[取等的一阶形式 (2)–(3)](curvature.md#取等时的一阶形式)有
$$
 \begin{aligned}
 \mathcal W(f_M)-\mathcal W(u_0)+\mathcal W(v)
       &=d\,\mathrm d(a^2)\wedge\mathrm d\tau ,\\
             \mathcal W(f)&=\mathrm d f^-\wedge\mathrm d f
                           =2\,\mathrm d f_{\rm e}\wedge\mathrm d f_{\rm o}.
 \end{aligned}                                                       \tag{3}
$$
下标为交换的偶、奇部。该式只用 $\mathcal N(D(z,w)Q(u))$ 及其第一变量导数在 $z=w$ 为零，这两项都由[重叠结论](overlap.md)给出。具体地，先固定普通腿对中的第二点为单位向量，以第一点为变量，再利用共同伸缩和旋转不变性，把二形式拉回任一短边坐标。

令 $z=e+\rho n,\ w=e-\rho n$，$e,n$ 为单位向量，$c=e\cdot n$。在 $c=0$ 邻域用 $(\log\rho,c)$ 为坐标。按[同号最低层严格正融合](positive.md)在两普通腿及其对端各用一次，
$$
               a=\rho^y(a_*+o(1)),\qquad a_*>0 .
$$
对 $\partial_{\log\rho}$ 亦可逐项求导。这是对称同号短边传播到二荷底层，矩阵元含 $P,\Omega_2,\bar T$ 的三点系数，两个端点在外球的向量有界。参看[短边的角展开](curvature.md#对称短边与有界外向量)。

若 (2) 失败，每个 $f_j$ 的偶部为 $1+O(\rho^{2y})$，奇部为 $O(\rho^2)$，一次径、角导数也保留相应的非常数上界。事实上[中性非真空谱底](../endpoint/parity.md#中性底界)至少为 $y$。偶部自旋二以上的能量至少三，奇部自旋一以上的能量至少二。偶部的非真空标量若低于三必为初级，因为来自标量的后裔至少加二，来自自旋一的至少加一，见[截能生成元](../stress/radial.md#截能生成元)。该偶部也是内部反射偶，故所设情形不可能在 $(0,2y)$ 有贡献。

这样 (3) 左边为 $O(\rho^{2y+2})$。右边在 $c=0$ 时 $\partial_c\tau=2\rho/(1+\rho^2)$，$\partial_{\log\rho}\tau=0$，故系数为
$(4d y a_*^2+o(1))\rho^{2y+1}$，矛盾。由此得到 (2)。

## 第一对重叠只取标量

取满足 (2) 的最小 $\lambda$，并把短边在该层的标量投影归一化为 $E$。有界带有限维保证存在最小值。$E$ 可取自共轭且对内部反射为偶，三点系数记为 $a_E\ne0$。记 $S(x)=E(x)\otimes1+1\otimes E(x)$。

给定以 $x$ 为心的小球，在其中对单位向量 $n$ 取概率球平均，有
$$
 (2r)^{-\lambda}\left[
    (2r)^{2q}\int Q(x+r n)Q(x-r n)\,d\omega(n)
                                   -\tfrac12\right]
                       \ \longrightarrow\ c_E S(x),\qquad c_E\ne0 .
                                                                    \tag{4}
$$
这是径向向量的范数极限。在 $4Q Q$ 的四项中，两项的每一层各是同号对，最低总能量 $2y$。另两项每层各是反号对。两层同时不取真空时，最低总能量也至少为 $2y$。只一层不取真空时，球平均只保留反号对的标量，两个相反次序给同一个实系数。两层均取真空的常数合计为 $1/2$，于是得到 (4)。

因而对任意一份 $B=Q(z)$ 或 $B=A_i(z)$，和与 $x,z$ 互离的任意实重叠点列 $\Phi$，
$$
                      \mathcal N\big(B\,S(x)\Phi\big)=0 .            \tag{5}
$$
确实把 (4) 代入，每一个未取极限的读数都由[任意重叠的消失 (1)](overlap.md)给出零。极限可在外面固定的端态和其它腿下取。外侧所有分离插入组成有界径向向量，$A_i$ 的位置导数也允许，因为它在每个副本上只是一枚普通腿或其导数。

## 再碰一次只取自旋二

对单层有径向强极限
$$
    r^{\lambda-2}\int (H:nn^t)\,E(x+r n)Z(x)\,d\omega(n)
                          \longrightarrow c'_E\, H:\nabla^2 Z(x),
              \qquad c'_E\ne0 .                                    \tag{6}
$$
说明这一步如何排除重合的能量。对位置 $x=0$，球谐投影只含荷一自旋二。其初级能量至少三，若来自自旋一初级，能量仍至少三。两者都超过 $h+2$。而自旋零初级需至少升两阶，至多 $h+2$ 时只可能是能量恰为 $h$ 的 $Z$。这一层只有 $Z$ 的无迹二阶平移，乘上所写因子后正是 $r^{D-h-2}$ 的谱极限。初始向量可先在某个固定小半径给出，含一枚 $E$ 和一枚普通腿，按[两端配对](../stress/radial.md#两个任意径向态的分离配对)有界。

对一枚外腿 $\bar Z(w)$ 验证系数。左边积分前的三点为
$$
             a_E r^{-\lambda}|w|^{-q}
                  \left(1-\frac{2r n\cdot w}{|w|^2}
                                 +\frac{r^2}{|w|^2}\right)^{-\lambda/2}.
$$
二次角项的球平均给
$c'_E=a_E\lambda(\lambda+2)/(15 q(q+2))$，
因为 $H:\nabla^2 |w|^{-q}=q(q+2)(H:ww^t)|w|^{-q-4}$。对 $\bar Z$ 是同一系数。

在 (5) 把 $S(x+r n)$ 与 $\Phi$ 中的一枚 $Q(x)$ 一起按 (6) 取极限。每一层轮流给导数，另层保留一枚磁腿，所得插入为
$$
          \frac{c'_E}{2}\,H:(\nabla_z^2+\nabla_w^2)
                                             D(z,w)|_{z=w=x}.
$$
这里 $\nabla_z^2$ 表 Hessian。所有其它插入固定，故只需 (6) 在小球中的强收敛。另一方面对原[重叠的消失](overlap.md)直接取普通位置的无迹二阶导，给出插入
$$
            H:(\nabla_z+\nabla_w)^{\otimes2} D(z,w)|_{z=w=x}
$$
时的同一零值。前者去掉系数后乘二，再减后者，得 $R_H$。对 $B$ 用上述两种选择，证得 (1)。
