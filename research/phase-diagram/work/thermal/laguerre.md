# 余圈给定后求掉全部对称重数

沿用[开迹用箭图](route.md)与[有向树数](diagonal.md)，$N\ge3$，有限无自环图，边强 $\beta J_{ij}$，$J_{ij}\ge0$，各处沿 $T$ 加严格正场 $h_i$。以下得到**整个横向二点的有向 Markov 格林核表示**。它包括同点、任意正场和每一份保留图的反向核。固定余圈和点时间后，逆温度只进入独立边重数的一阶矩，给所有空间试表的相对热响应界。研究推导，待复核。

## 点时间与余圈

记 $C$ 为保留图 $H$ 的补集，即全部闭圈上的箭及其双射。只保留每条有向边上的相对标号，不再记这些箭在全部副本中的原始标号。令
$$
      c_{ij}=\#\{i\to j\text{ 在 }C\},\qquad s_i=\sum_j c_{ij}
            =\sum_j c_{ji},\qquad \Delta_{ij}=(c_{ji}-c_{ij})_+ .
$$
本页的 $s_i$ 专记闭圈入度。对每条无向边 $e=ij$ 置
$$
       u_e=\min(c_{ij},c_{ji}),\qquad v_e=|c_{ij}-c_{ji}|,
         \qquad m_e=u_e+v_e .
$$
设 $b_i$ 是场边副本数，$k_e$ 是普通边总副本数。保留图的箭数必有形式
$$
         a_{ij}=\Delta_{ij}+l_e,\qquad l_e=k_e-m_e\ge0,
         \qquad d_i=b_i+\sum_j a_{ij}.
$$
$\Delta$ 本身入出平衡。记 $S=\{i:d_i>0\}$。在给定图后各点独立取
$$
     t_i\sim\operatorname{Beta}(d_i,s_i+2)\quad(i\in S),\qquad
           t_i=0\quad(i\notin S),\qquad \tau_i=r_i t_i .
$$
这里 $r_i$ 是固定三轴外坐标 $z_i$ 后的半径。$t_i$ 正是[两空位的点时间](return.md)中所有开迹占的份额之和。

定义记录 $\omega=(z,C,S,t)$。下面各量是该记录的函数，
$$
 \begin{aligned}
     \lambda_e&=2\beta J_{ij}\tau_i\tau_j,\qquad b_i^*=2h_i\tau_i,\\
     F_e(x)&=\sum_{l\ge0}\frac{(l+m_e)!}{(l+v_e)!}\frac{x^l}{l!}
                    =u_e!\,e^x L_{u_e}^{(v_e)}(-x),\\
     l_e^*&=\lambda_e F_e'(\lambda_e)/F_e(\lambda_e),\qquad
                      a_{ij}^*=\Delta_{ij}+l_e^*,\\
     L^*_{ij}&=-a_{ij}^*\quad(i\ne j),\qquad
                     L^*_{ii}=b_i^*+\sum_j a_{ij}^*,\qquad
                        G^*=(L^*)^{-1}.
 \end{aligned}                                                       \tag{1}
$$
$L_u^{(v)}$ 为广义 Laguerre 多项式。星号表示下文**去掉树数后**的重数均值和代入这些均值得到的矩阵，不是矩阵伴随，也不是完整条件律的重数均值。矩阵只在 $S$ 上计算，逆在其它点补零。$S=\varnothing$ 时行列式为一。

## 结论

以 $M_i$ 表示原图 $T_i$ 的均值，$K_{ij}=\mu(Y_iY_j)$，$Y$ 是内三轴横向分量。则
$$
 \boxed{\qquad
       M_i=\mathbb E\tau_i,\qquad
       K_{ij}=2\mathbb E[\tau_i G^*_{ij}\tau_j]\qquad(i,j\text{ 任意}).
        \qquad}                                                      \tag{2}
