# 周期磁化率在边长平方与分量数可比时的水平穿越

研究推导，待复核。用[两组窗口的混合累积量](bipartition.md)，去掉[零频率的逐键响应](zero.md)中分量数要超过体积的限制。这里只取原问题的三维最近邻图，$L\ge4$ 是周期边长，$n=L^3$。记
$$
  b=\beta/N,\quad P_0=\mathbf1\mathbf1^{\mathsf T}/n,\quad
  X_{ij}=s_i\cdot s_j,\quad g=\mathbb E X,\quad
  F=\operatorname{tr}(P_0 X),\quad
               \chi=\chi_L=\mathbb E F,\quad B=\sum_x g_{0x}^2 .
$$
位置函数 $g(x)=g_{0x}$，频率特征值写作 $\widehat g(k)$。额外加一条点积键时，用 $F$ 的期望定义 $\chi$。

## 结论

固定任意 $a>0$。存在 $C_a<\infty$ 和 $c_a>0$ 使
$$
 \boxed{\quad
     N\ge C_a L^2,\qquad a L^2\le \chi_L(\beta)\le c_a N
            \quad\Longrightarrow\quad
      \chi_L'(\beta)>0 .
            \quad}                                                   \tag{1}
$$
当 $\chi\le n/2$ 时直接由下文证明。对 $\chi>n/2$ 的情形，先固定[线性体积版本](zero.md)的常数 $C_*$，令 $c_a\le1/(2C_*)$，已有 $N\ge C_* n$。

特别地，固定 $a>0$ 后，$N\ge C_a L^2$ 时，区间 $[a L^2,c_a N]$ 内任一严格介于 $1,n$ 的水平，都由 $\beta\mapsto\chi_L(\beta)$ **从下向上恰好穿过一次**。确实曲线实解析，两端极限为 $1,n$，后者由能量唯一最大化至全体对齐集合及紧性。每次达到所给水平都有严格正的齐次温度导数。增大 $C_a$ 可保证区间非空。本结论不能固定 $N$ 后让 $L$ 无界。

## 平均二点的方程

取 $W$ 为单位正格点 Laplace，定义
$$
 E_i=(XW)_{ii},\quad e=\mathbb E E_i,\qquad
 c_N=1-1/N,\qquad T=c_N I+b(W-e I).
