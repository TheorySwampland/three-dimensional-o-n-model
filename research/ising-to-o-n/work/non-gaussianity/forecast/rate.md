# 三分量锥壳的负轴对数费用与参考方差

**研究推导，待复核。** 取[锥壳两侧偏差](bell.md)的三分量、三维最近邻零场球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽纪录、向外幂、有效尺度及旧桥后初表 $q$。用[全部混色分离矩](../fock/palette.md#结论)，因此[交替薄层的行列式版本](stripe.md#结论)直接适用。各式在格距极限的任一联合聚点上使用。本页用不同的三色矩阵在同一圈上比较，以消去符号未定的二次项。

## 结论

沿用[参考壳方差](variance.md#结论)的 $U,v,n,V_n,R_H$，以及[弱桥时间](bell.md#结论)的 $\ell,\chi,h,\mathbb E_\chi$。设 $m=\int \chi f h=H(0)>0$，把 $\mathbb E_\chi$ 除以 $m$ 记为 $\mathbf E$，以下常数可依赖 $m$ 的正下界。对足够小的 $t>0$ 有
$$
 \boxed{\quad
     \frac12 V_n t^2-C(t+n t^3)
       \le\log\mathbf E e^{-t(\ell-n)}
       \le \frac{768}{743}\,\frac12 V_n t^2+C(t+n t^{5/2}).
      \quad}                                                        \tag{1}
$$
对均值以上一侧，
$$
       \log\mathbf E e^{t(\ell-n)}\le\tfrac12 V_n t^2+C(t+n t^3).
                                                                    \tag{2}
$$
特别在窄锥中 $V_n\asymp n$，令 $t\downarrow0$ 且 $nt^2\to\infty$，负轴二次主项在参考值的一倍至 $768/743$ 倍之间。这里没有证明它恰为一倍。

## 每圈的两个比较

用以下三张对角阵，写对角元为三元组。记 $w_D(y)=\tfrac13\operatorname{tr}e^{yD}$，$q_D=\operatorname{tr}(D^2)/6$。
$$
 \begin{gathered}
          D_0=(-2,1,1),\quad D_1=(-2,2,0),\quad
          D_2=(2b,-b+\mathrm i,-b-\mathrm i),\\
           b=5/48,\quad Q=1/3-b^2=743/2304,\qquad
            q_{D_0}=1,\quad q_{D_1}=4/3,\quad q_{D_2}=-Q.
 \end{gathered}
$$
记 $w_i=w_{D_i}$，仅在本页用以指单圈函数。对 $x\ge0$ 和充分大的 $a>0$，
$$
   \boxed{\quad
       w_0(x)^4\le w_1(x)^3,\qquad
                w_0(x)\,w_2(ax)^{1/(Q a^2)}\ge1 .
         \quad}                                                     \tag{3}
$$

第一式令 $y=e^x$，化为
$$
            3 y^2(1+y^2+y^4)^3-(1+2y^3)^4\ge0.
$$
按 $y-1$ 展开，三次以前均为零，三次至十四次的系数依次为
$$
       108,\ 675,\ 2106,\ 4215,\ 5928,\ 6087,\ 4614,\ 2559,\
                   1008,\ 266,\ 42,\ 3 .
$$

为证第二式，先证
$$
       w_2(x)>e^{-Q x^2}\qquad (x>0),\qquad
                \log w_2(x)+Qx^2\gtrsim x^3\quad(0\le x\le4).     \tag{4}
$$
给一个有理系数检验。目标的严格不等式乘以 $3e^{b x}$ 后成为
$$
                 e^{3b x}+2\cos x>3e^{b x-Q x^2}.
$$
$x\ge4$ 时左边至少为 $e^{5/4}-2>1$，右边小于一且递减。$0\le x\le4$ 时取
$$
 \begin{aligned}
      P(x)&=\sum_{j=0}^{5}(3b x)^j/j!
                 +2\sum_{j=0}^{5}(-1)^j x^{2j}/(2j)!,\\
      S(x)&=\sum_{j=0}^{6}(Q x^2)^j/j!,\\
      F(x)&=\left\{P(x)S(x)
               -3[1+b x+(b x)^2/2+(b x)^3/3]\right\}/x^3 .
 \end{aligned}
$$
左侧以 $P$ 作下界，$e^{Qx^2}\ge S$，且方括号上控 $e^{b x}$，因 $b x\le5/12$。$F$ 为十九次多项式，在 $[0,4]$ 上至少 $1/200$。为便于直接复算，设 $f_k=[x^k]F$，对 $a=0,1,2,3$ 将 $F(a+y)$ 写成 $y\in[0,1]$ 的 Bernstein 形式，系数为
$$
      c_{a,i}=\sum_{j=0}^i
                \frac{\binom i j}{\binom{19}j}
                   \sum_{k=j}^{19} f_k \binom k j a^{k-j},
                   \qquad 0\le i\le19 .
$$
代入上述有限和，四组最小值依次大于
$48/1000,7/1000,6/1000,220/1000$。基函数非负且和为一，故有断言。特别 $P$ 也为正，于是差至少为 $c x^3$，在紧区取对数给 (4)。

$w_0(x)\ge1$，且 $w_2(x)\ge1$ 于 $x$ 充分大。故只须考虑 $ax\le C_0$，$C_0$ 固定充分大。按 (4) 及其在 $[4,C_0]$ 上的严格性，
$$
   \log w_0(x)+(Q a^2)^{-1}\log w_2(ax)
         \ge x^2-C x^3 -x^2 + c_{C_0} a x^3\ge0
$$
于 $a$ 充分大，证明 (3)。

## 在同一份余量上消去二次项

记[交替薄层 (3)](stripe.md#结论)左端的被积量为
$$
 J_D(z)=e^{q_D z^2\Delta+d_1z\ell}
       \prod_{x_\gamma>1}w_D(zx_\gamma)
       \prod_{x_\gamma\le1}
                  [e^{-q_D z^2 x_\gamma^2}w_D(zx_\gamma)],
             \qquad x_\gamma=L_\gamma(v_B).
$$
在 $D=D_i,\ i=0,1,2$ 及 $D=\operatorname{diag}(1,\omega,\bar\omega)$，$\omega=e^{2\pi\mathrm i/3}$ 时，对小实数 $z>0$ 都有 $J_D(z)>0$，并且
$$
       \log\mathbf E J_D(z)
           =n d_1 z+\tfrac12 V_n d_1^2 z^2+O(z+n z^3).            \tag{5}
$$
确实真空指数从三次起，由[壳算子](../frame/ring.md#壳算子)得 $O(nz^3)$。开链用[参考方差 (1)](variance.md#结论)，因 $H(0)=m$ 有正底，$R_H(d_1 z)/(m R_1(d_1 z))=1+O(z)$。单位根方向满足 $q_D=0$ 且 $w_D(x)\ge1$ 于正半轴，由此立得 (2)。

写 $J_i=J_{D_i}$。第一轴在 $D_0,D_1$ 中均为 $-2$，且 $q_{D_0}=3q_{D_1}/4$。由 (3) 第一式，
$$
       J_0(z)\le
              \big(e^{-2z\ell}\big)^{1/4} J_1(z)^{3/4}.
$$
点态比较可先截取有限圈再取极限，保留同一份 $\Delta$。Hölder 给出
$$
           \log\mathbf E e^{-2z\ell}
                  \ge4\log\mathbf E J_0(z)-3\log\mathbf E J_1(z).
$$
用 (5) 和 $z=t/2$ 即得 (1) 的下界。

反向比较取
$$
      a=t^{-1/2},\qquad \lambda=(Q a^2)^{-1},\qquad
             z=\frac{t(1+\lambda)}{2(1-b\lambda a)} .
$$
此时 $z=O(t)$，$az=O(\sqrt t)$。由 (3) 第二式及 $1-Q\lambda a^2=0$，
$$
       e^{-t\ell}\le
                    \big(J_0(z)\,J_2(az)^\lambda\big)^{1/(1+\lambda)}.
$$
每一枚小圈的二次修正和整份 $\Delta$ 同时消去。再用 Hölder 与 (5)，线性项为 $-nt$，二次项为
$$
       \tfrac12 V_n t^2\,
               \frac{(1+\lambda)(1+b^2\lambda a^2)}{(1-b\lambda a)^2}
           =\tfrac12 V_n t^2\left(\frac{768}{743}+O(\sqrt t)\right).
$$
余项上界为 $C[z+\lambda az+n z^3(1+\lambda a^3)]\le C'(t+n t^{5/2})$。由 $V_n\le C n$ 得 (1) 的上界。
