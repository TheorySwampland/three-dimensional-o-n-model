# 两处径向幂与任意多高斯点的矩阵比较

研究推导，待复核。给有限图上的 $N$ 列中心高斯向量，协方差为 $A\otimes I_N$，其中 $D=A^{-1}$ 正定、非对角非正，$N\ge2$。记 $X_i\in\mathbb R^N$ 为各行，$\alpha=N/2$。把高斯律乘
$$
          (|X_1|^2/2)^m (|X_2|^2/2)^n
$$
后归一。下文允许任意非负实数 $m,n$。两个带幂点之外允许任意多高斯点，边可任意强。

## 结论

令 $G_{ij}=\mathbb E(X_i\cdot X_j)/N$ 为乘权后的读数。给任意非负实列 $u,w$，写 $E=(uw^{\mathsf T}+wu^{\mathsf T})/2$，$\partial_E$ 表示把精度阵 $D$ 换成 $D-tE$ 后在 $t=0$ 微分。则
$$
      \boxed{\qquad \partial_E G \preceq G E G,\qquad
                       \partial_E(G^{-1}-D)\succeq0 .\qquad}          \tag{1}
$$
两式由逆矩阵微分等价。也就是说，任意**有符号**实列 $v$，置 $X_v=\sum_i v_iX_i$，有
$$
       \operatorname{Cov}(|X_v|^2,X_u\cdot X_w)
                     \le 2N (v^{\mathsf T} G u)(v^{\mathsf T} G w).
$$
这是[球面矩阵问题](matrix.md)在带径向幂高斯模型中的对应形式。它比证明两处半径的平方正关联更强。整数幂时，本文约化到两点以后也可应用原单元的[树上有符号径向比较](../../../ising-to-o-n/work/dimer-hit/tree-heat.md)，该文在整张精度图为树时允许任意多带幂点。这里的独立计算还处理两处非整数幂，并给出 (4) 的方差估计。硬球面极限需要每个点都有幂，任意多个带幂点的一般精度图仍有缺口。下文的证明只用二阶实对称阵及一个超几何函数，末步使用[整系数计算](verify.py)。

## 只保留带幂点

令 $I=\{1,2\}$，$U=A_{II}$，$p(U)$ 为乘权前两处径向幂之积的期望。以实对称阵上的迹内积取 $R=\nabla_U\log p$，把 $R$ 用零延拓到全图时记作 $\widetilde R$。对精度求导得到
$$
       G=A+A\widetilde R A/\alpha .
$$
确实未归一化配分是 $\mathrm{const}\cdot(\det D)^{-\alpha}p(U)$，而 $\partial_E A=AEA$。再微分一次，令 $H=(AEA)_{II}$，得到
$$
       GEG-\partial_E G
          =\alpha^{-2}A_{\cdot I}
                   \left(RHR-\alpha\,\mathrm d R[H]\right)A_{I\cdot}.  \tag{2}
$$
由 $D$ 的 Schur 补，$U^{-1}A_{I\cdot}$ 逐项非负。故 $H$ 是 $U E^{pq} U$ 的非负线性组合，$p,q\in I$，$E^{pq}=(e_pe_q^{\mathsf T}+e_qe_p^{\mathsf T})/2$。只需证明 (2) 中括号对这三个方向半正定。单点幂 $m$ 时，$R=m/U$ 为标量，中括号为 $m(m+\alpha)H/U^2\ge0$。无幂情形为零。

下设 $m,n>0$。对两带幂点作正对角伸缩，$p$ 只乘常数，(1) 的矩阵作合同变换，且方向的非负性保持。故只需考虑
$$
                U=\begin{pmatrix}1&z\\z&1\end{pmatrix},
                    \qquad r=z^2,\quad 0<z<1.
$$
$z=0$ 由连续性。保留一般对角时 $r=U_{12}^2/(U_{11}U_{22})$，有
$$
 \begin{aligned}
 p(U)&=\frac{\Gamma(\alpha+m)\Gamma(\alpha+n)}{\Gamma(\alpha)^2}
       U_{11}^m U_{22}^n\, W(r),\\
 W(r)&={}_2F_1(-m,-n;\alpha;r)\\
     &=(1-r)^{\alpha+m+n}{}_2F_1(\alpha+m,\alpha+n;\alpha;r).
 \end{aligned}                                                        \tag{3}