$$
用 $T(k)$ 表示频率特征值，$\lambda(k)$ 表示 $W$ 的乘子。用[球面分部积分 (3)](zero.md#球面分部积分)，对全部平移不变的实对称 $A$ 取平均，得
$$
          (Tg)(x)=c_N\mathbf1_{x=0}
                              +b\operatorname{Cov}(X_{0x},E_0).
                                                                    \tag{2}
$$
核按位置作用时用乘积表示卷积。右侧实偶。由[一条远腿 (2)](cumulant.md#结论)，
$$
         |\operatorname{Cov}(X_{0x},E_0)|
               \le C N^{-1}\left(g(x)+\sum_{y\sim0}g(x-y)\right).
$$
所以
$$
              |T(k)\widehat g(k)-c_N|\le C b\chi/N .               \tag{3}
$$
在 $\chi\le n/2$ 时 $b$ 有绝对上界。对偶边长可直接用[红外界](../../../ising-to-o-n/work/continuity/periodic.md#从等长到连续)。下文也可统一处理所有边长，如下。

在所考虑的一个水平 $1\le\chi\le\min(c_a N,n/2)$，(3) 给 $T(0)\ge -C b/N$。若 $N\ge C L^2$，非零频率上 $T(k)\ge b\lambda(k)/2$。当 $b>0$，
$$
   1/2\le1-\chi/n=\frac1n\sum_{k\ne0}\widehat g(k)
      \le C(1/b+\chi/N)\,\frac1n\sum_{k\ne0}\lambda(k)^{-1}.
$$
最后一个平均一致有界，取 $c_a$ 小即得 $b\le C$，再减小 $c_a$ 后由 (3) 有 $T(0)\asymp1/\chi>0$。包括 $b=0$。于是
$$
 \begin{gathered}
    U=T^{-1},\quad U(x)\ge0,\qquad
    \widehat g(k)=\widehat U(k)\big[1+O(\chi/N)\big],\\
    c\le\widehat g(k)\le \min(\chi,C/\lambda(k))\quad(k\ne0),\\
    B\le C\big(\chi^2/n+\min(\sqrt\chi,L)\big).
 \end{gathered}                                                       \tag{4}
$$
$U$ 是逆 $M$ 矩阵。$b$ 很小时直接用 $T(0)\ge1/2$，其余情形用 $T(k)\ge b\lambda(k)$。求二次和时与[方向代价 (8)](zero.md#选择使得分只剩零频和二次项的方向)相同。

## 对磁窗的精确响应

记
$$
  R(x)=\frac N\chi\operatorname{Cov}(F,X_{0x}),\qquad
       D=\frac2n-b(WR)(0),\qquad
           m=n^{-1}\sum_i s_i .
$$
沿[同一得分 (3)](zero.md#球面分部积分)取测试 $F$。有
$$
 \begin{aligned}
   T R(x)&=\frac2n-D g(x)+\mathcal E(x),\\
   \mathcal E(x)&=\frac{bN}\chi\,\kappa(F,X_{0x},E_0)
                 -\frac2\chi\operatorname{Cov}(X_{0x},s_0\cdot m).
 \end{aligned}                                                       \tag{5}
$$
事实上沿 $A$ 的切向变化有
$\dot F=2\operatorname{tr}(P_0 X A)-2\sum_i (XA)_{ii}(s_i\cdot m)$。第一项除 $n\chi$ 取均值得 $2\widehat A(0)/n$，第二项的均值乘积给 $-2\operatorname{tr}(A g)/n^2$。得分最后一项与 $F$ 取协方差时，还多出 $(g A)_{ii}\operatorname{Cov}(F,E_i)$，故为以上的 $D$。因 $R(0)=0$，记 $H=Ug$，得到
$$
 \begin{aligned}
     D H(0)&=\frac{2}{n T(0)}+(U\mathcal E)(0),\\
      R(x)&= D[H(0)-H(x)]+(U\mathcal E)(x)-(U\mathcal E)(0).
 \end{aligned}                                                       \tag{6}
$$
这里 $H(0)\asymp B$，且 $H(0)-H(x)\ge c$ 对所有 $x\ne0$ 成立，由 (4) 逐频率乘 $1-\cos(2\pi k\cdot x/L)$。

## 两组各有三条腿

对任意点 $y$，写 $U_y(z)=U(y-z)$。有
$$
       \boxed{\qquad |(U\mathcal E)(y)|\le C B/N .\qquad}            \tag{7}
$$
确实 $\|U_y\|_g^2\le C\chi B$，与每个点的二点至多 $C B$，这是 (4) 的 Fourier 求和。令 $f=n^{-1/2}\mathbf1$，则 $F=|s_f|^2$，$\|f\|_g=\sqrt\chi$，与单点的二点为 $\chi/\sqrt n$。对 (5) 第一项，把两次 $f$ 和一次 $U_y$ 放在同一组，单点腿全在另一组。用[两组都是奇数时的 (2)](bipartition.md#结论)，得
$$
       N^2|\kappa(F,C_{0U_y},E_0)|
           \le C\left(\chi B+
                    \frac{\chi}{\sqrt n}\sqrt{\chi}\sqrt{\chi B}\right)
           \le C\chi B ,
$$
因 $B\ge\chi^2/n$。第二项即使只用各范数的乘积也至多 $C\sqrt{B/n}/N$，得 (7)。

## 温度方向

由 (6) 第一行、(4) 及 (7)，有
$$
     D=\frac{2\chi}{nB}\left[1+
              O\left(\frac{\chi}{N}+\frac{nB}{N\chi}\right)\right]
       =\frac{2\chi}{nB}\left[1+
              O_a\left(\frac{\chi+L^2}{N}\right)\right] .             \tag{8}
$$
此处 $\chi\ge aL^2$。另一方面，导数就是
$$
                  \chi'_L(\beta)=\frac{n\chi}{2 N b}
                                          \left(D-\frac2n\right) .    \tag{9}
$$
这是因为 $X$ 对角固定、每条格边只计一次，$\chi'_L=-\operatorname{Cov}(F,\operatorname{tr}(W X))/2$。当 $\chi\le n/2$ 时有 $B/\chi\le\chi/n+C L/\chi\le1/2+C_a/L$。因此对充分大 $L$，选 $C_a$ 大和 $c_a$ 小即得 (1)。有限多个小 $L$ 及 $b=0$ 可用[线性体积版本](zero.md)，增大 $C_a$ 即可。

特别在 $\chi\asymp L^2$ 且 $L^2/N\to0$ 时，(8)–(9) 给出
$$
              \chi'_L(\beta)=
                   \frac{\chi}{\beta}\left[
                       \frac\chi B\left(1+O(L^2/N)\right)-1
                       \right].
$$
对有界倍数的这个窗口，[非齐次增边](periodic.md)还允许将温度导数拆到任意远的一条测试边。
