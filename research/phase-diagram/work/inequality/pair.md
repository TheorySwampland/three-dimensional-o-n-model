# 串联中任意多份双线与两份单线

研究推导，待复核。沿用[球谐次数](weyl.md)的记号，$N\ge2$，$\alpha=N/2$，$S=x+y,T=1+xy$，$F_{ab}=S^aT^b$，$*$ 表示两份球面同时卷积。证明
$$
       \boxed{\qquad a+c\le2\quad\Longrightarrow\quad
        F_{ab}*F_{cd}\in\mathbb R_{\ge0}[S,T]\qquad}                 \tag{1}
$$
对 $b,d$ 无限制。这里 $S$ 是单线，$T$ 允许空项及双线。无单线的情形已有[高斯行列式与三个 Beta 变量](weyl.md#另一组封闭计算)。两份单线在同一侧时需要带偏置的符号。

## 高斯读数

取两对单位向量 $(e,e'),(f,f')$，各对的内积为 $x,y$。用独立 $N$ 维标准高斯 $G,H$ 置
$$
       X=e\cdot G,\quad U=e'\cdot G,\qquad
       Y=f\cdot H,\quad V=f'\cdot H,\qquad
       A=X+Y,\quad C=U+V.
$$
在 $p,q$ 的幂级数环中，写
$$
       r=pq,\qquad h=p-q,\qquad Z=1-rT,\qquad
       P=Z^2-h^2-r^2 S^2.
$$
下式分号前后两项分别为 $p,q$ 总次数的偶部及奇部。
$$
\begin{aligned}
 \mathbb E[AC e^{pXY+qUV}]
      &= P^{-3/2}\big[ S(Z+2r)\ ;\ S(p+q)\big],\\
 \mathbb E[A^2 e^{pXY+qUV}]
      &= P^{-3/2}\big[ 2Z+2qhT+q^2 S^2\ ;\ 2h+2qTZ+2rq S^2\big].
\end{aligned}                                                         \tag{2}
$$
确实令 $B=p e f^{\mathsf T}+q e'f'^{\mathsf T}$。两组高斯合并后精度阵的对角块为恒等阵，非对角块为 $-B,-B^{\mathsf T}$，行列式为 $P$。逆矩阵的左上、右上块分别为 $M=(I-BB^{\mathsf T})^{-1}$ 及 $MB$。在 $e,e'$ 所张空间中 $P M=(1-\operatorname{tr}(BB^{\mathsf T}))I+BB^{\mathsf T}$，退化情形用连续性。由此
$$
\begin{aligned}
 P e^{\mathsf T} M e &=1-q^2(1-x^2),&
 P e^{\mathsf T} M e'&=x+pq y(1-x^2),\\
 P e^{\mathsf T} M B f &=p+qxy-pq^2(1-x^2)(1-y^2),&
 P e^{\mathsf T} M B f'&=py+qx .
\end{aligned}
$$
再将 $x,y$ 互换取另一组，得 (2)。

记 $D_N(k)=2^k(\alpha)_k$。在 $p,q$ 总次数为 $2k$ 的偶级数上，令 $R_{ij}$ 把该次项除以 $D_N(k+i)D_N(k+j)$。这里 $i,j$ 非负整数。把 $G,H$ 分别换成均匀球面方向时，(2) 的偶部原为两组高斯各取 $2k+2,2k$ 次或反过来，故用 $R_{10}$。奇部总次数 $2k+1$ 时两组各取 $2k+2$ 次，抽出一次 $p$ 或 $q$ 后用 $R_{11}$。最后乘 $e^{p+q}$ 补上 $1+XY,1+UV$ 中的常数，正好取得 (1) 所需的 $b,d$ 指数生成函数。

因此要证明逐项非负，只需下列两类幂级数。
$$
\begin{aligned}
 & e^{p+q} R_{ij}(Z^\tau P^{-3/2}),
           &&(\tau,i,j)=(1,1,0),(0,2,1),(0,1,1),(0,2,2),           \tag{3}\\
 & e^{p+q}\left[R_{1j}(Z P^{-3/2})+h R_{1+j,1}(P^{-3/2})\right],
           &&j=0,1.                                                  \tag{4}
\end{aligned}
$$
例如第二行 (2) 的两对带 $h$ 的合并项依次给 (4) 的 $j=0$ 及 $j=1$ 两种，倍数分别为 $2,2qT$。其余两项分别给出 $q^2 S^2 R_{21}$ 和 $2rq S^2R_{22}$ 作用于 $P^{-3/2}$，仍须乘 $e^{p+q}$。

## 偶次矩

对 $m,n\ge0$ 固定，$R_{ij}(Z^\tau P^{-3/2})$ 中 $S^{2m} T^n$ 的系数为
$$
      r^{2m+n}\sum_{l\ge0} c_l h^{2l},\qquad
      c_l=\frac{(3/2)_{m+l}(3+2m+2l-\tau)_n}
       {m!l!n! D_N(2m+n+l+i)D_N(2m+n+l+j)} .
$$
先用 $Z^{-3+\tau}(1-(h^2+r^2 S^2)/Z^2)^{-3/2}$ 展开得到。置 $a=m+1+n/2$，$B_0=\alpha+2m+n$。由倍增公式，
$$
   \frac{(2l)!c_l}{c_0}=
   \begin{cases}
     \displaystyle\frac{(1/2)_l}{(m+2)_l}
       \frac{(a+1/2)_l(a+1)_l}{(B_0+i)_l(B_0+j)_l},&\tau=0,\\[6pt]
     \displaystyle\frac{(1/2)_l}{(m+1)_l}
       \frac{(a)_l(a+1/2)_l}{(B_0+i)_l(B_0+j)_l},&\tau=1.
   \end{cases}                                                       \tag{5}
$$
在 (3) 所列各组中，把分母从小到大配给分子，每一比值都是 $[0,1]$ 上一个 Beta 变量的矩，参数相等时取常数一。取各变量独立，乘积开平方再乘独立公平符号，得到 $|W|\le1$，其偶次矩正是 (5)。于是
$$
       e^{p+q}\sum_{l\ge0} c_l h^{2l}
            =c_0\mathbb E e^{(1+W)p+(1-W)q},
$$
逐系数非负，证明 (3)。

## 奇次矩

在 (4) 中以 $\tau=1,i=1$ 的 $c_l$ 为准。记 $b_l$ 为括号内对应的 $S^{2m}T^n r^{2m+n} h^{2l+1}$ 的系数。将上一节的 $c_l$ 公式改取 $\tau=0$ 及相应下标后相除，得
$$
     \frac{(2l+1)b_l}{c_l}
        =\frac{l+1/2}{l+m+1}\frac{l+a}{l+B_0+j}.
$$
取独立变量
$$
   U_1\sim\operatorname{Beta}(1/2,m+1/2),\quad
   U_2\sim\operatorname{Beta}(a,B_0+j-a),\quad
   V_1\sim\operatorname{Beta}(a+1/2,B_0+1/2-a).
$$
仍把第二参数为零解释为常数一。写 $U_0=U_1 U_2$，$Q=U_0 V_1$。则
$$
   \mathbb E Q^l=\frac{(2l)! c_l}{c_0},\qquad
   \mathbb E[Q^l U_0]=\frac{(2l+1)! b_l}{c_0}.                       \tag{6}
$$
所以只需
$$
                     \mathbb E[U_0\mid Q]\le\sqrt Q.                \tag{7}
$$
确实，给定 $Q$ 时让 $W=\pm\sqrt Q$，两种符号的概率选得 $\mathbb E[W\mid Q]=\mathbb E[U_0\mid Q]$。这时 (6) 恰为 $W$ 的全部偶次矩及奇次矩。将两级数相加再乘 $e^{p+q}$ 便仍是上节同一非负表达式。

最后证 (7)。设 $U_0,V_1$ 的密度为 $f,g$。只要 $u^{1/2} f(u)/g(u)$ 在 $(0,1)$ 不增即可。对 $u>v$ 把两种次序配对，就有
$$
   (u-\sqrt{uv}) f(u)g(v)+(v-\sqrt{uv})f(v)g(u)\le0 .
$$
乘任意有界非负函数 $\psi(uv)$ 积分即得所需条件期望。

记 $b=B_0+j-a\ge0$。当 $b>0$，乘积密度的变量替换给出
$$
   f(u)=\mathrm{const}\ u^{-1/2}
      \int_u^1 t^{n/2}(1-t)^{b-1}(t-u)^{m-1/2}\,dt .
$$
置 $t=u+(1-u)z$，故 $u^{1/2}f(u)/g(u)$ 是以下函数的正常数倍，
$$
    (1-u)^{m+j}u^{-m-1/2}
       \int_0^1 \left(1+(u^{-1}-1)z\right)^{n/2}
                     (1-z)^{b-1}z^{m-1/2}\,dz .
$$
这随 $u$ 不增。若 $b=0$ 则 $\alpha=1,m=n=j=0$，由 $U_2=1$ 代入密度比得 $\mathrm{const}\ u^{-1/2}$，同样成立。这证明 (4) 与 (1)。在 $a+c\ge4$ 的情形，高斯分子的多次乘积还会产生不同的次数分配，本页的矩表示没有给出其一般符号。
