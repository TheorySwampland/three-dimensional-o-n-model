# 列数较少的 Gram 相互作用给出全对角上的对数凹性

**研究推导，待复核。** [秩一的正表示](pencil.md)可推广到一份正定矩阵积分。积分中的额外参数只有一个 Gamma 变量，按它的条件密度作一次一维方差估计可以保留联合对数凹性。现在仍受 Gram 表的列数限制，未处理三维最近邻图。

## 结论

取[秩一页](pencil.md#结论)的 $N,\kappa,P(h)$，将相互作用改为
$$
            J_{ij}=a_i^{\mathsf T}a_j\ge0,\qquad i\ne j,
                    \qquad a_i\in\mathbb R^m .
$$
可去掉零向量和无效维数，故先设每个 $a_i\ne0$ 且张成 $\mathbb R^m$，$m\ge1$。则
$$
      \boxed{\qquad N\ge 2m+4\quad\Longrightarrow\quad
                        \nabla_h^2\log P(h)\preceq0
                                           \qquad(h\ge0).\qquad}     \tag{1}
$$
零向量对应孤立点，只多乘 $1+h_i/N$。秩一时所引页已不需这里的维数限制。本页还给出在 $N\ge m$ 时适用的正表示。

## 一份矩阵和一个正数

令 $S$ 为 $m\times m$ 实对称正定矩阵，写
$$
 \begin{gathered}
   A_i=a_i a_i^{\mathsf T},\quad s_i=\operatorname{tr}(A_iS),
       \quad U(s)=f_{N+2}(s),\quad r(s)=s U'(s)/U(s),\\
   d_i=h_i/2,\qquad D_i=\kappa+r(s_i)+d_i,\qquad
   y_i=\frac{d_i r(s_i)}{D_i},\qquad
           E=\sum_i\frac{y_i}{s_i}A_i,\\
   \alpha=\kappa+(1-m)/2,\qquad T\sim\operatorname{Gamma}(2\alpha,2).
 \end{gathered}
$$
$f_{N+2}$ 为[单点函数](pencil.md#单点的两个函数)，Gamma 的第二个参数为率。对 $N\ge m$ 有 $\alpha>0$，且与 $h$ 无关的 $c>0$ 使
$$
    \boxed{\quad
        P(h)=c\int_{S\succ0} e^{-\operatorname{tr} S}
         \det(S)^{\alpha-1}\prod_i [U(s_i) D_i]\,
          \mathbb E_T\det(T I+S^{1/2}E S^{1/2})\,dS .
        \quad}                                                       \tag{2}
$$
$dS$ 是独立矩阵元上的 Lebesgue 测度。

先用 $m$ 枚独立的 $N+2$ 维标准正态向量作公共高斯场，按行排成 $G$。在 $S=GG^{\mathsf T}/2$ 上重复[径向微分](pencil.md#取出可能变号的因子)，行列式用 $\det(I+AB)=\det(I+BA)$ 降维，得
$$
       P(h)=c\int_{S\succ0} e^{-\operatorname{tr} S}
        \det(S)^\alpha \prod_i V_i
               \det\left(I-\sum_i \frac{A_i}{2D_i}\right)dS ,
                   \qquad V_i=U(s_i)D_i .                           \tag{3}
$$
所用的 $S$ 密度可以由 Laplace 变换核对。对 $B\succ0$，将 $S$ 用 $B^{-1/2}$ 作合同变换，积分 $\int e^{-\operatorname{tr}(BS)}\det(S)^\alpha dS$ 是 $B=I$ 时的 $\det(B)^{-\alpha-(m+1)/2}$ 倍。Jacobian 可对角化后逐项计算。积分在 $\alpha>-1$ 时有限，因写 $S=LL^{\mathsf T}$、$L$ 下三角且对角为正，Jacobian 为 $2^m\prod_{i=1}^m L_{ii}^{m+1-i}$，按行微分即可。与 $G$ 各列的高斯积分比较即得所用密度。

## 对行列式分部积分

对实对称矩阵变量，$\nabla$ 取迹内积下的梯度，故非对角元为相应独立变量偏导的一半。压到一份固定的 $l$ 维子空间 $W$ 得 $\nabla_W$。用到
$$
   \det(\nabla_W)\det(S)^\alpha
      =c_l(\alpha)\det(S)^\alpha\det((S^{-1})_{W,W}),
       \qquad c_l(\alpha)=\prod_{j=0}^{l-1}(\alpha+j/2).             \tag{4}
$$
$W,W$ 表示在任一正交标架中压缩。两边除以 $\det(S)^\alpha$ 都是 $\alpha$ 的多项式。取 $\alpha=-p/2$，$p\ge m$ 为整数，以 $p$ 列的实高斯积分
$\int\exp(-\operatorname{tr} S Z Z^{\mathsf T})\,dZ$
表示左边微分前的函数，省去常数。行列式微分带出 $(-1)^l\det((ZZ^{\mathsf T})_{W,W})$。给定 $S$，列协方差为 $S^{-1}/2$，故此项的均值由 Cauchy–Binet 是 $(-1/2)^l p(p-1)\cdots(p-l+1)$ 乘压缩行列式，得 (4)。

由[单点恒等式](pencil.md#分部积分与联合凹性)，以撇号表对 $s_i$ 的微分，
$$
             \frac{V_i}{2D_i}=V_i'-d_i U'(s_i).
$$
在 (3) 用此式，先取出使用 $d_i U'$ 的指标集 $I_0$，记 $k=|I_0|$，$W=\operatorname{span}\{a_i:i\in I_0\}^\perp$。若这些向量相关则系数为零。独立时置 $g_{I_0}=\det(a_i^{\mathsf T}a_j)_{i,j\in I_0}$。有
$$
 \prod_i V_i\,\det\left(I-\sum_i\frac{A_i}{2D_i}\right)
       =\sum_{I_0} g_{I_0}\,
           \det(I_W-\nabla_W)
            \left(\prod_{i\in I_0}d_i U'(s_i)
                            \prod_{i\notin I_0} V_i\right).           \tag{5}
$$
确实，选定 $I_0$ 以后，剩余各 $a_i$ 必须先正交投影到 $W$，这是 Gram 行列式的 Schur 补。相应的微分行列式在每个 $s_i$ 上至多微分一次，因为该方向的系数矩阵秩至多一。对 $i\in I_0$，该系数矩阵为零。这也说明 (5) 中的算子可逐一在各 $V_i$ 上读出。

对 (5) 分部积分。移到 $e^{-\operatorname{tr} S}\det(S)^\alpha$ 后算子成为 $\det(I_W+\nabla_W)$，移过指数只剩 $\det(\nabla_W)$。由 (4) 得 $c_{m-k}(\alpha)$ 及一份压缩行列式。此步可以先固定所有其它参数，将 $\alpha$ 作独立实参数取大于 $m$，此时边界导数全消失，无穷远由 $e^{-\operatorname{tr} S+C\sqrt{\operatorname{tr}S}}$ 乘多项式控制。用
$$
       g_{I_0}\det((S^{-1})_{W,W})
              =\frac{\det(a_i^{\mathsf T}S a_j)_{i,j\in I_0}}{\det S}
$$
后，等式两端的积分都在 $\operatorname{Re}\alpha>0$ 解析，故可移回本题的 $\alpha$。上式可先在 $W^\perp$ 上取正交标架，再用逆矩阵互补主子式。最后用 $d_i U'(s_i)/V_i=y_i/s_i$ 及 $c_{m-k}(\alpha)=\mathbb E T^{m-k}$，对 $I_0$ 作 Cauchy–Binet 求和，恰给 (2)。

## 单点凹性支付两个方向的变化

以下假设 $N\ge2m+4$。令 $c(s)=-s^2(\log U)''=r-sr'$。有
$$
       0\le c(s),\qquad
                \frac{r(s)^2}{\kappa+r(s)}\le 2c(s).               \tag{6}
$$
确实负实根逼近给 $c$ 为 $\sum_j(\lambda_j s/(1+\lambda_j s))^2$ 的极限，故 $s c'\le2c$。又由级数 $sU''+(\kappa+1)U'=U/2$，从而
$$
         s r'=s/2-\kappa r-r^2,\qquad
                  s c'=r^2-(\kappa+2r)c .
$$
故 $r^2\le(\kappa+2+2r)c$，用 $\kappa\ge2$ 得 (6)。

沿 $(S,h)$ 的一条直线取点导数。在该点写
$$
       \rho_i=\dot s_i/s_i,\qquad z_i=\dot D_i/D_i,\qquad
                  c_i=c(s_i),\quad r_i=r(s_i).
$$
取 $h_i>0$。有
$$
 \boxed{\qquad
     \ddot y_i-2\rho_i\dot y_i+2\rho_i^2 y_i
       \le(1+\kappa/2)(z_i^2+c_i\rho_i^2).
                \qquad}                                            \tag{7}
$$
为证，记 $v_i=\dot d_i-d_i z_i$，则
$\dot y_i=[r_i v_i+d_i(r_i-c_i)\rho_i]/D_i$。由[秩一页的配方](pencil.md#分部积分与联合凹性)，$\ddot r_i\le0$，故左边至多
$$
          \frac{-2v_i^2+2(\kappa z_i-r_i\rho_i)v_i+2d_i c_i\rho_i^2}{D_i}
         \le \frac{(\kappa z_i-r_i\rho_i)^2}{2D_i}
                                      +\frac{2d_i}{D_i}c_i\rho_i^2 .
$$
在平方上用 $1+2/\kappa$ 及 $1+\kappa/2$ 分付前后两项。由 (6)，$r_i^2/(2D_i)\le(1-d_i/D_i)c_i$，另有 $2\le1+\kappa/2$，合并得 (7)。

## 对 Gamma 变量积分

置
$$
       B=t S^{-1}+E,\qquad
       p(t)=t^{2\alpha-1}e^{-2t}\det S\det B,\qquad t>0.
$$
在考察导数的一点作固定合同变换，设该点 $S=I$，同时把 $a_i$ 变为原 $S^{1/2}a_i$。记 $W=\dot S$、$K=B^{-1}$，$\|W\|$ 用 Frobenius 范数。在原来标架中 $W$ 应读成 $S^{-1/2}\dot S S^{-1/2}$。令 $v_i^*=a_i/\sqrt{s_i}$ 为该点的单位向量，现连 $t$ 也沿直线变动，$\dot t=x$。由两次求导，
$$
      \ddot B=2t W^2-2x W+
       \sum_i(\ddot y_i-2\rho_i\dot y_i+2\rho_i^2y_i)
                                 v_i^*(v_i^*)^{\mathsf T}.
$$
因为 $0\prec K\preceq I/t$，(7) 给
$$
 \begin{aligned}
    \frac{d^2}{d\lambda^2}\log p(t)
      &\le -(2\alpha-1)x^2/t^2-\|W\|^2+\operatorname{tr}(K\ddot B)\\
      &\le \left(1+\frac{m}{2\alpha-1}\right)\|W\|^2
                         +\frac{1+\kappa/2}{t}
                                \sum_i(z_i^2+c_i\rho_i^2).
 \end{aligned}                                                      \tag{8}
$$
第一步删掉一份非正的迹平方，第二步用 $|\operatorname{tr}(KW)|\le\sqrt m\|W\|/t$ 再对 $x/t$ 配方。

记 $A=\int_0^\infty p(t)\,dt$，$\mathbb E_p$ 表按 $p/A$ 取均值。则
$$
      \frac{d^2}{d\lambda^2}\log A
         \le\mathbb E_p\sup_{x\in\mathbb R}
                  (\partial_\lambda+x\partial_t)^2\log p(t).
                                                                    \tag{9}
$$
这里 $\partial_\lambda$ 只变动 $S,h$。说明一维方差步骤。令 $g(t)=\partial_\lambda\log p(t)$，$l=\log p$，则 $l''\le-(2\alpha-1)/t^2<0$。取
$$
      b(t)=\frac1{p(t)}\int_t^\infty(g-\mathbb E_p g)p .
$$
因 $E\succ0$，$g$ 在零附近有界，在无穷远也有界。故 $b$ 在零处是 $O(t)$，在无穷远为 $O(1)$。由 $g-\mathbb E_p g=-b'-l'b$，分部积分得
$$
      \operatorname{Var}_p g
             =\mathbb E_p[g'b]
             =\mathbb E_p[(b')^2-l'' b^2]
             \le \mathbb E_p[(g')^2/(-l'')] .
$$
末步对第一个均值用加权 Cauchy 及第二个等式。将此界代入 $\log A$ 的二阶导数，即得 (9)。

由于 $\det S\det B$ 随 $t$ 递增，$\mathbb E_p[1/t]\le2/(2\alpha-1)$。由 (8)、(9)，
$$
   \frac{d^2}{d\lambda^2}\log A
       \le \left(1+\frac{m}{2\alpha-1}\right)\|W\|^2+
          \frac{\kappa+2}{2\alpha-1}\sum_i(z_i^2+c_i\rho_i^2).
$$
而 (2) 中前面的 $\det S^{\alpha-1}$ 及单点乘积在同一方向给出的对数二阶导数至多
$$
                   -(\alpha-1)\|W\|^2-\sum_i(z_i^2+c_i\rho_i^2).
$$
假设 $N\ge2m+4$ 给 $2\alpha-1=N-m\ge\kappa+2$，
$\alpha-1\ge1+m/(2\alpha-1)$。故对 $T$ 积分后，(2) 被积式关于 $(S,h)$ 联合对数凹。正定锥外补零，按独立矩阵元逐个作[一维边缘积分](pencil.md#分部积分与联合凹性)，得到 $P$ 的对数凹性。该分位数证明允许两个开区间支撑不同，只须在各自开区间内取分位，再以下界估计中间区间的积分。最后由 $P$ 正且为多项式，可送 $h$ 到边界，即证 (1)。