$$
特别地，$h_j K_{ij}/M_i$ 是记录按 $\tau_i/M_i$ 改权后，下列游走的停点分布。从 $i$ 出发，在 $x$ 选择所有出边权 $a^*_{xy}$ 和停点权 $b^*_x$，每步按权的比例重新抽样。相应的一个变温量为
$$
         D_\omega(f)=
           2 f^{\mathsf T}B^* f
             -2 f^{\mathsf T}B^*G^*B^*f,\qquad
                         B^*=\operatorname{diag}(b^*) ,
$$
其中 $f$ 为任意实点表。它非负且满足
$$
 \boxed{\qquad
       \mathbb E D_\omega(f)=
                  2\sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2,\qquad
       \left|\partial_{\log\beta}D_\omega(f)\right|_{\omega\text{ 固定}}
                 \le D_\omega(f).
        \qquad}                                                      \tag{3}
$$
还有 $\sum_{i\in S}|\partial_{\log t_i}D_\omega(f)|\le2D_\omega(f)$，此时其它量按 (1) 同步改变。允许 $\Delta$ 的反对称部分很大。不能把 (3) 的第二个不等式移到全期望外，见末节。

## 给定记录之后的测度

可从[自旋量图](spinor.md#两种颜色和一枚箭的记号)直接求和。给定 $C$ 后每条普通边选择闭圈箭的原始标号有 $\binom{k_e}{c_{ij}}\binom{k_e}{c_{ji}}$ 种，乘边权后为
$$
  \frac{(2\beta J_{ij}r_i r_j)^{m_e+l_e}}{c_{ij}!c_{ji}!}
                       \frac{(l_e+m_e)!}{(l_e+v_e)!\,l_e!}.
$$
给保留箭作全部无内部闭圈的双射，乘上点分母后留下 $\det L$，在 $i\in S$ 还有
$$
       \frac{(d_i-1)!}{(d_i+s_i+1)!}
        =\int_0^1 t_i^{d_i-1}
                  \frac{(1-t_i)^{s_i+1}}{(s_i+1)!}\,dt_i.
$$
$i\notin S$ 时点因子为 $1/(s_i+1)!$。将 $t_i^{d_i}$ 分给各出箭，得下列生成法。

* 暂不乘行列式，各 $l_e$ 独立，概率生成函数为 $F_e(\lambda_e x)/F_e(\lambda_e)$，各 $b_i$ 为独立均值 $b_i^*$ 的 Poisson 数，两组也独立。
* 把这份概率乘 $\det L$ 再归一化，其中 $L$ 在 $S$ 上由 $a,b$ 给出。$S$ 外的 $d_i$ 必为零，$S$ 内若出现 $d_i=0$ 行列式便为零。更一般地，树数保证每个保留点可到达场点。
* 行列式对每个 $b_i$ 和每个 $l_e$ 分别至多一次，因这两类变量给的是秩一矩阵。所以归一常数恰为 $\det L^*$，任何不混用同一重数的多重仿射式也可按独立测度取均值。

具体地，记录本身的未归一密度为
$$
 \begin{aligned}
 &d\sigma(z)
   \exp\left[\sum_{e=ij}\beta J_{ij}(z_i\cdot z_j-r_i r_j)
                                      -\sum_i h_i r_i\right] 2^{\#C}\\
 &\quad{}\times
     \prod_{e=ij}
       \frac{(2\beta J_{ij}r_i r_j)^{m_e} F_e(\lambda_e)}
                   {c_{ij}!c_{ji}!}
     \prod_i\frac1{(s_i+1)!}\\
 &\quad{}\times
     \prod_{i\in S} t_i^{\sum_j\Delta_{ij}-1}(1-t_i)^{s_i+1}
                             e^{b_i^*}\,dt_i\ \det L^* .
 \end{aligned}                                                       \tag{4}
$$
$\sigma$ 取原球面先验的投影，$\#C$ 计有向闭圈数。对 $S$ 求和时要求包含 $\sum_j\Delta_{ij}>0$ 的点。$z$ 在原模型下取样，所以边和场的指数补偿均须保留。

## 取回真正的核

$\mathbb E \tau_i=M_i$ 是按开迹颜色固定正、闭圈颜色均值为零及两空位对称计算单点均值。对 $i\ne j$，在给定图的[场端点公式 (1)](route.md#条件图与结论)右侧乘入行列式，得 $b_i b_j\operatorname{adj}(L)_{ij}$。这里的余子式不读 $b_i,b_j$，对所有 $l_e$ 也分别至多一次。若 $L$ 奇异，该式仍为零，因为无场分量是独立的对角块，且其上 $b$ 全零。故给定 $\omega$ 真正的条件期望为
$$
           \mathbb E[R_{ij}\mid\omega]=b_i^*b_j^* G^*_{ij}.
$$
该式对角元不必成立。原场端点均值在 $i\ne j$ 时为 $2h_i h_j K_{ij}$，证明 (2) 在非对角元成立。最后对 (2) 右侧按 $h_j$ 求和，利用 $G^* b^*=\mathbf1$ 得 $\mathbb E\tau_i=M_i$，与原图 Ward 恒等式相同，所以对角元也成立。

## 固定记录的微分

(1) 中的多项式等式用
$$
             L_u^{(v)}(-x)=
                  \sum_{j=0}^u\binom{u+v}{u-j}x^j/j!
$$
及 Vandermonde 卷积即得。其未取负号的自变量下有 $u$ 个严格正的根。可直接用 Rodrigues 式
$$
 L_u^{(v)}(y)=\frac{y^{-v}e^y}{u!}
                    \left(\frac d{dy}\right)^u(e^{-y}y^{u+v})
$$
在 $y>0$ 上按权 $y^v e^{-y}$ 对小于 $u$ 次的多项式积分。分部得零，故变号点至少 $u$ 个。根记为 $\xi_j$。于是
$$
       l_e^*=\lambda_e+\sum_j\frac{\lambda_e}{\xi_j+\lambda_e},
       \qquad 0\le\partial_{\log\lambda_e} l_e^*\le l_e^* .          \tag{5}
$$
零参数按连续性读。

记 $u=G^*B^*f,\ v=(G^*)^{\mathsf T}B^* f$，即两种方向的调和函数。按平衡性有
$$
       D_\omega(f)
          =\sum_{ij}a_{ij}^*(u_i-u_j)^2+
                           2\sum_i b_i^*(f_i-u_i)^2 ,
$$
同样可将 $u$ 换成 $v$。直接微分得
$$
    \tfrac12\,dD_\omega(f)
        =\sum_{e=ij}(u_i-u_j)(v_i-v_j)\,d l_e^*
                     +\sum_i(f_i-u_i)(f_i-v_i)\,d b_i^* .
$$
若每项满足 $|dl_e^*|\le C l_e^*$、$|db_i^*|\le C b_i^*$，由 Cauchy 及上面两份相同的能量，便有 $|dD_\omega|\le C D_\omega$。固定 $\omega$ 改 $\log\beta$ 取 $C=1$，而任意 $|d\log t_i|\le1$ 可取 $C=2$。按 (2) 求平均即得 (3)。

## 真实变温

以 $S_\omega$ 表示 (4) 关于 $\log\beta$ 的对数导数，省略只依赖参数的常数。对 $D_\omega(f)$ 期望严格正的任意 $f$，
$$
       \left|\partial_{\log\beta}\log\mathbb E D_\omega(f)
          -\frac{\operatorname{Cov}(D_\omega(f),S_\omega)}
                       {\mathbb E D_\omega(f)}\right|\le1.
$$
可直接回到未求和的正密度，分数的条件期望就是 (4) 的分数，指数矩保证固定有限图的可积性。特别是用齐次场、逐步趋零的时间频率测正场刚度时，所有可能无界的相对变温都必须由记录分布的移动承担。这里并未对记录分布本身证明随机序。