$$
最后一行从二点高斯密度直接得到。展开跨边指数，奇数项为零，球面两方向内积的 $2k$ 阶矩为 $(1/2)_k/(\alpha)_k$，再取两个 Gamma 积分。两种级数的等价由 Euler 变换，或代入同一超几何方程并比较常数项得到。整数幂时 $W$ 是系数 $\binom{m}{k}\binom{n}{k}k!/(\alpha)_k$ 的有限多项式。

## 超几何函数的对数导数

写
$$
   j=r W'/W,\qquad v=r\,\mathrm d j/\mathrm d r,\qquad
   c=\alpha-1,\quad a=m-j,\quad b=n-j,\quad g=c+j.
$$
本节的 $v$ 为标量。整数幂时，按 $W$ 中各项的权抽次数，$j,v$ 分别为均值、方差。要用的比较为
$$
 \boxed{\begin{gathered}
       0<j<mn/(m+n+c),\qquad ab>jg,\\
       f^{-1}< v<j/(1-r),\qquad
       f=1/j+1/(g+1/2)+1/a+1/b .
 \end{gathered}}                                                       \tag{4}
$$
这一步只需 $\alpha\ge1$。下面对任意正实幂一并证明。

置 $P=ab,\ Q_0=jg$。由 (3) 的微分方程或直接比较连续两项，
$$
                     v+Q_0=r(P+v).                                   \tag{5}
$$
当 $r\downarrow0$ 时，
$$
 j=\frac{mn}{\alpha}r+O(r^2),\qquad
 v=j-\frac{1+\alpha(1/m+1/n-1/(mn))}{\alpha+1}\,j^2+O(j^3).
$$
二阶项被减去的系数严格介于 $-\alpha/(mn)$ 与 $1/(\alpha-1/2)+1/m+1/n$ 之间，故 (4) 起初成立。在 $0<j<mn/(m+n+c)$ 中有 $a,b>0$，$P>Q_0$。当 $v>0$ 时可用 $j$ 为参数，以下撇号表示对 $j$ 微分。由 (5) 计算 $\mathrm d\log r/\mathrm dj=1/v$ 得
$$
   (P-Q_0)v'=\frac{(P+v)(Q_0+v)}v-(P+v)Q_0'+(Q_0+v)P'.              \tag{6}
$$
为比较两条界，令 $f_*$ 是任意正的光滑函数，在 $v=1/f_*$ 处，将 $(P-Q_0)[v'-(1/f_*)']$ 乘 $f_*^2$，等于
$$
  \mathcal B(f_*)= f_*(P f_*+1)(Q_0 f_*+1)-f_*(P f_*+1)Q_0'
                      +f_*(Q_0 f_*+1)P'+(P-Q_0)f_*'.
$$
用 (5)，$v<j/(1-r)$ 等价于 $v f_+<1$，其中 $f_+=1/j-(g+1)/P$。若取等，则 $f_+>0$，但此时
$$
     \mathcal B(f_+)=-\frac{(P-Q_0)^2(a+g+1)(b+g+1)}{a^2 b^2 j}<0,
$$
故不能从下方首次碰到上界。

另一方面，$\mathcal B(f)$ 严格为正。为便于核对，置 $L_0=2c+2j+1$，再乘 $abj L_0^3$，所得 $a,b$ 对称多项式中 $a^k b^l$ 的系数如下，表中只列 $k\ge l$。
$$
 \begin{array}{c|l}
 (k,l)&[a^k b^l]\\ \hline
 (2,2)&(2c+1)(6c+8j+3)\\
 (2,1)&(2c+1)L_0(2c+4j+1)\\
 (2,0)&j(2c+j+1)L_0^2\\
 (1,1)&L_0(4c^3+12c^2j+8c^2+12cj^2+18cj+5c+4j^3+6j^2+6j+1)\\
 (1,0)&j L_0^2(2c^2+6cj+3c+4j^2+2j+1)\\
 (0,0)&2j^2g L_0^3
 \end{array}
$$
故也不能从上方碰到 $1/f$。若在 $r<1$ 首次有 $j=mn/(m+n+c)$，则 $P=Q_0>0$，而 (5) 强迫 $v=-P$，与从左侧 $v>0$ 矛盾。由 (3) 在 $[0,1)$ 正且光滑，得到整个区间的 (4)。

## 两个行列式

设 $q=v/j$，$\ell=(1-r)j/r$，$w=q\ell$。在对角归一处
$$
       R=\begin{pmatrix}a&j/z\\j/z&b\end{pmatrix}.
