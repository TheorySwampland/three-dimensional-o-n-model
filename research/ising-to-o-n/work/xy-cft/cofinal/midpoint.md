# 两个实际矩阵态之间的熵差与中点一阶式

**研究推导，待复核。** 本页是模型无关的有限维不等式。用于比较[不同磁聚点的局部矩阵试验](experiment.md)。允许输出阶数任意增长及联合态有核。不把两场在整个连续区域内的记录当作相互绝对连续的两份概率。

## 不需最小本征值的二次余项

给同一矩阵代数上的两个密度矩阵 $\rho,\sigma$，记
$$
       m=\tfrac12(\sigma+\rho),\qquad d=\tfrac12(\sigma-\rho),\qquad
       \mathcal J_m(d)=\sum_{i,j}\frac{|d_{ij}|^2}{m_i+m_j}.
$$
$m_i$ 是 $m$ 的本征值，在其支撑上求和。由 $-m\le d\le m$，该支撑外无矩阵元。用自然对数，Bures 距离记为
$$
       d_{\rm B}(\rho,\sigma)^2=2-2\operatorname{Tr}
                                  |\sqrt\rho\sqrt\sigma| .
$$
存在数值常数 $C$，使
$$
 \boxed{\begin{aligned}
   \big|S(\sigma)-S(\rho)+\operatorname{Tr}[(\sigma-\rho)\log m]\big|
      &=|D(\sigma\Vert m)-D(\rho\Vert m)|\\
      &\le C\mathcal J_m(d)\le C d_{\rm B}(\rho,\sigma)^2 .
 \end{aligned}}                                                      \tag{1}
$$
这里 $\mathcal J_m$ 是对称对数导数 Fisher 型的常数倍。若分开上盖两个相对熵会遇到近纯态下的对数损失。以下直接利用差中的奇次相消。

最后一项先证。取两份单位纯化 $\varphi,\psi$，分别给 $\sigma,\rho$，使 $\|\varphi-\psi\|=d_{\rm B}$。取平方根的矩阵向量，再在辅助槽按极分解选酉即可。对任一矩阵 $A$，
$$
  2|\operatorname{Tr}(dA)|
    \le d_{\rm B}\big(\|A\varphi\|+\|A^*\psi\|\big)
    \le 2d_{\rm B}\,[\operatorname{Tr}m(A^*A+AA^*)]^{1/2}.
$$
在 $m$ 的本征基上取加权对偶即得结论。对任一边缘或保迹完全正处理后的状态对，仍可用原距离上盖，因这两份纯化在共同等距及遗忘若干槽后仍可作纯化。

## 迹的奇次部分

在 $m$ 的支撑上对 $t>0$ 记
$$
            T_t=(m+t)^{-1/2}d(m+t)^{-1/2}.
$$
这是自伴严格收缩。对 $|u|<1$，相对熵 $D(m+ud\Vert m)$ 在零的一阶项为零，二阶导数为
$$
          \int_0^\infty
                 \operatorname{Tr}\frac{T_t^2}{(1+uT_t)^2}\,dt .
$$
确实 $\partial_u\operatorname{Tr}(m+ud)\log(m+ud)=
\operatorname{Tr}d\log(m+ud)$，再用对数的预解积分。取迹时把 $(m+t)^{1/2}$ 相消即可。两方向分别积分两次，非负性允许先送到端点，得到
$$
       D(m\pm d\Vert m)=
          \int_0^\infty\operatorname{Tr}\big[\pm T_t-\log(1\pm T_t)\big]dt.
$$
两式相减，迹内是
$$
                        r(x)=2x-\log(1+x)+\log(1-x).
$$
在 $|x|<1$ 有
$$
        |r(x)+2x^3/3|
           \le C x^4+C\int_0^{1/2}
                         \mathbf1_{\{|x|>1-\epsilon\}}
                                \frac{d\epsilon}{\epsilon} .          \tag{2}
$$
在 $|x|\le1/2$ 用 Taylor 余项，在其余区间用对数恒等式。下文分别上盖立方的**有号迹**、四次迹和最后一项。

## 在每个谱参数处分高低

高块取 $m_i\ge t$，低块取 $m_i<t$，按此分块
$$
                  T_t=\begin{pmatrix}A&B\\B^*&E\end{pmatrix}.
