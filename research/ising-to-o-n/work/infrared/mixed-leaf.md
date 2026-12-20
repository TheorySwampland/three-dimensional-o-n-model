# 不同叶权的两个正源

沿用[径向判据](radial-sign.md)中积和式的一阶导数 $M$ 和矩阵 $Q_A$。取任意实 $k=\alpha\ge3/2$、任意有限阶和任意 $\sigma_i>0$。记
$$
       A=\mathbf1\mathbf1^\top+\operatorname{diag}(\sigma_i),\qquad
       c=1+1/k,\qquad p=\operatorname{per}_k A .
$$
极化后的核为
$$
 Q_A(U,V)=\frac{MUV^\top M+MVU^\top M}{2k}
                          -\partial_{(UV^\top+VU^\top)/2} M .
$$
本页证明，若 $d,f$ 逐项非负，则
$$
 \boxed{\qquad Q_A(Ad,Af)\succeq c M\operatorname{diag}(\sigma_i^2 d_i f_i)M .\qquad} \tag{1}
$$
测试列可以任意变号。由正对角合同，对 $A=uu^\top+\operatorname{diag}(\sigma_i)$、$u_i>0$ 仍有 (1)。这把[等方差星图](mixed-star.md)的两源比较推广到不同叶权，代价是对 $k$ 增加下限。最后一步用[三阶矩阵的有理多项式展开](mixed_leaf.py)，阶数与叶点数无关。

令 $u_i=A e_i$，固定任意实列 $w$，对任意对称矩阵 $B$ 写 $B[w]=w^\top B w$，记 $r_i=(Mw)_i$。只需分别证明
$$
   Q_A(u_i)[w]\ge c\sigma_i^2 r_i^2,\qquad
   Q_A(u_i,u_j)[w]\ge0\quad(i\ne j).                                  \tag{2}
$$

## 公共方向的余量

