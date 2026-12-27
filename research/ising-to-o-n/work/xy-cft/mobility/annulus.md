# 二维速度在固定相对大小的区间必有平方积分

**实变量引理，研究推导待复核。** 在二维欧氏空间 $E$ 上取实完全对称三线性型 $B$。以 $B(x)$ 表自伴矩阵，$\langle B(x)y,z\rangle=B(x,y,z)$。本页只作一个代数假设
$$
              x\ne0\quad\Longrightarrow\quad B(x)x\ne0 .            \tag{1}
$$
这是对向量值二次式的要求。标量三次式 $B(x,x,x)$ 在单位圆上当然可以为零。

## 陈述

给定 $1/2<\theta<1$。一列实区间 $[0,L]$ 上有局部绝对连续的二维向量 $v$ 和实对称矩阵 $S$。写
$$
 \begin{gathered}
      p(t)=H+\min(t,L-t),\qquad H\longrightarrow\infty,\qquad
      R(t)=\big(|v(t)|+\|S(t)\|^2+p(t)^{-2}\big)^{1/2},\\
      \gamma(t)=|v(t)|+p(t)^{-2},\qquad \sup R\to0 ,
 \end{gathered}
$$
矩阵用 Hilbert–Schmidt 范数。假定
$$
  \begin{split}
     |v'+S v|&\le C (|v|+p^{-8})^{1+\theta},\\
     \|S'+B(v)\|&\le\epsilon(|v|+p^{-8}),\qquad\epsilon\to0 .
  \end{split}                                                       \tag{2}
$$
于是 $|R'|\le C_0\gamma$，因为 $|v'|\le C R\gamma$，$\|S'\|\le C\gamma$ 且 $|(p^{-1})'|\le p^{-2}$。固定 $0<\eta<1/(4+4C_0)$。取任一子段 $[a,b]$ 满足
$$
                  h=R(a),\qquad \int_a^b\gamma\,dt=\eta h.
$$
段内 $3h/4\le R\le5h/4$。存在 $c>0$，使充分晚的每个这样的子段都有
$$
          \boxed{\quad
             \int_a^b p^{-2}\,dt\ge c h
          \qquad\text{或}\qquad
             \int_a^b |v|^2\,dt\ge c h^3.
                   \quad}                                         \tag{3}
$$
余项 $p^{-2}$ 故意取得比真实微分误差大。它的总积分至多 $2/H$，可处理长时间在极低速度徘徊的情形。

## 缩放及极限

反设两项除以各自的幂都趋零。以 $\tau=h(t-a)$ 为时间，置 $W=v/h^2$，$D=S/h$。则
$$
     \int |W|\,d\tau\to\eta,\quad
     \int |W|^2\,d\tau\to0,\quad
     \int (hp)^{-2}\,d\tau\to0 .
$$
区间长有固定正下界，因 $\gamma\le C h^2$。$1/(hp)$ 的总变差趋零，故一致趋零。$W,D$ 一致有界，在新时间上满足
$$
 \begin{aligned}
   |\dot W+D W|&\le C h^{2\theta-1}
                             (|W|+h^{-2}p^{-8})^{1+\theta},\\
   \|\dot D+B(W)\|&\le\epsilon (|W|+h^{-2}p^{-8}).
 \end{aligned}                                                       \tag{4}
$$
因而 $W$ 一致 Lipschitz，平方积分趋零使其一致趋零，包括段端。$\|D\|$ 遂有正下界。

用 $s=\int_a^t\gamma/h$ 将本段送到 $[0,\eta]$。令
$$
                 X(s)=\int_0^{\tau(s)} W\,d\tau .
$$
$X$ 一致 Lipschitz。由 (4) 与 $\int h^{-2}p^{-8}\,d\tau=o(1)$，
$$
 \begin{aligned}
   D(s)&=D(0)-B(X(s))+o(1),\\
   W(s)-W(0)&=-D(0)X(s)+\tfrac12 B(X(s))X(s)+o(1).
 \end{aligned}
$$
第二行用第一行乘 $dX$ 并积分，$\int|dX|\le\eta$，矩阵与向量的乘积项因完全对称可直接取原函数。取一致收敛子列，以 $X_*,D_*$ 记极限，$D_0=D_*(0)\ne0$。有
$$
      X_*(0)=0,\qquad D_0 X_*(s)=\tfrac12 B(X_*(s))X_*(s).         \tag{5}
$$

## 初始零点孤立

若 $D_0$ 可逆，(5) 在零附近只有零解。若为秩一，取正交基使 $D_0=\operatorname{diag}(0,\lambda)$，写
$$
       B((x,y),(x,y),(x,y))=a x^3+3b x^2 y+3c xy^2+d y^3 .
$$
若有非零解趋零，第二行 $\lambda y=(b x^2+2cxy+d y^2)/2$ 给 $y=O(x^2)$，$x\ne0$。第一行除以 $x^2$ 再取极限得 $a=0$。由 (1) 必有 $b\ne0$，第一行遂为 $y(2b x+cy)=0$，迫使 $y=0$，与第二行矛盾。因此 $X_*$ 的连通像只能为零，$D_*$ 恒等于 $D_0$。

## 不可能在零点内消去全部位移

这一步必须对原速度而非极限位形作估计。记缩放后的段长为 $T$，则
$$
 h^{-2}p^{-8}\le C h^6(1+\min(\tau,T-\tau))^{-8}
        \le C\big((h^{-3/4}+\tau)^{-8}+
                      (h^{-3/4}+T-\tau)^{-8}\big).
$$
第一式用 $p(t)\ge\min(p(a),p(b))+\min(t-a,b-t)$ 和端点的 $p^{-1}\le5h/4$。故 (4) 满足[孤立慢轴引理 (1)](axis.md)。当 $D_0$ 可逆时，$\int |W|\to0$。当 $D_0$ 秩一时，该引理给
$\int |W|\le 2|X(\eta)|+o(1)\to0$。两者均与 $\eta>0$ 矛盾。于是 (3) 成立。这里实对称性仅在处理谱隙与孤立慢轴时需要，未以速度方向的一致收敛作为前提。
