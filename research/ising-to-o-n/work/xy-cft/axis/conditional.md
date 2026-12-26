# 在同一个过去半空间内比较三项条件方差

**研究推导，待复核。** 三维零场自由 XY 固定在 $\beta_\chi$。把[两次真整层预测](reverse.md#相同的观测面)的差换为同一侧三项普通条件方差的比较。没有新的谱比值。系数只用一侧线性预测，实际条件化给定整层自旋。三项的有号比较尚待从模型证明。

## 两个随机段长

用 $u_j$、$w_j$ 及[正交残差](current.md#平面的白化与两个正列)。记 $B(z)=(1-z)U(z)=u_0(1-\sum_{j\ge1}w_j z^j)$，$r=\tanh(s/2)$。取相互独立的整数 $L,N$，分布为
$$
 \begin{aligned}
       \Pr(L=j)&=(1-r)r^{j-1} \quad(j\ge1),\\
       \Pr(N=j)&=\frac{u_0(1-r)}{B(r)}
                        \sum_{m\ge0}r^m w_{m+1+j}\quad(j\ge0).
 \end{aligned}                                                       \tag{1}
$$
第二行各项非负，总和为一。也可将 $N$ 理解为一段长度 $T\sim w$ 的剩余长度。先在 $L\le T$ 的条件下抽独立的 $L,T$ 并取 $T-L$，所得边缘正是 $N$ 的分布。下文在使用 $L+N$ 时，要另抽一枚与该 $N$ 独立的 $L$。

对段长 $J$，记
$$
           Z^\pm(J)=\mathbb E_J[M_{\pm J}-M_0].
$$
只对时间位置作平均，磁化按[复平面磁化](current.md#平面的白化与两个正列)单位。设
$$
       c_r=\frac{\sqrt{1-r^2}\,B(r)}{1-r},\qquad
       F=c_r Z^-(L),\qquad G=c_r Z^+(N),
$$
以及
$$
            X=c_r\{r Z^-(L)+r Z^-(N)-(1+r) Z^-(L+N)\}.             \tag{2}
$$
所有不带零平面的净质量都已显式减去。按 $h$ 有界知 $\|M_j-M_0\|\le C\sqrt{|j|}$。$w$ 的尾概率为 $u_j/u_0\lesssim(1+j)^{-2/3}$，据[普通磁化率下界与逆因子估计](current.md#平面的白化与两个正列)，所以 $T$ 以及条件事件概率为正的 $N$ 都有有限平方根矩。上述诸式可取增量 Hilbert 空间中的极限，真实条件期望及其二阶量仍按[有限截面及有限和](plane.md#读数)解释。

## 线性预测和真实条件方差

令 $\vartheta$ 表示关于时间零平面的反射，$\mathcal F_0$ 表示该层全部真实自旋。记
$$
  V(Z)=\mathbb E\operatorname{Var}(Z\mid\mathcal F_0),
  \qquad W=F-G.
$$
复变量的方差用模方。则

* $G$ 是 $F$ 到未来磁化增量 $\{D_j:j\ge0\}$ 闭线性空间的最佳预测，$\|W\|_2=\|X\|_2=1$。
* [几何窗预测](packet.md#三个有界量)满足
$$
 \begin{aligned}
   P(s)&=1-V(X),\\
   D(s)&=\|\mathbb E[W\mid\mathcal F_0]\|_2^2+2V(G),\\
   \boxed{\quad P(s)-D(s)=V(F)-V(X)-V(\vartheta G).\quad}
 \end{aligned}                                                       \tag{3}
$$
右侧三项均只用过去。特别 $V(G)\le1/2$，$V(F)\le1$，对所有 $r$ 一致，不需要平面的普通磁化有有限方差。
* 若右侧一个固定符号的部分在 $ds$ 下可积，就有全格距二点正规变化、无接触纯幂。若仅在一列前缀上有次线性积分上界，亦有非高斯双向复返的纯幂样本。见[单侧预测差判据](reverse.md#从一个方向的符号到全列)。

### 磁化系数

正向残差按 $M_j$ 的系数为 $B$。将[几何窗](packet.md#三个有界量)中 $R_s=\sqrt{1-r^2}\sum_{m\ge0}r^m\epsilon^+_{-m-1}$ 的系数按时间负与非负分开，$-j<0$ 处得到 $\sqrt{1-r^2}\,r^{j-1} B(r)$，$j\ge0$ 处得到 $-\sqrt{1-r^2}\,u_0\sum_{m\ge0} r^m w_{m+1+j}$。总和为零，因此 $R_s=F-G=W$。它与未来每个增量正交，由白化基的正交性可知。又 $G$ 本身是未来增量的组合，故得到最佳线性预测。

写 $\ell(z)=\mathbb E z^L,\ n(z)=\mathbb E z^N$。有
$$
       \ell(z)=\frac{(1-r)z}{1-rz},
       \qquad n(z)=\frac{1-r}{B(r)}
                          \frac{B(r)-B(z)}{z-r}.
$$
因此
$$
 \frac{\sqrt{1-r^2}}{c_r}\frac{B(z)}{1-rz}
    =(1-r)+r\ell(z)+rn(z)-(1+r)\ell(z)n(z).
$$
这正是 (2) 的全体磁化系数，包括 $M_0$。因而 $X=X_s$，$W,X$ 各有平方范数一。由上述平方根矩，系数运算可用绝对求和的磁化差实现。

### 用完整自旋分隔两侧

置 $f=\mathbb E[F\mid\mathcal F_0]$，$g=\mathbb E[G\mid\mathcal F_0]$。真实整层 Markov 性及反射给
$$
     \langle F,G\rangle=\langle f,g\rangle,\quad
     \langle F,\vartheta F\rangle=\|f\|^2,\quad
     \langle G,\vartheta G\rangle=\|g\|^2 .
$$
由 $W$ 的正交性，$\langle f,g\rangle=\|G\|^2$，又 $\langle W,\vartheta F\rangle=0$。因此
$$
 \begin{aligned}
 D(s)&=-\langle W,\vartheta W\rangle
       =\langle F,\vartheta G\rangle-\|g\|^2
       =\|f\|^2-\|g\|^2\\
     &=\|f-g\|^2+2(\|G\|^2-\|g\|^2).
 \end{aligned}
$$
另一方面 $1=\|W\|^2=\|f-g\|^2+V(F)+V(G)$，$V(\vartheta G)=V(G)$。这证明 (3)。

若需只在两点量中书写条件方差，任意有界有限时间窗的双线性形式由
$$
       \mathbb E\operatorname{Cov}(M_{-i}-M_0,M_{-j}-M_0\mid\mathcal F_0)
                     =B_*(i+j)-B_*(|i-j|)
$$
给出，其中 $B_*(n)=\tfrac12\|M_n-M_0\|^2$，见[独立同律长度](duration.md#段长的配对)。该核逐点非负，由层间的真条件预测暴露出分离的反射项。它并不单独决定 (3) 最后一行的符号。
