# 三角形的两端同时拆分

沿用[三角形的一端响应](triangle-response.md)的 $H(r,s,t,c)$，三边强度 $r,s,t$ 在任一给定紧正区间内，$N\ge3$，$n=N-1$。记 $H$ 的导数均在 $c=1$ 求值。三角顶点依次为 $A,B,C$，边 $AB,AC,BC$ 的强度为 $r,s,t$。本页将 $A,B$ 均拆为若干端口。内部的完全对齐方向记作单位向量 $X,Y,Z$，分别用在三个顶点上。

实际的 $AB$ 强度按概率 $p_{ia}$ 分散在 $A$ 的端口 $i$ 与 $B$ 的端口 $a$ 之间。两侧边缘写作 $p_i,q_a$。$AC$ 强度按 $p_i'$ 分散在 $A$ 各端口，$BC$ 强度按 $q_a'$ 分散在 $B$ 各端口。置
$$
                 \pi_i=(p_i+p_i')/2,\qquad \rho_a=(q_a+q_a')/2.
$$
令 $X_1,Y_1$ 在各自单位切球面独立均匀。将第 $i$ 个 $A$ 端口方向取为
$X\cos(\theta u_i)+X_1\sin(\theta u_i)$，$B$ 端口同样在 $Y,Y_1$ 平面转角 $\varphi v_a$。三个正交标架或方向用独立均匀先验，按相应边作用积分，记配分为 $\Psi(\theta,\varphi)$。取 $\pi_h,\rho_b$ 分别最大。以下证明，若 $u_h=v_b=0$，则
$$
 \boxed{\quad
  4[\theta^2\varphi^2]\log\Psi
               \asymp\sum_{ia}(\pi_i\rho_a+p_{ia})u_i^2 v_a^2 .
      \quad}                                                       \tag{1}
$$
常数一致于端口权，允许依赖端口数。

## 选择共同转角

先在 $u$ 中减去 $p$ 均值，在 $v$ 中减去 $q$ 均值。由标架的旋转不变性不改变配分。本节至配方结束前一直把减过均值的量仍记作 $u,v$。用 $\mathbb E_p$ 表示在联结概率 $p_{ia}$ 上的期望，设
$$
 \begin{aligned}
   U&=\mathbb E_p u^2,& V&=\mathbb E_p v^2,& C_0&=\mathbb E_p uv,\\
   D&=\mathbb E_p u^2 v^2,& M&=\mathbb E_p u^2v,& L&=\mathbb E_p uv^2,\\
   a_0&=\mathbb E_{p'}u,& A_0&=\operatorname{Var}_{p'} u,\\
   b_0&=\mathbb E_{q'}v,& B_0&=\operatorname{Var}_{q'} v .
 \end{aligned}
$$
这里 $u,v$ 在 $p_{ia}$ 下均值为零。

以 $\langle\cdot\rangle$ 表示 $X,Y,Z$ 按对齐后的普通三角形作用取期望。写
$$
        X_r=X\cdot Y,\qquad X_s=X\cdot Z,\qquad X_t=Y\cdot Z,
       \qquad W_j=j X_j-\frac{j^2}n(1-X_j^2)\quad(j=r,s,t).
$$
记 $P_X=I-XX^{\mathsf T}$，$P_Y$ 同理，置
$$
    \lambda=H_c,\quad d=-H_{cc}/\lambda,\quad
    x=rH_r,\qquad z=r\lambda_r,\qquad \chi=r^2H_{rr},\qquad
    J_*=\frac{rst}{n^2}\langle Z^{\mathsf T}P_X P_Y Z\rangle.
$$
定义两个标量
$$
        D_A=r U X_r+s A_0 X_s+a_0^2 W_s,\qquad
        D_B=r V X_r+t B_0 X_t+b_0^2 W_t .
$$

## 精确混合系数

直接展开得
$$
 \begin{split}
 4[\theta^2\varphi^2]\log\Psi
   ={}&\operatorname{Cov}(D_A,D_B)+x D
        +\frac{2r^2}{n^2}(n-1+\langle X_r^2\rangle)C_0^2\\
      & -2\lambda(b_0 M+a_0 L)+4 J_* a_0 b_0 C_0 .
 \end{split}                                                        \tag{2}
$$
为逐项核对，跨 $AB$ 的指数中至所需次数的纯二次项为
$-r X_r(U\theta^2+V\varphi^2)/2$。混合项为
$$
  r C_0 (X_1\cdot Y_1)\theta\varphi
  -\tfrac r2 M(X\cdot Y_1)\theta^2\varphi
  -\tfrac r2 L(X_1\cdot Y)\theta\varphi^2
  +\tfrac r4 D X_r\theta^2\varphi^2 .
$$
另两边给出线性项 $s a_0(X_1\cdot Z)\theta,t b_0(Y_1\cdot Z)\varphi$ 及二次项 $-s(A_0+a_0^2)X_s\theta^2/2,-t(B_0+b_0^2)X_t\varphi^2/2$。先给定 $X,Y,Z$ 平均切轴，此时两个纯二次系数为 $-D_A/2,-D_B/2$。一边只用 $X_1$，另一边只用 $Y_1$，不经混合项的贡献取对数后便为 (2) 的协方差。混合一次加一次项的平方用
$$
     \mathbb E[(X_1\cdot Y_1)^2\mid X,Y,Z]
                          =(n-1+X_r^2)/n^2 .
$$
两个三次项分别与另一边的一次项相乘，使用
$$
      \lambda=\tfrac{rt}{n}\langle X_s-X_rX_t\rangle
              =\tfrac{rs}{n}\langle X_t-X_rX_s\rangle .
