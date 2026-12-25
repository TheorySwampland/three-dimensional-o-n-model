# 平行标架中的条件铁磁图与一阶外场

**研究推导，待复核。** 在三维最近邻零场单位球面、偶周期磁化率端点 $\beta_*$，固定有限整数 $N\ge3$，先送偶周期热力学体积，再送格距。使用[磁二点在红外单位下消失](../summable/vanish.md)的 $Rg_R\to0$。以下总变差比较不另假设 W。[一根变轴恢复](../arrival/frame.md)给出了应用该比较的条件。

## 任意有界窗内的无迹边

取格边表 $T_{ij}$，每条无向边只取一个方向，非零项均在 $R$ 倍固定紧盒内。若
$$
                  T_{ij}=T_{ij}^{\mathsf T},\qquad
                   \operatorname{tr}T_{ij}=0,\qquad
                   \|T_{ij}\|\le C/R^2 ,
$$
则原图中对所有固定 $p<\infty$，
$$
        A_R=\sum_{i\sim j}s_i^{\mathsf T}T_{ij}s_j,\qquad
                     e^{A_R}\longrightarrow 1\quad\text{于 }L^p .   \tag{1}
$$
此外可加上范数至多 $C/R^3$ 的反对称边及至多 $C/R^4$ 的任意边。

为证 (1)，先给出任意有限图上的同平面复矩估计。固定两正交轴并记 $z=s^1+\mathrm i s^2$，置 $G_{ij}=\mathbb E z_i\bar z_j$。对各有 $m$ 个标号的表 $a,b$，允许重合，
$$
       0\le\mathbb E\prod_{l=1}^m z_{a_l}\bar z_{b_l}
                         \le e^m\operatorname{per}(G_{a_l b_k}).
