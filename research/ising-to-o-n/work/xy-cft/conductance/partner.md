# 增场时的角响应电阻与同一端点的开迹份额

**有限图推导，待复核。** 在[两个配对终点](../../lee/partner.md)的双份图上，同时读一层开迹的[单纯形份额](../amplitude/share.md)。从终点质量减去开迹份额以后，与终点质量的协方差只含两点核。对一张只增不减的场表积分，得到角响应电阻扣除逐点的 $1/(h_i m_i)$ 后的比较。误差只用增场前的横向核平方。

## 角响应电阻

有限连通铁磁单位圆图，正边连接全图。给定非空子集 $S$，每个 $i\in S$ 有自己的场角标签，强度 $h_i>0$，其余点零场。记 $X_i=\cos\theta_i,Y_i=\sin\theta_i$。在全部标签角为零时写
$$
  m_i=E X_i,\qquad K_{ij}=E Y_iY_j,\qquad C_{ij}=\operatorname{Cov}(X_i,X_j),
  \qquad M_{ij}=E X_iX_j .
$$
下文的矩阵限于 $S$，$H,D$ 是对角矩阵，对角元为 $h_i,h_im_i$。所有 $m_i$ 严格正，$Kh=m$。对标签角速度表 $f$ 的负对数配分二阶导数为
$$
     f^{\mathsf T} V_h f,\qquad V_h=D-HKH .
$$
这是电导 $h_i h_j K_{ij}$ 的图 Laplace 矩阵。在总和为零的实注入表 $b$ 上记
$$
       R_h(b)=b^{\mathsf T}V_h^+ b,\qquad
       A_h(b)= R_h(b)-\sum_i\frac{b_i^2}{h_i m_i}.
$$
逆号 $+$ 指在常数正交补上求逆。$A_h(b)\ge0$，用 $V_h\preceq D$ 和电阻的变分式
$R_h(b)=\sup_f(2b^{\mathsf T}f-f^{\mathsf T}V_hf)$ 即得。

仍只在 $S$ 上增场，逐点 $k\ge h$。有
$$
 \boxed{\quad
 A_k(b)\le A_h(b)+4\sum_{i,j\in S}
             |b_i b_j|\frac{K_{ij}(h)^2}{m_i(h)^2 m_j(h)^2}.
 \quad}                                                            \tag{1}
$$
比较[角曲率单调性](../../lee/phase/rayleigh.md)，原来的 $R_k(b)\le R_h(b)$ 无需误差。(1) 保留了扣除项的下降，尤其当两点核平方的窗口和较小时有用。

## 一枚场端