$$
这来自[角导数公式](fisher.md#两条腿合并)和[三边的球谐对称性](triangle-response.md#三角形的几个标量)。剩下的混合二次项乘两边一次项正给出 $J_*$。

还有恒等式
$$
         J_*=\frac{(n-1)\lambda+z+x\lambda}{n}.                     \tag{3}
$$
在 $X$ 的球面上用切场 $P_X P_Y Z$ 分部积分，其散度为 $-n X\cdot P_Y Z$。$P_XY\cdot P_Y Z=-X_r(X_s-X_rX_t)$，故
$$
     s\langle Z^{\mathsf T}P_XP_Y Z\rangle
           =\langle (n+rX_r)(X_s-X_rX_t)\rangle.
$$
再对 $\lambda$ 的第一式求 $r$ 导数即可。

用[球谐概率 $\omega$](triangle-response.md#三角形的几个标量)，记
$$
         V_*=\operatorname{Var}_\omega k_l
                  =\lambda+\frac2n\lambda^2-\frac{n+2}{n}d\lambda .
$$
则
$$
 \langle W_s\rangle=\langle W_t\rangle=\lambda,\qquad
                       \operatorname{Cov}(W_s,W_t)=V_* .             \tag{4}
$$
因为在对应边核上施加 $-1/n$ 倍球面 Laplace 算子正乘出 $W_j$，同时在第 $l$ 球谐上乘 $k_l$。对两条边分别作此替换即给 (4)。不同标签 $j,l$ 上亦有
$\operatorname{Cov}(X_j,W_l)=\partial_j\lambda>0$。

## 配方

在 (2) 的协方差中，含 $A_0$ 或 $B_0$ 的各项均有正系数，并且这些系数在紧参数集上一致离零。它们给出与
$$
                  A_0(V+B_0+b_0^2)+B_0(U+a_0^2)
$$
同阶的项。其余协方差精确为
$$
              \chi U V+z(U b_0^2+V a_0^2)+V_* a_0^2 b_0^2 .
$$
把 $x D-2\lambda(b_0 M+a_0 L)$ 配方，并从 $\chi U V$ 中提出 $\chi C_0^2$。记
$$
       B=x+\frac{2r^2}{n^2}(n-1+\langle X_r^2\rangle)+\chi,\quad
       R=z-\lambda^2/x>0,\quad J'=2J_*-\lambda^2/x\ge0 .
$$
$R$ 的严格性见[直达边的导数界](fisher.md#两端核)，$J'$ 的符号由 (3)、$\lambda<x$ 及 $n\ge2$ 得到。剩下
$$
 \begin{aligned}
 &x\,\mathbb E_p\left(uv-C_0-\tfrac{\lambda}{x}
                                           (b_0u+a_0v)\right)^2
          +\chi(UV-C_0^2)\\
 &\quad +R(U b_0^2+V a_0^2)
                 + B C_0^2+2J' C_0a_0 b_0+ V_* a_0^2 b_0^2 .         \tag{5}
 \end{aligned}
$$
由 $U b_0^2+V a_0^2\ge2|C_0 a_0 b_0|$，要让第二行控制其中三个非负项的和，只须严格不等式
$$
                      B V_* > \big((J'-R)_+\big)^2 .               \tag{6}
$$

令 $\alpha=\lambda/x,\ p=1-\alpha$，这一段的 $p$ 是标量。$0<p<1$。由
$x-\lambda=r^2(1-\langle X_r^2\rangle)/n$，可写
$$
 \begin{split}
 n B &=2x^2+(3n-2)x-2(n-1)\lambda+(n+2)\chi,\\
 n V_*&=\lambda(2\lambda+n-(n+2)d),\\
 n(J'-R)&=2(n-1)\lambda+2x\lambda-(n-2)z\\
      &\le \lambda\,[2x+n+(n-2)p] .
 \end{split}
$$
最后用 $z\ge\lambda^2/x$。由[单腿角曲率](fisher.md#两端核)，
$d\le(1-\alpha^3)/3=p-p^2+p^3/3$。故在 $n^2(BV_*-((J'-R)_+)^2)$ 中略去 $\chi$ 的正项，再除以 $x\lambda$，得到下界
$$
 \begin{aligned}
 & [2x+n+2(n-1)p]\,[2(1-p)x+n-(n+2)(p-p^2+p^3/3)]\\
 &\quad -(1-p)[2x+n+(n-2)p]^2\\
 &=\frac{2p^2}{3}\left[(n-1)p\{4n-(n+2)p\}
                                 +x\{3n-(n+2)p\}\right]>0 .
 \end{aligned}
$$
这就证明 (6)。因参数在紧正区间，$R,B,V_*$ 各自可预留小的固定正比例，(6) 仍足以吸收交叉项。因此 (5) 控制
$$
                D+UV+U b_0^2+V a_0^2+a_0^2 b_0^2
$$
的固定正倍。这里 $D$ 用第一行完全平方及其余项恢复，同时 $\chi>0$ 控制 $UV-C_0^2$。反向上界直接由 Cauchy 不等式得到。

## 回到原端口

加回含 $A_0,B_0$ 的项，结果与
$$
                     D+(U+A_0+a_0^2)(V+B_0+b_0^2)
$$
同阶。两括号分别与原输入的 $\pi,\rho$ 方差同阶。回到 $u_h=v_b=0$ 的记号，这些方差又各自与对应二阶矩同阶。$D$ 是把 $u,v$ 减去 $p,q$ 均值后的联结二次积矩。去掉这两次中心化只改变固定比较倍数，并可加上上述两个括号的乘积。因为两个均值的平方分别受相应方差控制，且 $p_i\le2\pi_i,q_a\le2\rho_a$。这就得到 (1)。
