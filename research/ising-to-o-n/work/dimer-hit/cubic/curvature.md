# 谱余项与两种根速度的混合 Hessian

## 齐次多项式

取 $N=2\alpha\ge2$，沿用[平面荷的路径式](../orthogonal.md#同向导数确有切向符号) $P(p,q)$。此式多仿射，路径 $i\to j$ 的附加因子为 $-p_i q_j$。设 $\xi,\eta$ 为两列变量，取
$$
             G(\xi,\eta)=\left(\prod_j\eta_j\right)
                     P(-\xi,(1/\eta_j)_j).
$$
这是实系数 $n$ 次齐次多项式，$n$ 是标记数。每条开路径去掉一枚 $\eta$ 再乘一枚 $\xi$。当 $\xi,\eta$ 各分量都在开上半平面时，$P$ 的自变量都在开下半平面，故 $G$ 实稳定。记 $e=(\mathbf1,0)$，有 $G(e)=1$。因此 $G$ 关于 $e$ 双曲，用开正方向趋于 $e$ 便可。

在[公共高斯流](../flow.md#记号及条件)的记号中
$$
              G(z\mathbf1,\mathbf1)=F(z)=\prod_i(z+r_i).
$$
设 $0<r_1<\cdots<r_n$。固定任意实列 $V$，在原点附近写
$$
       G(z\mathbf1+pV,\mathbf1+qV)
                         =\prod_i(z+\rho_i(p,q)),\qquad
                       \rho_i(0,0)=r_i.
$$
这里 $p,q$ 改作标量。各 $\rho_i$ 在原点附近为实解析函数。定义原点处的二次型
$$
       a_i=-\tfrac12\partial_{pp}\rho_i,\quad
       d_i=-\tfrac12\partial_{pq}\rho_i,\quad
       c_i=-\tfrac12\partial_{qq}\rho_i .
$$
用大写表示按根顺序求和，$A_k=\sum_{i\le k}a_i$，$D_k,C_k$ 同理。本页 $A_k,C_k$ 都不表示协方差矩阵。

## 恒等式

对任意 $V$ 和任意 $k$，有
$$
             \begin{pmatrix}A_k&D_k\\D_k&C_k\end{pmatrix}\succeq0 .
                                                                       \tag{1}
$$
此外，谱余项恰等于
$$
           \boxed{\quad E_i[V]=2\alpha d_i-2(\alpha-1)r_i a_i .\quad}  \tag{2}
$$
所以
$$
 \sum_{i\le k} E_i[V]
     =2\alpha D_k-2(\alpha-1)r_k A_k
                  +2(\alpha-1)\sum_{i<k}(r_{i+1}-r_i)A_i .           \tag{3}
$$
对于首根，若 $\alpha=1$ 就只需 $D_1\ge0$。一般 $\alpha$ 需要
$D_1\ge(1-1/\alpha) r_1 A_1$。单凭 (1) 不能确定混合项符号。

先证 (1)。对实点 $X$，记 $G(X+z e)$ 的根为 $-\lambda_i(X)$。由对称多项式定理，
$$
                  H(X)=\prod_{|I|=k}\left(\sum_{i\in I}\lambda_i(X)\right)
$$
是齐次多项式。因 $\lambda_i(X+z e)=\lambda_i(X)+z$ 对无序表成立，$H$ 也关于 $e$ 双曲。包含 $e$ 的非零分支正是最小 $k$ 个 $\lambda_i$ 之和严格为正的集合。每个这样的点可先沿 $e$ 正方向走，再缩放至 $e$ 附近，不穿零。该分支为凸锥，由[双曲方向的移动](../../continuity/cone-heat.md#三个实根事实)可证。具体地，对分支内两点 $u,v$，关于 $u$ 的双曲性保证 $H(v+t u)$ 的根都实，沿 $v$ 至 $u$ 的分支内路径可知根都负，故连接两点的线段仍在分支内。由平移公式，该锥的凸性正给出最小 $k$ 个 $\lambda_i$ 之和为凹函数。限制到 $\rho_i$ 所用的仿射面即得 (1)。

为证 (2)，用 $R$ 表示[路径矩阵](first-delete.md#插入标记的公式)，用 $T$ 表示其中每条路径再乘 $L_\gamma$ 的矩阵。二者均取虚场平方参数 $x=-z$，下文取在 $V$ 上的二次型。由[平面荷微分](../orthogonal.md#同向导数确有切向符号)，在 $p=q=0$ 处有
$$
 \begin{aligned}
      \partial_p\log G&=g(z)=\sum_i b_i[V]/(z+r_i),\\
      \partial_q\log G&=\sum_j V_j-zg(z),\\
      \partial_{pp}\log G&=T/F-g^2,\\
      \partial_{pq}\log G&=-R/F-z\,\partial_{pp}\log G .
 \end{aligned}                                                        \tag{4}
$$
特别是 $\partial_p\rho_i=b_i$，$\partial_q\rho_i=r_i b_i$。在下文省略 $[V]$。取一阶极点系数，
$$
 \begin{aligned}
  \operatorname{Res}_{-r_i}(R/F)
     &= b_i^2+2d_i-2r_i a_i,\\
  \operatorname{Res}_{-r_i}(T/F)
     &=-2a_i+2\sum_{j\ne i}\frac{b_i b_j}{r_j-r_i}.
 \end{aligned}
$$
确实 $\partial_{pp}\log G$ 在该点的二、一阶极点系数为 $-b_i^2,-2a_i$，而 $\partial_{pq}\log G$ 的相应系数为 $-r_i b_i^2,-2d_i$。代回 (4) 即可。协方差方向导数 $\partial_{VV^\mathsf T}\log F=(\alpha R+zT)/F$，其留数为 $h_i$。将上面两行代入，减去[余项定义 (1)](../flow.md#记号及条件)中的 $H_i^0$，正好是 (2)。最后分部求和得到 (3)。
