# 零磁化时正场状态方程的统一幂上界

三维最近邻单位球面铁磁，固定任意 $3\le N<\infty$，$\beta$ 在正紧区间 $J$ 内。场为 $hX$，写 $\nu_{\beta,h}$ 为[正场态](../../continuity/face.md)，$h=0$ 时为沿 $X$ 撤场所得的纯态。取横向坐标 $Y$。记
$$
     M_\beta(h)=\nu_{\beta,h} X_0,\quad m_\beta=M_\beta(0),\qquad
     a_\beta(h)=\nu_{\beta,h}(X_0^2-Y_0^2)=1-N\nu_{\beta,h}Y_0^2 .
$$
以下为研究证明，待复核。

## 结论

令 $\gamma=1/81011,\ \alpha=\gamma/7$。则
$$
 \boxed{\qquad
      m_\beta=0\quad\Longrightarrow\quad
           M_\beta(h)\le C_{N,J}\,h^\alpha
                  \quad(0<h\le1).
        \qquad}                                                       \tag{1}
$$
特别适用于[磁化起点及周期磁化率端点](../../continuity/sphere.md)各自的固定温度。没有假定温度方向的磁化单调性。两点可以位于任意一侧，$0<|\beta'-\beta|\le1$ 时还有
$$
       m_\beta=0\quad\Longrightarrow\quad
             m_{\beta'}\le C_{N,J}|\beta'-\beta|^{\alpha/(1+\alpha)} .
                                                                       \tag{2}
$$

## 一　可见投影的定量比较

固定一个与 $X$ 正交的 $N-2$ 维子空间，在 $k$ 个位置同时取向该空间的投影，记为 $z_D$。取 $G$ 对每一个位置分别为 $1$-Lipschitz，使用欧氏距离。则无须 $m_\beta=0$ 即有
$$
 \boxed{\quad
 \begin{aligned}
 |\nu_{\beta,h} G(z_D)-\nu_{\beta,0}G(z_D)|
       &\le C k^2 h^{\gamma/2}\sqrt{M_\beta(h)},\\
 |\nu_{\beta',0}G(z_D)-\nu_{\beta,0}G(z_D)|
       &\le C k^2 |\beta'-\beta|^{\gamma/2}.
 \end{aligned}
 \quad}                                                               \tag{3}
$$
常数与这 $k$ 点之间的距离无关。比如 $G=Y_0Y_d$ 可以对所有位移 $d$ 同时使用。这里未把投影读数换成全自旋的联合律。

先以 $G(z)+G(-z)$ 的一半换掉 $G$，均值不变。令 $\mu$ 为偶周期立方体 Gibbs 律，$M_\Lambda=\mu X_0$，$V$ 为体积。令 $F$ 为 $G$ 全部平移的和，$\mathcal E$ 为所有无向最近邻边的点积和。对 $h>0$ 有
$$
    V^{-1}\operatorname{Var}_\mu\sum X_i\le M_\Lambda/h,\qquad
    V^{-1}\operatorname{Var}_\mu\mathcal E\le C M_\Lambda/h .
$$
第一式由[纵横比较](../../continuity/real-wick.md#被标记的一条路)及横向行和，第二式为[能量协方差 (2)、(4)](../../os/vector/energy.md#两轴与能量)及[三分量的证明](../../os/vector/qubit.md)。故用平移不变性、Cauchy 和[连通块方差界 (9)](../arm/component.md#四任意偶投影读数)，
$$
  \limsup_{L\to\infty}
      \left(|\partial_h\mu G|+|\partial_\beta\mu G|\right)
       \le C k^2 h^{-1+\gamma/2}\sqrt{M_\beta(h)} .                   \tag{4}
$$
每份有限图还有 $Ck/h$ 的粗界，用投影方差式的质量项就够。故在正场紧区间上或固定正场的变温段上，先积分再送周期极限，可按 (4) 对积分上极限估计。由 $M_\beta$ 随场递增，将场从固定 $h$ 降至零得到 (3) 第一式。在两温度间取 $h=|\beta'-\beta|$，用 (4) 及两次撤场，得到第二式。

## 二　从一个横向平方到磁化

取 $G=Y_0^2/2$。由 (3) 及[单点谐波下界 (4)](modulus.md#二两枚腿都能到达场)，
$$
             M_\beta(h)^4\le a_\beta(h)
                     \le a_\beta(0)+C h^{\gamma/2}\sqrt{M_\beta(h)} .
                                                                       \tag{5}
$$
若 $m_\beta=0$，则唯一平移不变态内部正交不变，$a_\beta(0)=0$。两侧除去 $\sqrt{M_\beta(h)}$ 即得 (1)。这里没有用 $a_\beta(h)$ 随场单调。

令 $p_\beta$ 为每点体压强。由场凸性以及 $|\partial_\beta p_\beta|\le3$ 的割线版本，
$$
       m_{\beta'}\le\frac{p_{\beta'}(h)-p_{\beta'}(0)}h
                    \le M_\beta(h)+6|\beta'-\beta|/h .
$$
选 $h=|\beta'-\beta|^{1/(1+\alpha)}$，得到 (2)。