$$
由 $\|T_t\|\le1$ 及 Schatten 四范的三角不等式，
$$
       |\operatorname{Tr}T_t^3|+\operatorname{Tr}T_t^4
                  \le C\big[\operatorname{Tr} A^2
                           +\operatorname{Tr} E^2
                           +\operatorname{Tr}(B^*B)^2\big].
$$
确实立方的混合项只有 $3\operatorname{Tr}(A BB^*)$ 及 $3\operatorname{Tr}(E B^*B)$，用二范 Cauchy 即可。这一步避免积分整个 $T_t$ 的二次迹。

对一对本征值 $a,b>0$，两个对角块的积分系数满足
$$
   \left(\int_0^{\min(a,b)}+\int_{\max(a,b)}^\infty\right)
             \frac{dt}{(a+t)(b+t)}
                   \le\frac{2}{\max(a,b)} .
$$
对交叉块用 $d=m^{1/2}K m^{1/2}$，$K$ 为自伴收缩。因而
$$
             B^*B\le\operatorname{diag}_{m_j<t}\frac{m_j}{m_j+t},
     \qquad
             \operatorname{Tr}(B^*B)^2
                  \le \sum_{m_i\ge t>m_j}|B_{ij}|^2\frac{m_j}{m_j+t}.
$$
给 $a=m_i>b=m_j$，后者的系数积分至多为
$$
                  \int_b^a\frac{b\,dt}{(a+t)(b+t)^2}\le\frac1a .
$$
故
$$
       \int_0^\infty
           [|\operatorname{Tr}T_t^3|+\operatorname{Tr}T_t^4]\,dt
                           \le C\mathcal J_m(d).                     \tag{3}
$$

## 靠近正负一的谱尾

记 $N_t(v)=\operatorname{Tr}\mathbf1_{\{|T_t|>v\}}$。对 $0<\epsilon\le1/2$ 有
$$
                         N_t(1-\epsilon)
                            \le N_{t/\epsilon}(1/6).
$$
分正负号作惯性指数比较。例如在 $\pm d>(1-\epsilon)(m+t)$ 的正子空间中，由 $\pm d\le m$ 得 $m>t/(2\epsilon)$，从而 $\pm d>(m+t/\epsilon)/6$。这里均为该子空间上的二次型不等式。两次以相应正平方根作合同变换即得计数。故
$$
   \int_0^\infty N_t(1-\epsilon)\,dt
     \le 6^4\epsilon\int_0^\infty\operatorname{Tr}T_u^4\,du .
$$
代入 (2) 再用 (3) 即证 (1)。

## 同一联合态上的多个边缘

对任一有限系统的两份实际输出 $\rho,\sigma$，令
$$
           K_{XY\mid Z}(m)
                     =\log m_{XYZ}-\log m_{XZ}-\log m_{YZ}+\log m_Z
$$
各项在边缘的支撑上取对数，延到补角取零并在其它因子上张量恒等。由 (1)，
$$
 \boxed{\quad
 \left|I_\sigma(X:Y\mid Z)-I_\rho(X:Y\mid Z)
          -\operatorname{Tr}[(\sigma-\rho)K_{XY\mid Z}(m)]\right|
                      \le C\,d_{\rm B}(\rho,\sigma)^2 .
       \quad}                                                       \tag{4}
$$
可取 $Z$ 为空，也可先对两侧作相同通道。若将四项逐一作为不同的试验，则必须在每项使用它自己的中点。对同一联合态的有限个带权条件信息之和，直接用各项权绝对值求和。交换两份状态时线性式反号，中点不变。

另一个有时更小的上盖来自一枚等概率标签 $T$，两种值分别选 $\rho,\sigma$。记 $\chi_U=I(T:U)$。同一余项的绝对值还至多为
$$
                  2(\chi_{XYZ}-\chi_Z)=2I(T:XY\mid Z).
$$
确实对 $p=\rho,\sigma$，写 $D_U=D(p_U\Vert m_U)$。按相对熵的单调性，
$|D_{XYZ}-D_{XZ}-D_{YZ}+D_Z|\le D_{XYZ}-D_Z$。两端求和即得。这个上盖只用给定条件片以后两臂对于场标签的增益。
