# 两个端场方向的独立符号平均

## 结论

在[两个不同平面的端场](../infrared/hodge.md#两个不同平面的整体旋转)下，给所有 $T,U$ 分量分别重新抽独立公平符号。此举不改变 $Y$ 二点或端点的 $Y$ 读数。在新的光滑球面律中，两个端点 $Y$ 读数的负一阶范数都能按**中段一阶磁化**控制。代价是势中多出两个非局部项。它们各自只用一种分量，在两组不同旋转的混合导数中同时消失。

下文给出三项有限图公式。

* 式 (3) 是完整球面上的速度上界，可只使用不改变另一个端场坐标的旋转。
* 式 (5) 将[球面输运的分层比较](../infrared/hodge.md#分开两段的截断)中的全部非局部误差写成两个条件 Ising 的响应。
* 式 (7) 在两侧改用不同旋转，去掉非局部 Hessian，留下势函数的混合二阶导数。两种写法都没有证明固定中心的收敛。

## 一　符号平均后的速度

取有限球面铁磁图 $\Lambda$，$N\ge 4$，$X,T,U,Y$ 是四根正交单位轴。轴名也表示自旋在该方向的坐标。各点外场为
$$
         H_i^X X + b L_i T+b R_i U,\qquad b>0,\quad L_i,R_i\ge0 .
$$
$H_i^X$ 任意，另有垂直这四轴的场也允许。取
$$
 P=L\cdot Y,\qquad Q=R\cdot Y,\qquad K_{ij}=\mathbb E Y_iY_j,\qquad
     u=KL,\quad v=KR,\quad\gamma=\mathbb E P Q .
$$
原图整体旋转给 $\mathbb E T_i=b u_i,\ \mathbb E U_i=b v_i$。用 $\mu$ 表示独立公平重抽 $T,U$ 符号后的律。对任意实向量 $r$ 置
$$
 Z_T(r)=2^{-|\Lambda|}\sum_{\sigma\in\{\pm1\}^{\Lambda}}
  \exp\left(\sum_{\{i,j\}} J_{ij} r_i r_j\sigma_i\sigma_j
                         +b\sum_i L_i r_i\sigma_i\right),\qquad
       m_i^T(r)=\langle \sigma_i\rangle_r .
$$
$Z_U,m^U$ 用 $R$ 替代 $L$。$r_i$ **允许有符号**。$Z_T$ 对每个变量均为偶函数，$m_i^T$ 仅在 $r_i$ 上奇，其它变量上偶。用 $w_i$ 表示自旋在 $T,U$ 两轴外的投影，$\mu$ 相对于原球面乘积先验的势 $V$ 取密度正比于 $e^{-V}$ 的约定，则
$$
  V=-\sum_{\{i,j\}}J_{ij}w_i\cdot w_j-\sum_i H_i^X X_i
                         -\log Z_T(T)-\log Z_U(U).                   \tag{1}
$$
这里省略允许的其它单点场。所有函数在完整球面上光滑。特别地不必在 $T_i=0$ 或 $U_i=0$ 取边界条件。

记 $D_i^{TY}$ 为在 $i$ 处 $D_i^{TY}Y_i=T_i,\ D_i^{TY}T_i=-Y_i$ 的旋转微分。则对任意光滑函数 $\phi$，
$$
          b\,\mu(P\phi)=\mu\sum_i m_i^T(T)D_i^{TY}\phi.               \tag{2}
$$
事实上先把 $\phi$ 在两组符号上平均，左侧不变。右侧也不变，因为本点的符号翻转与旋转微分反对易，正好抵消 $m_i^T$ 的奇性。对符号不变的测试，在原图上整体转动 $T,Y$ 并分部积分，再给定两组振幅和其余坐标，对 $T$ 的符号求条件均值，即得 (2)。$Q$ 的式子使用 $m_i^U(U)D_i^{UY}$。

设 $B$ 为没有 $T,U$ 场的一组点，其上场和入射耦合总强度均有固定上界。在 $B$ 上
$$
         \mu[(m_i^T)^2]\le C b u_i,\qquad
         \mu[(m_i^U)^2]\le C b v_i .
$$
确实用绝对振幅输入时，$0\le m_i^T\le1$，且给定其余振幅，$m_i^T$ 是 $|T_i|$ 的不减函数，由铁磁 Ising 的两条 Griffiths 不等式得到。给定其余振幅后 $|T_i|$ 的均值有统一正下界，由球面单点条件律的密度下界即可。因此
$\mu|m_i^T|\le C\mu(T_i m_i^T)=C b u_i$。$U$ 同理。

给每点正速率 $\lambda_i$，在 $B$ 上取一，其余点可任意大。记 $d_i$ 为该点所有不涉及 $U$ 的坐标平面旋转组成的向量，$e_i$ 为所有不涉及 $T$ 的相应向量。每对轴只取一种方向。由 (2) 和 Cauchy，
$$
 \boxed{\quad
 \begin{aligned}
  |\mu(P\phi)|^2 &\le M_T\sum_i\lambda_i\mu|d_i\phi|^2,
     & M_T&=\frac Cb\sum_{i\in B}u_i+
                         \frac1{b^2}\sum_{i\notin B}\lambda_i^{-1},\\
  |\mu(Q\phi)|^2 &\le M_U\sum_i\lambda_i\mu|e_i\phi|^2,
     & M_U&=\frac Cb\sum_{i\in B}v_i+
                         \frac1{b^2}\sum_{i\notin B}\lambda_i^{-1}.
 \end{aligned}\quad}                                                   \tag{3}
$$
用全部球面梯度也成立，因为全部坐标平面旋转的平方和就是球面梯度模方。这个做法保留了外面的所有有限层，靠较大速率使它们在速度上界中代价任意小。若直接先对外部积分，所得势无需保留 (1) 中的两项分离。

## 二　完整梯度的误差

令 $D$ 为全部球面外微分，采用每点缩放 $\sqrt{\lambda_i}$ 的正交标架表示一阶形式。$D_i\phi=\sqrt{\lambda_i}\nabla_i\phi$。伴随一律在 $\mu$ 中取。设
$$
      D^*D\psi=P,\qquad D^*D\eta=Q,\qquad
                 \alpha=D\psi,\quad\delta=D\eta .
$$
各取均值零解。它们由紧连通流形上的椭圆理论存在且光滑。由 (3) 得 $\|\alpha\|_2^2\le M_T,\ \|\delta\|_2^2\le M_U$。用 $\mathcal H$ 记一阶形式上的加权 Hodge 算子。对不同点 $i,j$，它的非对角块是
$\sqrt{\lambda_i\lambda_j}\nabla_i\nabla_j V$，由[Hodge 算子的局部公式](../infrared/hodge.md#分开两段的截断)得到。将这部分拆为 (1) 前两项给出的局部块与矩阵 $K_0$，后者对角块取零，其余块为
$$
 (K_0)_{ij}= -\sqrt{\lambda_i\lambda_j}
   \sum_{A=T,U} \big(\partial_i\partial_j\log Z_A\big)(A)\,
                       \nabla_i A_i\otimes\nabla_j A_j .
                                                                         \tag{4}
$$
右侧的偏导针对输入 $r$。例如对 $T$ 项，设
$H_i^\sigma=\sigma_i(bL_i+\sum_k J_{ik} r_k\sigma_k)$，则
$\partial_i\partial_j\log Z_T=J_{ij}\langle\sigma_i\sigma_j\rangle_r+
\operatorname{Cov}_r(H_i^\sigma,H_j^\sigma)$。

设层间作用只接相邻层，$L$ 在左、$R$ 在右。取逐层函数 $f$ 从零上升至一、$g$ 从一降至零，两个过渡均在中段 $B$，$f$ 的全部变化边在 $g$ 的之前且不共用层。视 $f,g$ 为一阶形式的乘法算子。对 $\xi=\alpha,\delta$ 记
$$
  E_0(f,\xi)=-\tfrac12\sum_{i,j}(f_i-f_j)^2\,
                              \langle\xi_i,(K_0)_{ij}\xi_j\rangle ,
$$
内积含 $\mu$ 期望。设中段长度与 $n$ 同阶，斜率至多 $C/n$，每点到邻层的耦合总强度有界。则
$$
 \boxed{\quad
 \begin{aligned}
 \gamma={}&\langle\mathcal H^{1/2} f\alpha,\mathcal H^{1/2} g\delta\rangle
                 +\langle[K_0,f]\alpha,(1-g)\delta\rangle ,\\
 \|\mathcal H^{1/2} f\alpha\|_2^2
       &\le C M_T/n^2+E_0(f,\alpha),\\
 \|\mathcal H^{1/2} g\delta\|_2^2
       &\le C M_U/n^2+E_0(g,\delta).
 \end{aligned}\quad}                                                   \tag{5}
$$
这里 $[K_0,f]=K_0 f-f K_0$。确实 $\mathcal H\alpha=DP,\ \mathcal H\delta=DQ$，$f DP=0,\ f DQ=DQ$，故
$\gamma=\langle\mathcal H f\alpha,\delta\rangle$。又
$\mathcal H f\alpha=[\mathcal H,f]\alpha$，局部块的交换子在 $g\ne1$ 处消失，得到第一式。把 $\langle f\alpha,\mathcal H f\alpha\rangle$ 减去零项 $\langle f^2\alpha,\mathcal H\alpha\rangle$，按不同点对对称化即得到局部项加 $E_0$。局部项只在梯度非零的相邻层出现，两个速率均为一，所以由 $2|a||b|\le |a|^2+|b|^2$ 有所列上界。另一端同理。

若 $m_*=0$ 且固定中心平移异常，在[显著样本](../infrared/hodge.md#两个不同平面的整体旋转)中取外部速率足够大，便有 $M_T+M_U\le C n^2\gamma/b_n$。所以 (5) 的三处 $K_0$ 项不可能同时为 $o(\gamma)$。这里无需控制实际的色不变 Gibbs 律的任意方向输运，只需处理符号平均后两个条件 Ising 势。

## 三　混合导数

重新求两个势函数
$$
      \sum_i\lambda_i d_i^*d_i\,\psi_T=P,\qquad
      \sum_i\lambda_i e_i^*e_i\,\eta_U=Q .
$$
第一式固定整个 $U$ 分量，第二式固定整个 $T$ 分量。各自右侧在相应条件下均值为零，由 $Y$ 的共同反射得到。可取在各轨道上均值为零的光滑解。为说明退化轨道也无问题，在固定构形上作用以 $SO(N-1)^\Lambda$，第一式用保持 $U$ 的群。在群上用相应各旋转生成元和拉回的密度求解，得到紧连通群上的椭圆方程。拉回密度及所有参数导数光滑且有统一正下界（固定有限图）。在加上均值投影使算子可逆后，对参数微分或用椭圆正则性得到解光滑依赖构形。右平移和轨道上解的唯一性保证在群单位元处评价得到所需的全构形光滑解。第二式同理。由 (3)
$$
     \sum_i\lambda_i\mu|d_i\psi_T|^2\le M_T,\qquad
     \sum_i\lambda_i\mu|e_i\eta_U|^2\le M_U .
$$
置
$$
    M_{ij}=\lambda_i\lambda_j
               \langle d_i^*d_i\psi_T,e_j^*e_j\eta_U\rangle .
$$
行和只在右源位置可能非零，列和只在左源位置可能非零，总和为 $\gamma$。对 $i\ne j$，有
$$
 \boxed{\quad
 M_{ij}=\lambda_i\lambda_j\left[
       \langle d_i e_j\psi_T,d_i e_j\eta_U\rangle+
       \sum_{a,c}\mu\{(d_{i,a}\psi_T)
                   (d_{i,a}e_{j,c} V)(e_{j,c}\eta_U)\}
                         \right].
 \quad}                                                               \tag{6}
$$
第二项内 $a,c$ 枚举相应旋转。因为旋转在球面先验下反对称，不同点旋转对易，$[d_{i,a},e_{j,c}^*]=d_{i,a} e_{j,c}V$，分部积分即得。注意
$$
              d_{i,a}e_{j,c}\big(\log Z_T(T)+\log Z_U(U)\big)=0 .
$$
第一项因 $e_{j,c}$ 不动 $T$，第二项因 $d_{i,a}$ 不动 $U$。故跨越不相邻两层的混合项只剩两个势函数的二阶导数。

例如沿用第二节的 $f$，由行和与列和直接得到
$$
 \boxed{\quad
   \left|\gamma-\sum_{i\ne j}(f_i-f_j)\lambda_i\lambda_j
                  \langle d_i e_j\psi_T,d_i e_j\eta_U\rangle\right|
           \le \frac Cn\sqrt{M_T M_U}.
 \quad}                                                               \tag{7}
$$
这里第二项的局部 Hessian 只在过渡处的相邻层出现，可对两侧梯度用 Cauchy。与 (5) 相比，(7) 完全去掉了势的远距离 Hessian，但仅得到一个斜率因子；而且 $i,j$ 对换时 $d_i e_j$ 会变成 $d_j e_i$，不能据二阶导数的对易将所列和当作零。尚缺把混合比较提升到平方距离的估计。
