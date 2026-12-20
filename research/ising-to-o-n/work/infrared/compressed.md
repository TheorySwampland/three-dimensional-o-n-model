# 星图上的逆导数与压缩对角阵

取任意实 $k=\alpha\ge1$，$n\ge1$，各 $a_i>0$，写
$$
 A=\mathbf1\mathbf1^\top+\operatorname{diag}(a_i/k),\qquad
 M=\nabla\log\operatorname{per}_k A,\quad P=M^{-1},\quad
 R=M\mathbf1,\quad Q_0=Q_A(\mathbf1).
$$
按[径向判据](radial-sign.md#积和式的逆导数)的约定，$M$ 对有向元独立微分，$Q_0=RR^\top/k-\partial_{\mathbf1\mathbf1^\top} M$。定义
$$
       Z=P+A/k,\qquad Y=P Q_0 P=\partial_{\mathbf1\mathbf1^\top}Z .
$$
则
$$
 \boxed{\quad
        Z_{ij}<0\quad(i\ne j),\qquad
        (Y R)_i>0\quad(1\le i\le n).
       \quad}                                                         \tag{1}
$$
第一个结论说明 $Z$ 和 $P$ 都是正定 $M$ 矩阵。特别地，对于各点标记一次的 $N=2k$ 分量高斯场，记 $K_{ij}=\langle X_i\cdot X_j\rangle/N$，则
$$
       (K^{-1})_{ij}\le(A^{-1})_{ij}
                             \qquad\text{逐项成立}.
$$
事实上 $K=A+A M A/k$ 由高斯二点微分得到，故 $K^{-1}=A^{-1}-Z^{-1}/k$，而 $Z^{-1}$ 逐项非负。上述结论允许任意正对角合同，只需把公共方向随协方差一起变换。第二条是有符号判据的行检验，还没有由 (1) 推出 $Y$ 本身的非对角元符号。

## 一个压缩算子

使用[星图径向变换](star-positive.md)的 $m,B,L,t_i,\rho$。具体地，
$$
 \begin{aligned}
  \mu(dz)&\propto z^{k-1}e^{-z}\prod_i(z+a_i)\,dz,\qquad
  m=\mu(z),\quad B=\operatorname{Var}_\mu(z)/m^2,\quad L=1/k-B,\\
  R(t)&=\mu\left(\frac z{z+mt}\right),\quad
  t_i=a_i/m,\quad R_i=R(t_i),\quad
  \frac1{R(t)}=1+t+\int_{(0,\infty)}\frac{t}{x+t}\,d\rho(x).
 \end{aligned}
$$
$\rho$ 正且总质量为 $B$。记 $V=\operatorname{diag}(R)$ 及
$$
    s=\sum_i R_i=m-k,\quad
    u_x(i)=\frac1{x+t_i},\quad S_x=\sum_i R_i u_x(i),\quad
    d\nu(x)=x S_x\,d\rho(x),\quad H(z)=\int\frac{d\nu(x)}{x+z}.
$$
由[公共方向与积分恒等式](star-positive.md#公共方向消元)，
$$
 \int d\nu=kL>0,\qquad H(0)<1,\qquad
   Q_0\mathbf1=m V(L\mathbf1+b),\quad b=\int u_x\,d\nu(x)/S_x.         \tag{2}
$$
这里 $H(0)<1$ 是所引证明末节的 $\int (k+\sum_i R_i(x-1)/(x+t_i))\,d\rho>0$，因为前两项 $kB+\int d\nu=1$。

在 $\ell^2(R)$ 中工作，标量积为 $v^\top V w$。令 $\Pi$ 为到常数正交补的投影，$D$ 为在该补空间上压缩的对角阵 $\Pi\operatorname{diag}(t_i)\Pi$。对只定义在补空间的算子，写 $\Pi B\Pi$ 表示按零延拓到常数方向。直接解逆矩阵，得到
$$
       T_x=\Pi(D+xI)^{-1}\Pi=
         \operatorname{diag}(u_x)-\frac{u_x u_x^\top V}{S_x}.         \tag{3}
$$
右边作用于任意向量都得到零均值向量，乘 $\operatorname{diag}(t_i+x)$ 后仅相差常数，故确为该逆算子。

以下是压缩对角阵的作用，
$$
    \mathcal T=m V^{-1}\left(M-\frac{RR^\top}{m}\right)
                 = kI-\Pi H(D)\Pi.                                    \tag{4}
$$
当 $t_i\ne t_j$ 时，由[径向矩阵公式](radial-star.md#径向随机变量)，
$$
 \frac{m M_{ij}}{R_iR_j}
  =\frac{1/R(t_j)-1/R(t_i)}{t_j-t_i}
  =1+\int x u_x(i)u_x(j)\,d\rho(x).
$$
相等时取连续极限。由 (3) 立即得 (4) 的非对角元相同，且两边行和都是 $k$，故矩阵相等。

## 逆函数仍由正测度给出

存在 $(0,\infty)$ 上的有限正测度 $\omega$ 使得
$$
    \widehat H(z)=\frac{H(z)}{k-H(z)}
            =\int\frac{d\omega(x)}{x+z},\qquad \int d\omega=L.         \tag{5}
$$
先取 $\nu$ 有有限支撑且 $H(0)<k$。$H$ 在每个实极点之间严格递减，从正无穷到负无穷，在最右极点至零之间从正无穷降至 $H(0)$。因此 $k-H$ 所有零点都是负实单根，且 $\widehat H$ 在各零点的留数为 $-k/H'>0$。比较无穷远处 $1/z$ 的系数给出总质量 $\nu((0,\infty))/k$。

一般取有限原子测度逼近，保持总质量，且 $H(z)$ 对每个 $z\ge0$ 收敛。例如对归一化的 $\nu$ 下的 $1/x$ 取逐次有限分割的条件均值，收敛于 $L^1$。对相应 $\omega$ 在 $[0,\infty]$ 上取弱收敛子列。正 $z$ 下 (5) 的分式表示保持，令 $z\downarrow0$，因 $H(0)<k$ 排除原点质量。又 $z\widehat H(z)\to L$ 当 $z\to\infty$，故无穷远也没有质量。这就证明 (5)。

## 还原矩阵与行

由 (4)、(5) 及 $P R=\mathbf1$，秩一求逆给
$$
      \left(P+\frac{\mathbf1\mathbf1^\top}{k}\right)V
         =m\mathcal T^{-1}
         =\frac{m}{k}\left(I+\int T_x\,d\omega(x)\right).
$$
因此对 $i\ne j$，
$$
       Z_{ij}=-\frac{m}{k}\int\frac{u_x(i)u_x(j)}{S_x}\,d\omega(x)<0 .
                                                                         \tag{6}
$$
还可读出 $P V$ 在常数方向为恒等，在常数正交补为 $m(kI-H(D))^{-1}$。

记 $v=\Pi(t_i)_i$。由 (3) 得到 $T_x v=\mathbf1-s u_x/S_x$，故 (2) 中的 $b$ 满足
$$
        b=\frac{kL}{s}\mathbf1-\frac1s H(D)v .
$$
于是
$$
 \begin{aligned}
 Y R&=P Q_0\mathbf1
       =m P V(L\mathbf1+b)
       =\frac{m^2}{s}\left(L\mathbf1-\widehat H(D)v\right)\\
    &=m^2\int\frac{u_x}{S_x}\,d\omega(x)>0.                             \tag{7}
 \end{aligned}
$$
这给出 (1) 的两项结论。特别地，(6)、(7) 中的正测度完全相同。

## 高温幂级数的一处限制

若在精度上从独立行开始增边，不能直接对 $-Z_{ij}$ 关于强度的 Taylor 系数逐项证正。举例取 $n=8$、$k=3/2$、$J=\mathbf1\mathbf1^\top-I$，
$$
                   A(t)=(I-tJ)^{-1},\qquad 0\le t<1/7 .
$$
则
$$
                [t^{16}](-Z_{12}(t))
                            =-17291452914272670280/4782969 .
$$
该系数可用下列一元递推直接求得。令 $s=1-7t$，则 $A(t)=(I+(t/s)\mathbf1\mathbf1^\top)/(1+t)$。对标准形状 $k$ 的 Gamma 变量 $z$ 取 $p_j=\mathbb E(ks+tz)^j$。分部积分得
$$
   p_0=1,\quad p_1=k(s+t),\qquad
   p_{j+1}=(ks+t(k+j))p_j-jtks\,p_{j-1}.
$$
记 $d=ks\,p_7,\ r=s(p_8-d)/t,\ h=(8d-r)/7$。对 $I+(t/s)\mathbf1\mathbf1^\top$ 的 $M$，对角元为 $d/p_8$，由行齐次性行和为 $r/p_8$，在零和空间的特征值为 $h/p_8$。所以
$$
      -Z_{12}(t)
       =-\frac{p_8}{8(1+t)}\left(\frac1r-\frac1h\right)
                                      -\frac{t}{k s(1+t)}.
$$
将右端除到十六次即得上述值。对每个固定 $0<t<1/7$，这仍是星图，故由 (6) 有 $-Z_{12}(t)>0$。