沿用[双份展开](../../lee/partner.md#两次独立配对)。角坐标为 $\alpha+\delta,\alpha-\delta$，普通边按 $2J_{ij}\cos\nabla_{ij}\alpha\cos\nabla_{ij}\delta$、场边按 $2h_i\cos\alpha_i\cos\delta_i$ 展开。给定无向编号重数表 $n$，两个角坐标的无向配对条件独立同律。每个顶点把单位份额按均匀单纯形分给全部配对段和一份余量。记 $a$ 为一枚带标号的场端，在一层配对中令 $\gamma(a)$ 为其开迹，$R_{\gamma(a),i}$ 为该迹在 $i$ 处所占的份额。定义
$$
   L_i(a)=E[R_{\gamma(a),i}\mid n],\qquad
   p_i(a)=\Pr\{\gamma(a)\text{ 的另一端位于 }i\mid n\}.
$$
另一端允许与 $a$ 同点，必须是另一枚标号。对固定 $x\in S$ 定义概率期望
$$
  E_x F=\frac{1}{2h_xm_x}E\sum_{a:\,x_a=x} F(n,a),\qquad
  D_i^*=\frac{m_i}{h_i}p_i-L_i .
$$
这里 $D_i^*$ 为随机数。写 $\partial_x=\partial/\partial h_x$，$P_i(f)=K(i,Hf)/m_i$，$p(f)=\sum_j p_j f_j$。有
$$
 \boxed{\begin{aligned}
   E_x D_i^*&=0,\qquad E_x p(f)=P_x(f),\\
   m_x E_x[D_i^* p(f)]&=m_i C_{ix}(f_i-P_i(f)),\\
   m_x E_x[D_i^*D_j^*]
      &=\mathbf1_{i=j}\frac{m_i^2}{h_i}C_{ix}
           + K_{ij}\partial_x C_{ij}- C_{ij}\partial_x K_{ij}.
 \end{aligned}}                                                     \tag{2}
$$

先列未相减的式子。读两个条件均值之积时，使用两套配对各读一项。有
$$
 \begin{aligned}
 m_x E_x p_i&=h_iK_{ix},&
 m_x E_x L_i&=m_i K_{ix},\\
 m_x E_x[p_i p_j]&=\mathbf1_{i=j} h_i C_{ix}- h_i h_j\partial_x K_{ij},\\
 m_x E_x[L_i p_j]&=h_j(C_{ix} K_{ij}-m_i\partial_x K_{ij}),\\
 m_x E_x[L_i L_j]&=K_{ij}\partial_x M_{ij}-M_{ij}\partial_x K_{ij}.
 \end{aligned}                                                       \tag{3}
$$
只含 $p$ 的两式直接是[两次独立配对 (2)](../../lee/partner.md#两次独立配对)，第二矩的对角项来自两层配到同一枚标号。

为读 $L_i$，将 $\delta$ 层 $a$ 端的 $\cos\delta_x$ 换成 $\sin\delta_x$，再插入 $\sin(2\delta_i)$。在实色配对中，后者是矩阵 $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ 收缩的两腿。它们互配的迹为零。若在原配对一段上插入，该段有两种次序，在 $d_i$ 对时各付 $1/[2(d_i+1)]$，合为单段平均份额。只有 $a$ 所在开迹允许一次换色，收缩值为一。故读数正是 $L_i$。同样，只把同层两个不同场端的余弦换成正弦，读它们互配的概率。

现在去掉标号 $a$ 的阶乘。在 $\delta$ 层换成正弦后场边给
$h_x(Y_x-Y'_x)$，撇指独立副本。因此 $m_x E_x L_i$ 等于
$\frac12 E[(Y_x-Y'_x)\sin(\theta_i-\theta'_i)]$，即第一行末式。在 $\alpha$ 层同时读 $p_j$ 时，选另一枚场端，给
$$
   m_x E_x[L_i p_j]
     =\frac{h_j}{2}E[(X'_x-X_x)(Y_j+Y'_j)\sin(\theta_i-\theta'_i)] .
$$
确实 $2\sin\alpha_x\sin\delta_x=X'_x-X_x$。展开右边为
$h_j(M_{ix}K_{ij}-m_i E[X_xY_iY_j])$，得到 (3)。最后在 $\alpha$ 层也读份额，得到
$$
   m_x E_x[L_i L_j]
     =\tfrac12 E[(X'_x-X_x)\sin(\theta_i-\theta'_i)\sin(\theta_j+\theta'_j)]
     =K_{ij} E[X_x X_iX_j]-M_{ij} E[X_xY_iY_j].
$$
两端点或插入位置重合时同样成立。有限图展开绝对收敛。将 $M_{ij}=C_{ij}+m_i m_j$ 代回并相减，得到 (2)。

## 保留平方的微分式

对给定的 $b$，令 $V_h f=b$，故 $f_i-P_i(f)=b_i/(h_i m_i)$。在当前场求
$$
              Z=p(f)-P_x(f)-\sum_i b_i D_i^*/m_i^2 .
$$
有逐场坐标的恒等式
$$
 \boxed{\quad
    \partial_x A_h(b)
       =\sum_{ij}\frac{b_i b_j}{m_i^2m_j^2}
                 (K_{ij}\partial_x C_{ij}-C_{ij}\partial_x K_{ij})
                         -m_x E_x Z^2 .
 \quad}                                                             \tag{4}
$$
事实上，对固定 $f$ 微分，[场角速度公式](../../lee/partner.md#终点位移与曲率)逐根给
$$
  f^{\mathsf T}(\partial_x V_h)f
   =m_x E_x(f_x-p(f))^2
   =m_x(f_x-P_x(f))^2+m_x\operatorname{Var}_x p(f).
$$
也可直接用 (3) 的两个 $p$ 矩核对。用 $\partial_x R_h(b)=-f^{\mathsf T}(\partial_x V_h)f$，扣除项的导数抵消第一项后有
$$
    \partial_x A_h(b)
     =\sum_i \frac{b_i^2 C_{ix}}{h_i m_i^2}-m_x\operatorname{Var}_x p(f).
$$
再将 $Z^2$ 展开，用 (2) 即得 (4)。特别 (4) 最后一项保留了场端的确切方向和份额，无须在变化后的图上重新选择注入表。

## 积分

沿 $h$ 至 $k$ 的直线，记 $F=(m_i m_j)^{-2}$，省略 $K,C$ 的指标 $ij$。由[正场响应比较](../../lee/response.md)有 $0\le C\le K$，且 $K,F$ 均不增。逐对有
$$
 \int F(K\,dC-C\,dK)=[FKC]-\int KC\,dF-2\int FC\,dK .
$$
绝对值至多 $4F(h)K(h)^2$，只用了端点界和两个单调量。对 (4) 的正平方取零下界后逐对代入即为 (1)。实际上对增场的任一逐坐标不减分段光滑曲线，$A_h-A_k$ 与沿途的平方积分
$\sum_x\int m_x E_x Z^2\,d h_x$ 相差至多 (1) 中同一个误差。
