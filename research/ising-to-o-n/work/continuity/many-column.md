# 用一列剩余核构造调和试验

本页改进[任意外自旋的得分估计](score.md)。从逆矩阵中只取一列，在盒内扣除其局部源。由此得到一个近最大值点，恰可同时使用调和方程和单位对角约束。沿用该文 $\mathbb Z^3$、标准格林值 $G_0$ 和单位对角全格核 $K_b$ 的归一化。以下为研究推导，待复核。

## 结论

固定整数 $N\ge2$，$b=\beta/N\in[0,G_0]$。单位球面最近邻模型在固定有限窗 $A$ 的最大范数 $R$ 邻域中为三维齐次零场，$R\ge1$。写 $g_{ij}=\mathbb E(s_i\cdot s_j)$。有
$$
  \boxed{\quad
       \max_{i,j\in A}|g_{ij}-K_b(i,j)|
         +\max_{i\in A}|\mathbb E s_i|^2
                  \le C\big(N^{-2/5}+1/R\big) .
             \quad}                                                 \tag{1}
$$
只需在该邻域内有单点 Gibbs 核，外界可完全任意。若 $A$ 不连通，定义邻域仍取各点邻域的并。对 $A$ 上的欧氏距离还成立
$$
     W_2\big(\mu_A,\mathcal N(0,K_b|_A\otimes I_N/N)\big)
                         \le C_A(N^{-1/5}+R^{-1/2}).                  \tag{2}