记 $a_i=k\sigma_i$，以 $\mu$ 表示[径向律](radial-star.md#径向随机变量)
$$
   \mu(dz)\propto z^{k-1} e^{-z}\prod_i(z+a_i)\,dz,\qquad
    m_*=\mu(z),\quad l_i=(z+a_i)^{-1},\quad p_i=z l_i .
$$
用 $B_{ii}(z)=k l_i$、$B_{ij}(z)=z l_i l_j$ 于 $i\ne j$，有
$$
    M=\mu(B),\quad D_i=M_{ii},\quad R_i=(M\mathbf1)_i=\mu(p_i),\quad
    Q_0=Q_A(\mathbf1)=RR^\top/k-\operatorname{Cov}_\mu(z,B).
$$
$Q_0$ 及任意删标子图的公共方向核均半正定，见[星图公共方向](star-positive.md)。以 $M_{-i}$ 表示删去 $i$ 后的对数导数，按零补回，由[一阶余子式的 Schur 补](../dimer-hit/cubic/minor.md#一阶余子式的-schur-补)，
$$
       C_i=M_{-i}[w]-M[w]+r_i^2/D_i\ge0 .
$$
确切地说 $C_i=(D_i/k)Q_{A_{-i}}(\mathbf1)[w_{-i}]$。令
$$
    \zeta=R^\top w,\quad h_i=w_i+\zeta/k-\sigma_i r_i,
       \quad x_i=r_i/(k-R_i),\quad q_i=(Q_0 w)_i .
$$
把 $e_i e_i^\top$ 记为 $E_i$。对角元的仿射性及正对角合同分别给
$$
   \partial_{E_i} M=D_i(M_{-i}-M),\qquad
   \partial_{e_i\mathbf1^\top+\mathbf1e_i^\top} M
        =-E_iM-ME_i-2\sigma_i\partial_{E_i}M .
$$
代入极化式得
$$
\begin{aligned}
 Q_A(u_i)[w]-c\sigma_i^2r_i^2
   &=Q_0[w]+2\sigma_i h_i r_i+\sigma_i^2 D_i C_i,\\
 Q_A(u_i,u_j)[w]
   &=Q_0[w]+\sigma_i h_i r_i+\sigma_j h_j r_j
          +\sigma_i^2D_i C_i+\sigma_j^2 D_j C_j
          +\sigma_i\sigma_j Q_A(e_i,e_j)[w]\quad (i\ne j).
\end{aligned}                                                         \tag{3}
$$

我们对首三项保留一个平方项。由 $B$ 的各行表达式，
$k h_i=\mu(z B_{i\cdot}w)+R_i w_i$，因而
$$
         (k-R_i)h_i=(m_*+\sigma_i R_i)r_i-q_i .                        \tag{4}
$$
又有
$$
       (Q_0)_{ii}=R_i^2/k+\operatorname{Cov}_\mu(z,p_i)/\sigma_i
                      \le c R_i^2\le c.
$$
事实上删去 $i$ 后的径向均值、方差记为 $m_-,v_-$，则
$R_i=m_-/(a_i+m_-)$，$\operatorname{Cov}_\mu(z,p_i)=a_i v_-/(a_i+m_-)^2$，
而 $v_-\le m_-^2/k$ 由[径向矩的比较](radial-star.md#同时平移全部叶点)得到。另有
$$
\begin{aligned}
 (k-R_i)(m_*+\sigma_i R_i)-\sigma_i (Q_0)_{ii}
   &=(k-1)m_*+2a_i R_i-c\sigma_i R_i^2\ge(k-1)m_* ,
\end{aligned}
$$
这里直接用了 $\mu(z p_i)=m_*-a_i R_i$。

由 $|\sigma_i x_i q_i|\le Q_0[w]/4+\sigma_i^2 x_i^2 (Q_0)_{ii}$，在 (4) 对 $i,j$ 各用一次，剩余的 $Q_0[w]/2$ 由 $|q_i|\le\sqrt{c Q_0[w]}$ 再估，得
$$
\begin{aligned}
 Q_0[w]+\sigma_i h_i r_i+\sigma_j h_j r_j
    &\ge (k-1)m_*(\sigma_i x_i^2+\sigma_j x_j^2)
         +\frac{k(k-1)^2}{8(k+1)}
           \left(\frac{q_i}{k-R_i}-\frac{q_j}{k-R_j}\right)^2 .
\end{aligned}                                                         \tag{5}
$$
这里允许 $i=j$，故 (3) 第一式已给出 (2) 第一式。以下固定 $i\ne j$。

## 同时删除两个叶点

记 $S$ 为其余指标，子图相应量用下标 $S$，向量和矩阵均按零补全。置
$$
\begin{aligned}
 m&=\mu_S(z),\quad V=\operatorname{Var}_{\mu_S}z,\quad
 \gamma=\mu_S((z-m)^3)/V,\\
 Q_S&=Q_{A_{SS}}(\mathbf1),\quad q_S=Q_S[w],\quad
 L=\mathbf1^\top Q_S w,\quad \zeta_S=R_S^\top w,\\
 A_0&=m+a_i,\quad B_0=m+a_j,\quad P_0=A_0 B_0+V=p/p(A_{SS}),\\
 Y_i&=w_i+\zeta_S/k,\qquad Y_j=w_j+\zeta_S/k.
\end{aligned}
$$
若 $S$ 为空，$\mu_S$ 是形状 $k$ 的标准 Gamma 律，$Q_S,M_S,R_S$ 为零。由[公共方向公式](gamma-star.md#消去公共方向)及 $Q_S\succeq0$，
$$
  L^2\le (m^2/k-V) q_S,\qquad q_S\ge k L^2/m^2.
$$

将两因子加回，得到
$$
\begin{gathered}
  m_*=m+V(A_0+B_0+\gamma)/P_0,\qquad
  D_i=k B_0/P_0,\quad R_i=(m B_0+V)/P_0,\\
  D_j=k A_0/P_0,\quad R_j=(m A_0+V)/P_0,\\
  \begin{pmatrix} kB_0&m\\m&kA_0\end{pmatrix}
   \binom{Y_i}{Y_j}=P_0\binom{r_i}{r_j}+L\binom11 .                   \tag{6}
\end{gathered}
$$
末式由 $P_0 r_i=k B_0 w_i+m w_j+
\mu_S(z(z+a_j)\sum_{s\in S}w_s l_s)$ 及
$L=c m\zeta_S-\mu_S(z^2\sum_{s\in S}w_s l_s)$ 得到。再由 (4)，
$$
     \frac{q_i}{k-R_i}-\frac{q_j}{k-R_j}
             =(m_*+a_i)x_i-(m_*+a_j)x_j-Y_i+Y_j .                    \tag{7}
$$

对最后一项需要一个混合微分公式，
$$
 Q_A(e_i,e_j)[w]=\frac{r_i r_j}{k}
       +\frac{q_S-kY_iY_j+m(M[w]-M_S[w])}{P_0}.                      \tag{8}
$$
写 $\partial_{ij}=\partial_{(e_i e_j^\top+e_j e_i^\top)/2}$，则
$\partial_{ij}p=m p(A_{SS})$。先取 $2k$ 为正整数，将 $p$ 写为高斯矩
$\mathbb E\prod_l(|X_l|^2/2)$。$\partial_{ij}$ 把 $i,j$ 两个因子换为 $X_i\cdot X_j/2$。再沿 $ww^\top$ 微分，按两次空间导数中有几次作用在这个点积上分开，得到
$$
   \frac{\partial_{ww^\top}\partial_{ij}p}{p(A_{SS})}
      =\mu_S(z B_S(z)[w])+(w_i+w_j)\zeta_S+k w_iw_j
      =m M_S[w]-q_S+kY_iY_j .
$$
第一项是给定共同高斯坐标 $G$ 时先取 $X_i\cdot X_j/2$ 的条件均值 $z=|G|^2/2$，第二项用 $\mu_S(z l_s)=(R_S)_s$。固定 $\sigma$ 后两边都是 $k$ 的有理函数，故结论对实 $k$ 成立。改为对数微分即得 (8)。

只加回 $j$ 时，一阶余子式的 Schur 补公式给
$$
   M_{-i}[w]=M_S[w]+(kY_j^2-q_S)/B_0 .
$$
所以
$$
 M[w]-M_S[w]=-C_i+\frac{kY_j^2-q_S}{B_0}+\frac{r_i^2}{D_i}
             =-C_j+\frac{kY_i^2-q_S}{A_0}+\frac{r_j^2}{D_j}.          \tag{9}
$$
将 (9) 的两个表达式分别乘 $\lambda=a_i/(a_i+a_j)$ 和 $1-\lambda$ 后相加，代入 (8)、(3)。此时 $C_i$ 的系数为
$\sigma_i^2 D_i-\sigma_i\sigma_j m\lambda/P_0\ge0$，因为 $m a_j/(a_i+a_j)\le k B_0$。$C_j$ 同理。丢掉这两项后，(8) 分子里 $q_S$ 的系数为
$1-m(\lambda/B_0+(1-\lambda)/A_0)\ge0$，故还可用 $kL^2/m^2$ 代替 $q_S$。

## 三阶矩阵

交换 $i,j$ 使 $a_i\le a_j$。取无量纲变量
$$
   a=a_i/m,\qquad b=a_j/m,\qquad v=V/m^2,\qquad h=\gamma/m .
$$
则
$$
       0<a\le b,\qquad 0<v\le1/k,\qquad 0\le h\le 2v.                \tag{10}
$$
末式由[Gamma 矩的相邻比](gamma-star.md#gamma-矩的相邻比)得到。具体地，记径向形状从 $k$ 改为 $t$ 时的均值为 $m_t$，令 $\delta_t=m_{t+1}-m_t$，则 $V=m\delta_k$ 且
$\gamma=2\delta_k-(m+\delta_k)(\delta_k-\delta_{k+1})/\delta_k$。$\delta_t$ 递减，$\gamma\ge0$ 来自该节的二阶正交多项式。

本节用 $A,B$ 作标量，置
$$
\begin{aligned}
 A&=1+a,\quad B=1+b,\quad P=AB+v,\qquad G=k^2AB-1,\\
 C&=kP-B-v,\quad D=kP-A-v,\quad H=(a+b)AB,\qquad
 T=1+v(A+B+h)/P .
\end{aligned}
$$
令 $x=m x_i,\ y=m x_j,\ z=L/m$。由 (6)，$m_*=m T$，$m r_i=C x/P$，$m r_j=D y/P$，且
$$
  Y_i=\frac{k A C x-Dy+(kA-1)z}{G},\qquad
  Y_j=\frac{-C x+k B D y+(kB-1)z}{G}.
$$
代入 (5)、(7) 及 (8)、(9) 的下界，得 $Q_A(u_i,u_j)[w]$ 不小于以下三变量二次型
$$
\begin{aligned}
 \mathcal L(x,y,z)
    &=\frac{k-1}{k}T(a x^2+b y^2)
      +\frac{k(k-1)^2}{8(k+1)}
           \left((a+T)x-(b+T)y-Y_i+Y_j\right)^2\\
    &\quad+\frac{ab}{kP}\left[
       \left(1-\frac{aA+bB}{H}\right)z^2
          +\frac{aA}{H}Y_j^2+\frac{bB}{H}Y_i^2-Y_iY_j\right.\\
    &\hspace{36mm}\left.
         +\frac1{k^2P}\left(CDxy+\frac{aA}{H}C^2 x^2
                                        +\frac{bB}{H}D^2 y^2\right)
       \right].                                                       \tag{11}
\end{aligned}
$$

为证 (11) 非负，取 $8k^3(k+1)P^2G^2H\,\mathcal L$ 的对称矩阵。代入 $k=3/2+t$、$b=a+d$。每个顺序主子式 $F$ 均为 $(a,d,v,h,t)$ 的有理系数多项式。记 $p_F=\deg_v F,\ q_F=\deg_h F$，作替换
$$
   v=\frac{\xi}{k(1+\xi)},\qquad h=\frac{2v\eta}{1+\eta}
$$
并乘 $[k(1+\xi)]^{p_F+q_F}(1+\eta)^{q_F}$。对三个顺序主子式，上述结果均非零，且各项系数全正。可用[有理展开程序](mixed_leaf.py)核对，各项数如下。

| 顺序主子式阶数 | 替换前各变量次数 | 替换后非零项数 |
|---:|---|---:|
| 1 | $(12,6,4,2,10)$ | 21471 |
| 2 | $(24,13,7,3,18)$ | 299480 |
| 3 | $(35,19,8,3,25)$ | 839920 |

因此所有变量严格正时该矩阵正定。再由连续性包括 $k=3/2$、$a=b$、$v=1/k$ 及 $h=0,2v$ 等边界，得到 (10) 范围内的半正定性，从而证明 (2)、(1)。

## 适用范围

在[平方标记的高斯表示](../dimer-hit/cubic/minor.md#抵消自由高斯项)中，若标记行的协方差有本页形式，则 (1) 给出任意两非负窗口 $d,f$ 与任意有符号窗口 $w$ 的上界
$$
 \operatorname{Cov}_S(X_d\cdot X_f,|X_w|^2)
      \le \frac2N\,\mathbb E_S(X_d\cdot X_w)\,
                     \mathbb E_S(X_f\cdot X_w).
$$
这是对该文 (2) 的第一个窗口极化。未标记行可保留，因为全图非负窗口经高斯回归到标记行后仍非负。取 $f=d$ 还可用[最小值原理](radial-sign.md#只需两点的正交差)得平方半径正关联。证明允许不同的独立叶权，仍只含一个共同高斯坐标，不能由此处理一般多层树或任意图上的重复标记。