$$
确实，固定 $w_l>0$，令 $H=\sum_l w_l z_{a_l}$。[同号 Rayleigh](../tensor/field.md#有限图的单边式)对 $e^H$ 上的负腿逐根给出
$$
      \mathbb E \left[e^H\prod_k\bar z_{b_k}\right]
                                     \le\prod_k\sum_l w_lG_{a_l b_k}.
$$
左边按总荷为次数 $m$ 的齐次多项式，系数非负，$\prod_l w_l$ 的系数即所求矩。除以该单项式再对右边取下确界，按[稳定多项式容量估计](../frequency/permanent.md#消去辅助权)，至多为永久式的 $m^m/m!$ 倍。

先证 $A_R=\operatorname{Re}\sum_{i\sim j} c_{ij}z_i z_j$，$|c_{ij}|\le C/R^2$ 的情形。对 $2k$ 次矩逐项使用上式。以 $\xi$ 表协方差 $G$ 的圆复高斯向量，$D$ 为两向各放 $|c_{ij}|/2$ 的实对称阵，则
$$
              \mathbb E A_R^{2k}
                   \le e^{2k}\mathbb E(\operatorname{Re}
                                      \xi^{\mathsf T}D\xi)^{2k}.
$$
事实上每项都恰有 $k$ 枚正边与 $k$ 枚负边。$G$ 只取包含全部这些边的固定倍数格盒。用二点沿坐标面反射给出的 $G_{ij}\le g_{|i-j|_\infty}$，有
$$
  \|G^{1/2}DG^{1/2}\|_{\rm HS}^2
        \le \|D\|_{\rm op}^2\operatorname{tr}(G^2)
        \lesssim R^{-1}\left(1+\sum_{r=1}^{C'R} r^2 g_r^2\right)
                  \longrightarrow0 .
$$
这里先取热力学极限，各 $R$ 的阵均有固定有限维数。若 $\lambda_l$ 是 $G^{1/2}DG^{1/2}$ 的特征值，则高斯实部二次式的指数矩为 $\prod_l(1-t^2\lambda_l^2)^{-1/2}$，对任意固定实 $t$ 终于有限且趋一。用偶次幂级数即知 $\mathbb E\cosh(t A_R)\to1$，控制二阶并给所需一致可积性。任意无迹实对称表均可按固定有限个平面的 $z_i z_j$ 实部、虚部展开，用 Hölder 即得 (1)。

反对称余项绝对值有常数上界，其二阶矩趋零。事实上每一项都是两种不同实色的乘积，两个互离边的此种乘积的相关只有色对相同时才可能非零，且绝对值至多 $C g_{d-2}^2$，其中 $d\ge3$ 为边间最大范数距离。按正配对和[四标签切开](../../continuity/cut.md)即可。距离小于三的项直接用有界性。$R^{-4}$ 余项的绝对和趋零。

## 由一条曲线规定观测和外场

取光滑实函数 $t$，在一座紧盒外恒为零。给定任意光滑曲线 $a(u)\in\mathbb R^{N-1}$，只需定义在包含 $t$ 值域的区间上。取正交阵列 $F=(n,E)$ 解
$$
          F'=F\Omega,\qquad
           \Omega=\begin{pmatrix}0&-a^{\mathsf T}\\a&0\end{pmatrix},
               \qquad F(0)=I .
$$
此即 $n'=Ea$，$E'=-na^{\mathsf T}$。置 $t_i=t(i/R)$，$a_i=a(t_i)$，把真实自旋写成
$$
               s_i=F(t_i)\binom{y_i}{x_i},\qquad
                    y_i\in\mathbb R,\quad x_i\in\mathbb R^{N-1}.
$$
在同一份局部球面测度上，以下作用给出的 Gibbs 律与原律在这些坐标中相差趋零的总变差，
$$
 \boxed{\quad
    \sum_{i\sim j} J_{ij}\left[
       x_i\cdot x_j+
          \left(1-\frac{|a_i|^2+|a_j|^2}{2}(t_j-t_i)^2\right)y_i y_j
                         \right]
      +\sum_i (a_i\cdot x_i)\, H_i(y),\qquad
           H_i(y)=\sum_{j\sim i}J_{ij}(t_j-t_i)y_j .
         \quad}                                                       \tag{2}
$$
边和仍只数一次。以原律为基准，密度之比在任意固定有限 $L^p$ 中趋一，两个配分之比也趋一。特别，给定全图 $y$ 的条件律可在平均总变差下换成半径 $\sqrt{1-y_i^2}$ 的各向同性 $O(N-1)$ 铁磁图，带外场 $a_i H_i(y)$，模至多 $C/R$。条件律的差可按原来的 $y$ 边缘平均，因为该平均至多为全律总变差的两倍。

核对这份替换。在 $ij$ 的中点参数 $u=(t_i+t_j)/2$ 令 $d=t_j-t_i$。原边阵为
$$
       F(t_i)^{\mathsf T}F(t_j)
           =I+d\Omega(u)+\tfrac12 d^2\Omega(u)^2+O(d^3).
$$
新边阵为
$$
   \begin{pmatrix}
      1-d^2(|a_i|^2+|a_j|^2)/2&-d a_j^{\mathsf T}\\
                   d a_i&I
   \end{pmatrix}.
$$
新减旧的一次项为零，二次项为
$$
          \frac{d^2}{2}
             \begin{pmatrix}
                 -|a|^2&-(a')^{\mathsf T}\\
                    -a'&a a^{\mathsf T}
             \end{pmatrix}_{\!u},
$$
无迹对称。改回固定环境坐标时左乘 $F(t_i)$，右乘 $F(t_j)^{\mathsf T}$，二次项仍是无迹对称项。交换 $d$ 的符号只转置整份差，故三次项反对称，余项 $O(d^4)$。代入 (1) 完成证明。若 $t_i$ 在相邻点只满足 $|t_i-t_j|\le C/R$ 且在格盒外恒为零，同一证明仍成立，不用对空间位置求二阶导数。

## 一个共同边缘上的比较问题

假设 W 和可积二荷牛顿平台。在 $t$ 等于第一坐标的开盒内，若曲线满足
$$
          \operatorname{span}\{a,a',\ldots,a^{(N-2)}\}
                                           =\mathbb R^{N-1}
$$
逐参数成立，则 (2) 的条件图中，$x$ 所有分量在任意光滑紧支磁窗上的条件方差的期望都趋零。事实上 $n,n',\ldots,n^{(N-1)}$ 张满 $\mathbb R^N$，按[一根变轴恢复](../arrival/frame.md)即得原律下恢复。再用 (1) 和磁窗固定阶矩界转到新律。可先以固定有界预测器截断，误差由原律和新律的磁窗四阶矩一致控制。

另一方面，若 $a$ 取同样的长度但恒定方向，则任一垂直该方向的实磁窗在给定 $y$ 后均值为零，条件方差的期望收敛到原来的磁高斯方差。此时相应的 $E$ 标架向量恒定。两个选择的 (2) 中，$x$ 耦合、$y$ 耦合及标量场 $H(y)$ 完全相同，改变的只有每点外场方向。两份全配分之比趋一。这里尚未证明两个 $y$ 边缘互相连续，也没有从配分比较得到条件磁方差的下界。