$$
(1) 的 $C$ 绝对，(2) 的常数可依赖点数。若整图为三维格点有限子集的零场自由模型，则 (1) 中 $N^{-2/5}$ 可改为 $N^{-1/2}$，(2) 中 $N^{-1/5}$ 可改为 $N^{-1/4}$。盒形不要求规则。对 $\beta=\beta_{\rm ord}(N)$ 或 $\beta_*(N)$ 可将两式中的 $K_b$ 换成 $K_{G_0}$，理由同[得分比较末节](score.md#四全自旋的平方输运)。尤其普通零场自由盒在原点固定时有
$$
             |g_{ij}-K_{G_0}(i,j)|\le C(N^{-1/2}+1/R).
 \tag{3}
$$
这里没有取平移平均。误差仍有依赖 $N$ 的项。

## 一　有限域、得分与单点钉扎

先取有限域 $D$，保留内部边，外邻给定确定自旋。记实场为 $h_x$，它是所有外邻自旋之和乘 $\beta$。令
$$
 \begin{gathered}
    B_x=h_x+\beta\sum_{y\in D:\,y\sim x}s_y,\quad
    v_x=s_x-\frac{(I_N-s_xs_x^{\mathsf T})B_x}{N-1},\\
    M=\operatorname{diag}\left(1+\mathbb E(s_x\cdot B_x)/N+C_0/N\right)
                          -bA_D,\qquad
    K=M^{-1},\qquad U=g-K,\qquad u_x=U_{xx}.
 \end{gathered}
$$
$A_D$ 为内邻接矩阵。取 $C_0$ 绝对且充分大。由[球面得分公式](score.md#一一个全图矩阵)及[两个单调性](many-component.md#一一个固定对角的比较)，
$$
 \begin{gathered}
       M\succ0,\qquad
       U\succeq\operatorname{Gram}(s-Kv)\succeq0,\qquad
       |\mathbb E s_x|^2\le u_x,\qquad  K_{xx}\ge c_0,\\
       0\le K_{xy}\le K_b(x,y)\le C/(1+|x-y|_\infty),\qquad
       |g_{xy}|\le K_{xy}+\sqrt{u_x u_y}.
 \end{gathered}                                                       \tag{4}
$$
同一计算适用于普通自由边界，此时 $h_x=0$。

下面先假定 $N$ 充分大，全部外场张成的空间维数至多 $N/2$。对一处无外场的点 $x$，任取 $o\in D$ 满足 $|x-o|_\infty\le 2N$，有
$$
                 |(MU)_{xo}|\le
     \frac C N \left(\frac1{1+|x-o|_\infty}+\sqrt{u_o}\right).
 \tag{5}
$$
在整张图无场且自由时，更直接地有
$$
                    0\le (MU)_{xo}\le C g_{xo}/N .
 \tag{6}
$$
(6) 只是[带半径的矩阵式](many-gap.md#一带半径的矩阵方程)取所有半径一，并补 $C_0/N$ 乘单位矩阵。此式不限制 $D$ 大小。

为证明 (5)，记 $C_{ij}=s_i\cdot s_j$。当 $x=o$ 时 $(MU)_{xx}=C_0/N$。当 $x\ne o$ 时用 $\mathbb E v_x\cdot s_o=0$ 得
$$
     (MU)_{xo}=\frac{1+C_0}N g_{xo}
                   -b\sum_{l\in D:\,l\sim x}\operatorname{Cov}(C_{xl},C_{xo}).
 \tag{7}
$$
将 $s_x=z$ 固定，删掉 $x$ 并给邻点补场 $\beta z$。用上标 $z$ 记新模型中各矩阵及向量。其场秩至多 $N/2+1$。以下所有单点方差和场支配估计仍适用，因为只需留下至少固定比例的空轴，亦可在[单点方差证明](many-variance.md)中把 $k\le N/2$ 改成 $k\le 2N/3$。

令 $I=D\setminus\{x\}$。精度满足 $\mathbb E_z M^z=M|_I$，因为邻点对角系数补回的正是与 $s_x$ 的相互作用。由逆阵凸性及 Schur 补，
$$
        \mathbb E_z u_o^z\le 1-[(M|_I)^{-1}]_{oo}
                       =u_o+K_{ox}^2/K_{xx}.                          \tag{8}
$$
这里 $\mathbb E_z$ 按 $s_x$ 的真实边缘取，逆阵凸性在所需对角上直接用 $\sup_w(2w_o-w^\mathsf T M^z w)$。

设 $P$ 是到新场空间的正交补的投影，秩 $d\ge N/3$。由[实场比较](real-wick.md#被标记的一条路)，对任何 $l\in I$，
$$
 \begin{aligned}
 d\|\operatorname{Cov}^z(s_o,s_l)\|_{\rm op}
   &\le\mathbb E^z[s_o\cdot P s_l]\\
   &\le C K^z_{ol}+\sqrt{u_o^z}.
 \end{aligned}                                                        \tag{9}
$$
第二步将 $s_o$ 换成 $(K^z v^z)_o$，由 (4) 付出平方根误差。按得分分部积分，
$\mathbb E^z v_j^z\cdot P s_l=\mathbf1_{\{j=l\}}
(d-\mathbb E^z|P s_l|^2)/(N-1)$。因而 (9) 不需对残余方向的协方差另作衰减假设。

记 $f_j(z)=z\cdot\mathbb E^z s_j$。对 $z$ 的任一切向量求导，利用场只加在 $x$ 的邻点上、(4)、(9) 以及 $|\mathbb E^z s_o|^2\le u_o^z$，得到
$$
  |\nabla f_o(z)|\le\sqrt{u_o^z}
         +\beta\sum_{l\sim x}\|\operatorname{Cov}^z(s_l,s_o)\|_{\rm op}
          \le C\left(\sqrt{u_o^z}+\frac1{1+|o-x|_\infty}\right).
$$
求和只计内邻点。由 (8)，
$$
       \operatorname{Var}_z f_o(z)
          \le\frac C N\left(u_o+(1+|o-x|_\infty)^{-2}\right).
 \tag{10}
$$
在 $|o-x|_\infty\le 2N$ 时，(10) 只需以下带振幅余项的估计。沿用[单点加噪证明](many-variance.md#一线性场和加噪观测)，该文 (4) 对任何固定光滑 $f$ 成立。固定足够大的球冠阈值 $B_0$。取观测时刻 $t=B N$，$B$ 远大于 $B_0$。好情形 $|y|\ge B_0 N$ 时只在该文的球冠内用 Poincaré 估计，乘回球冠质量，球冠外用 $C e^{-cN}\operatorname{osc}(f)^2$。坏情形 $|y|< B_0 N$ 的概率至多 $C e^{-cN}$，用同一个振幅误差。将梯度积分按观测平均，得到
$$
     \operatorname{Var} f\le
        \frac C N\mathbb E|\nabla f|^2+C e^{-cN}\operatorname{osc}(f)^2 .
 \tag{11}
$$
对 $f_o$ 用 (11)，振幅至多二。下文只需 $|o-x|_\infty\le 2N$，此时指数余项并入 (10)。为免误解，后面只使用这个带指数余项的平均估计。

在 (7) 的协方差中先给定 $s_x=z$，条件协方差用 (9) 及 (8)，条件均值之间用 (10)、$\operatorname{Var}_z f_l\le C/N$ 和 Cauchy。由 (4) 即得 (5)，在 $|o-x|_\infty\le 2N$ 的范围内成立。

## 二　调和试验

以下用最大范数距离，球为 $Q_l(x)$。先证明只涉及精度 $M$ 的引理。允许格球截在 $D$ 内。$M$ 的非对角为 $-b A_D$，$K=M^{-1}$ 满足 (4) 中的格林上界和正对角下界。若实数表 $h$ 在 $D\cap Q_l(o)$ 中满足 $Mh=0$，且 $h_o\ne0$，则存在 $x\in Q_l(o)$ 满足
$$
           |h_x|\ge|h_o|,\qquad u_x\le C/l ,
 \tag{12}
$$
前提是 $\sup_{D\cap Q_l(o)}|h|\le C_*|h_o|$。常数可依赖固定的 $C_*$。

取 $x$ 最大化 $\omega(y)|h_y|$，其中
$\omega(y)=1-|y-o|_2^2/l^2$，极大值只在 $D$ 内 $\omega\ge0$ 的点取。则 $\omega(x)\ge1/C_*$，$|h_x|\ge|h_o|$。取 $\ell=\lfloor c_* l\rfloor$，固定 $c_*$ 足够小使得 $Q_{\ell+1}(x)$ 上 $\omega\ge1/(2C_*)$，小 $l$ 直接增大常数。令
$$
   p=(bL_{Q_\ell(x)}+a_b)^{-1}\mathbf e_x,\qquad
                z_y=p_y h_y/h_x ,
$$
这里 $p$ 用未被 $D$ 截过的整个小盒，盒外为零，$z$ 仅在 $D$ 定义。$L_{Q_\ell(x)}$ 用全格正 Laplace 的主子阵，$a_b$ 使得 $K_b=(bL+a_b)^{-1}$ 的对角为一，$b=0$ 取 $a_b=1$。则
$$
     0\le p_y\le C/(1+|y-x|_\infty),\qquad
                 p_x\ge1-C/\ell .
$$
这由全格格林上界及首次离开小盒时的剩余贡献得到，包括 $a_b=0$ 的情形。

精度二次型的局部截断恒等式给
$$
      z^{\mathsf T} M z
             = b\sum_{y\sim y'}(p_y-p_{y'})^2\frac{h_y h_{y'}}{h_x^2}.
$$
只计 $D$ 的内边，每条无向边一次，所有非零项的两端都在 $D$ 内。消去的对角项是
$\sum_y p_y^2 h_y(Mh)_y/h_x^2=0$。对系数用
$$
   \frac{h_y h_{y'}}{h_x^2}
       \le \frac{\omega(x)^2}2
                  \left(\frac1{\omega(y)^2}+\frac1{\omega(y')^2}\right).
$$
先将代入右侧后的非负边和补成整个格子上的和（只在 $p$ 的差不为零处代入）。这一步也涵盖 $x$ 正好在自由边界上的情形。右侧在 $x$ 展开，常数项为一，一阶项按关于 $x$ 的中心反射成对消掉，余项至多为
$C(|y-x|_2^2+|y'-x|_2^2)/l^2$。而
$$
  b\sum_{y\sim y'} (|y-x|_2^2+|y'-x|_2^2)(p_y-p_{y'})^2\le C\ell .
$$
事实上取 $\phi_y=|y-x|_2$，用同一截断恒等式于 $\phi p$ 和小盒精度。源项为 $\phi_x^2p_x=0$，故
$b\sum|\nabla(\phi p)|^2\le b\sum_{y\sim y'}(\phi_y-\phi_{y'})^2 p_y p_{y'}\le C\ell$。将差分中的 $\phi$ 移出只多付 $C b\sum p_y^2\le C\ell$。

于是 $z^{\mathsf T}Mz\le p_x+C/l$。由逆矩阵的变分式，
$$
            K_{xx}\ge 2z_x-z^{\mathsf T}M z\ge1-C/l .
$$
这给出 (12)。这里消掉一阶项是为了避免对半径的对数损失。

## 三　扣去局部源

取
$$
          l_y=\min\{\operatorname{dist}(y,D^c),\,N^\gamma\},
  \qquad
          \gamma=\begin{cases}1/2 &\text{无场自由图},\\
                               2/5 &\text{允许确定外自旋}.
                 \end{cases}
$$
第二种情形保留场秩至多 $N/2$ 的假设，第一种不需要任何秩条件。**在无场自由图情形，将上式直接换成 $l_y=N^{1/2}$，包括所有边界点。**选 $o$ 使 $l_y u_y$ 最大。记 $u=u_o$，$l=\lfloor l_o/4\rfloor$。可设 $l$ 足够大且 $lu$ 大于任给的固定大常数，否则已得结论。在 $B=D\cap Q_l(o)$ 中 $u_y\le 2u$ 且无外场。令
$$
   f_y=U_{yo},\qquad
   h=f-(M|_B)^{-1}(Mf)|_B ,
$$
最后的修正延零至 $D$。于是 $Mh=0$ 在 $B$ 中成立，且
$|f_y|\le\sqrt{u_y u}\le\sqrt2 u$ 在该盒内成立。由 (5) 或 (6)，
$$
     |(Mf)_y|\le \frac C N\left((1+|y-o|_\infty)^{-1}+d_0\right),
        \qquad
     d_0=\begin{cases}u &\text{无场自由图},\\
                       \sqrt u &\text{允许确定外自旋} .
           \end{cases}
$$
第一种用 $g=K+U$ 和 (4)。因 $(M|_B)^{-1}\le K|_B$ 逐项成立（限制最近邻级数），格林上界给
$$
                \sup_{B}|h-f|\le C(l+l^2 d_0)/N .
 \tag{13}
$$
这里两份倒距离核的乘积和用 Cauchy，各自平方和为 $O(l)$；单个核的和是 $O(l^2)$。

若 $lu$ 足够大，上式右侧不超过 $u/8$，在第一种情形还可将定义 $l$ 时的 $1/4$ 改为一个足够小的固定常数。确实 $l/(Nu)=l^2/(Nlu)$；第二项除以 $u$ 后，第一种为 $l^2/N$ 的常数倍，第二种为 $l^{5/2}/(N\sqrt{lu})$ 的常数倍。由 $f_o=u$，在 (12) 可取 $C_*=2$，得到一点 $x$ 满足
$$
             |U_{xo}|\ge 3u/4,\qquad u_x\le C/l .
$$
但 $U\succeq0$，故 $u_x\ge9u/16$，矛盾。于是
$$
     \boxed{\qquad
          u_y\le C\left(N^{-\gamma}+\operatorname{dist}(y,D^c)^{-1}\right).
           \qquad}                                                   \tag{14}
$$
在无场自由图上，对角估计 (14) 中的距离项可以删去，$u_y\le C/\sqrt N$ 在整个图上成立。这还给出对任意自由有限格点域及其中任意两点的统一上界
$$
            0\le g_{ij}\le K_b(i,j)+C/\sqrt N .                     \tag{15}
$$
这里非负性来自零场实坐标展开。下节的双边估计仍保留距离项。

## 四　从对角到任意内窗

先设 $A$ 内各点到 $D^c$ 距离至少 $R$，置 $q=N^{-\gamma}+R^{-1}$。对任意 $i\in A$，$Q_{\lfloor R/2\rfloor}(i)$ 上 $K$ 的对角至少 $1-Cq$。只需 $q$ 充分小时工作。由[固定对角的比较](score.md#二内点较大值必向外增长)，在该小盒内，$K$ 逐项大于等于全格对角为 $1-Cq$ 的有质量核的接地版本。全格该核与 $K_b$ 的差的绝对值逐项至多 $Cq$，因为两者的差在半正定序下有符号。接地时第 $i$ 行的额外误差至多 $C/R$，首次出盒时用全格核在**起点 $i$** 的远处上界即可。更明确地，对列 $i$ 从任意 $j$ 出发，在出盒位置到 $i$ 的距离至少为 $R/2$。再用对称性即得行界。对盒外点用 $0\le K\le K_b$。于是 $\max_{i,j\in A}|K_{ij}-K_b(i,j)|\le Cq$。由 (4)、(14) 及[平方输运 (9)](score.md#四全自旋的平方输运)即得两项估计。

现在去掉 (1)、(2) 的外场秩限制。在一般 Gibbs 规格下，对第一行只须分别处理每对 $i,j$。取 $D$ 为以这两点为中心、半径 $\lfloor\min(R/2,N^{2/5})\rfloor$ 的两个格球的并，给定外部。场方向数不超过 $C N^{4/5}$，故 $N$ 充分大时可用上面的估计，半径缩短不改误差阶。对 (2) 使用以 $A$ 的每点为中心的这些球的并，$N$ 的起始值这时可依赖点数。条件估计一致，混合后仍成立，例如用相同目标的平方输运联合凸性。小半径和剩余有限个 $N$ 用有界性。无场自由图直接使用整个 $D$，不必作这一步。