$$
对 $H$ 微分时要恢复 $R_{11}=a/U_{11}$、$R_{22}=b/U_{22}$、$R_{12}=j/U_{12}$，并用 $\mathrm dj[H]=v(2H_{12}/z-H_{11}-H_{22})$。令 $K_{pq}=RHR-\alpha\,\mathrm dR[H]$，其中 $H=UE^{pq}U$。代入即得
$$
 K_{11}=\begin{pmatrix}
       m^2+\alpha(a+rw)&z[m(n+\ell)+\alpha(j/r-w)]\\
       z[m(n+\ell)+\alpha(j/r-w)]&r[(n+\ell)^2+\alpha(b+w)]
       \end{pmatrix},
$$
$K_{22}$ 由交换两标号得到。再有
$$
 K_{12}=\begin{pmatrix}
          z[m(m+\ell)+\alpha(a+w)]&C\\
          C&z[n(n+\ell)+\alpha(b+w)]
         \end{pmatrix},
 \qquad C=mn+(\alpha-1/2)j+\frac{j}{2r}
                       -\left(\alpha+\frac{1-r}2\right)w .
$$
最后一个非对角元简化时用 $mn=j(m+n+\ell)+(\alpha-1)j/r+w$，即 (5)。对角均严格正。

**当 $q<1$ 时。** 根据 (4)，可写 $q=Q/L$，取某个 $y>0$ 使
$$
 \begin{aligned}
 Q&=(1+y)(2g+1)ab,\qquad
 L=Q+j[2ab+(a+b)(2g+1)],\\
 H&=gL+Q,\qquad F=ab L+jQ,\qquad B=ab-jg .
 \end{aligned}
$$
确实 $y=0$ 给 $q=1/(jf)$，而 $y$ 趋于无穷时 $q$ 上升至一。此处 $H$ 已改指一个标量。由 (5)，
$$
       r=\frac{jH}{F},\qquad \ell=\frac{BL}{H},\qquad w=\frac{BQ}{H}.
$$
令 $T=FH^2\det(K_{11})/r$，$M=4F^2 H^2\det(K_{12})$。直接得到
$$
 \begin{aligned}
 T={}&[F(m^2+\alpha a)+\alpha jBQ][(nH+BL)^2+\alpha H(bH+BQ)]\\
      &-F[m(nH+BL)+\alpha(F-BQ)]^2,\\
 U_*={}&m(mH+BL)+\alpha(aH+BQ),\\
 V_*={}&n(nH+BL)+\alpha(bH+BQ),\\
 E_*={}&F[(2mn+(2\alpha-1)j)H+F-2\alpha BQ]-B^2LQ,\\
 M={}&4jFH U_*V_*-E_*^2 .
 \end{aligned}
$$
**当 $q\ge1$ 时。** 此时改取
$$
     h=w-\ell\ge0,\quad x=j-h>0,\quad j=x+h,\quad F=j+\ell.
$$
其中 $x>0$ 由 (4) 的上界。由 (5)，
$$
   ab=jg+(g+1)\ell+h,\qquad r=j/F .
$$
令 $T_+=F\det(K_{11})/r$，$M_+=4F^2\det(K_{12})$。它们正是前一组 $T,M$ 的式子中作如下替换的结果：
$$
 H\mapsto 1,\qquad F\mapsto j+\ell,\qquad BL\mapsto\ell,
        \qquad BQ\mapsto w=\ell+h,\qquad B^2 L Q\mapsto\ell w .
$$

**整数检验。** 把 $m=a+j,n=b+j,\alpha=c+1,g=c+j$ 代回。对所得多项式 $P_*$ 置 $d=\deg_b P_*$。第一组用 $b=(jg+e)/a$ 代入，$e=B>0$，得到
$$
               a^d P_*(a,(jg+e)/a,c,j,y).
$$
第二组把分子里的 $e$ 换成 $(g+1)\ell+h$，再用 $j=x+h$。这四个整数多项式的所有非零系数为正。[核对脚本](verify.py)逐次幂代入，所用仅为有限次精确整数运算。在本页所在目录运行 `uv run verify.py`，输出如下。

| 多项式 | $d$ | 项数 | 最小非零系数 | 系数和 |
| --- | ---: | ---: | ---: | ---: |
| $T$ | 6 | 7861 | 1 | 150769152 |
| $M$ | 8 | 21010 | 3 | 92207038464 |
| $T_+$ | 2 | 370 | 1 | 3294 |
| $M_+$ | 2 | 538 | 4 | 34631 |

因此 (2) 的三个方向均半正定，完成 (1)。两组检验代入后的变量分别是 $a,e,c,j,y$ 及 $a,c,x,h,\ell$，没有对 $m,n$ 或图的耦合强度取有限样本。
