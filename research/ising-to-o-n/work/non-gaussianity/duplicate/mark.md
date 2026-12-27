# 三荷余项的统一非负权及三阶截断

**研究推导，待复核。** 在[三荷可变一行](residue.md#结论)的三维零场最近邻球面、固定有限 $N\ge3$、周期端点原温度周期极限及 W 下。尺度、$P,W,S,X,Y,l_j$ 如该页。用[内窗二荷](../blocktilt/innerarm.md#结论)后，$P=\delta_0$ 和 $P=P_u$ 都可用全部固定次数。以下的权同时约束只有一条、两条外臂时的读数，这两项在[删根式 (4)](atom.md#三荷实际单位的反向界)还未出现。

## 结论

用该页实际的 $M_j$，$j\ge3$。补充
$$
           M_1=3 A(W,f_0,f_0)-2A(f_0),\qquad
           M_2=\tfrac12[3 A(W,W,f_0)/l_2-A(f_0)] ,
$$
其中 $e(f_0)=1$。同一 $f_0$ 用于全部公式。$M_1,M_2$ 在 $M_3$ 单位下有界且极限非负。

固定 $p\ge0$，记
$$
  \rho_p=\frac{l_{p+1}}{l_p},\qquad
  D=\begin{cases}M_3&p\le2,\\ M_{p+1}&p\ge3,\end{cases}
  \qquad L_j=\lim\frac{l_{p+j}}{l_p\rho_p^j},\qquad
  U_j=\lim\frac{l_{p+j}(p+j)M_{p+j}}{l_p\rho_p^j D}
$$
取共同子列，$0M_0=0$。有 $L_0=L_1=1,\ 0\le L_j\le1$。若 $p+j>3,\ j\ge1$，由[删根反向界 (3)](atom.md#三荷实际单位的反向界)及 $\rho_p$ 不增，
$$
  \frac{l_{p+j}M_{p+j}}{l_p\rho_p^j D}
                   \le (1+o(1))\frac{l_{p+j-1}}{l_p\rho_p^{j-1}}.
$$
$j=0$ 的有界性由同一式的正向比较给出。故上述极限可取，$0\le U_j\lesssim_p j+1$。

写 $\Phi(v)=\sum L_j v^j/j!$，$\Psi(v)=\sum U_j v^j/j!$。有
$$
   \boxed{\quad
       \Phi(v)=e^{av}\prod_i(1+\gamma_i v),\qquad
       \frac{\Psi(v)}{\Phi(v)}
            = U_0+v\left(\beta_\infty+
                         \sum_i\frac{\beta_i}{1+\gamma_i v}\right).
       \quad}                                                       \tag{1}
$$
$a,\gamma_i,\beta_\infty,\beta_i\ge0$，$a+\sum\gamma_i=1$，$\beta_\infty+\sum\beta_i=U_1-U_0$。
尤其设 $t=\lim l_2,\ r_*=\lim l_1 l_3/l_2^2$，
$a_i=\lim M_i/M_3$ 于 $i=1,2$，则
$$
 \boxed{\begin{aligned}
   (1-\sqrt{1-t})a_1 &\le t a_2\le a_1,\\
   2(1-\sqrt{1-r_*})(2a_2-a_1)
          &\le r_*(3-a_1)\le 2(2a_2-a_1).
 \end{aligned}}                                                      \tag{2}
$$
因此若 $\liminf l_1 l_3/l_2^2>0$，则 $M_2\gtrsim M_3$，若再有 $\liminf l_2>0$ 则 $M_1\gtrsim M_3$。在两比值趋一时 $a_1=a_2=1$。

## 对一份有限的平移式取极限

先令 $y=1,\ f=f_0,\ h=x h_0,\ x>0$，沿用可变一行页的 $x,y,E$。在每个固定阶上有
$$
 \begin{aligned}
       \frac{\pi[X^jY^2 E]}{d\,l_j}&\simeq B_{j2}(x,1),\\
       \frac{\pi[X^jY^3 E]}{l_j}&\simeq
                 A(f_0)B_{j2}(x,1)- j M_j B_{j-1,2}(x,1).
 \end{aligned}                                                      \tag{3}
$$
第二行误差是 $o(M_{\max(j,3)})$。这里取 $E$ 的方向系数时也按右式用 $x,y$ 的相应齐次系数。$j=0$ 仍略去末项。

固定整数 $m\ge1$，在 $X^pY^2$ 背景上放 $(x\rho_p z+X)^m$，$\operatorname{Im}z>0$。给上述两式各乘这个平移中第 $j$ 项的系数，按 $p+j$ 求和，即将第一行实际和除以 $d l_p(x\rho_p)^m x^p$，第二行实际和除以 $D l_p(x\rho_p)^m x^p$。此处写的 $X^p$ 是已在背景内的 $p$ 枚外腿。所得分母、分子记为 $Q,R$。各项权归结为 $\binom m j l_{p+j}/(l_p \rho_p^j)$ 及已列的有界乘积，另乘 $z^{m-j} x^{-p-j}$。所以每个固定阶的误差都可取限。

在系数极限式中有
$$
                          \operatorname{Im}(R\bar Q)\ge0 .           \tag{4}
$$
说明这里不需先在任意大的磁源上对格点表作一致估计。在固定格距的稳定逼近中先用
$(1+w^\top U/a)^a$，$a$ 为正整数，代替普通指数。$w^\top U=\mathrm i S(f_0)+\mathrm i x\bar S(h_0)$ 是两份稳定磁坐标的非正组合，所以这是实一次插入的乘积。按[末端的实特化](../blocktilt/invert.md#末步的实特化)，增添最后一枚 $Y$ 得 (4)，正单位不改变符号。先在该多项式上取格距极限，原始系数按 (3) 乘回普通磁指数，$\pi[(w^\top U)^2]$ 有界。再令 $a\to\infty$，所得有限次式乘指数的各阶只多出下降阶乘比 $(a)_j/a^j\le1$，绝对级数可求和。去掉共同指数即得 (4)。

在 (4) 减去实数 $\lim[A(f_0)/D]$ 乘 $Q$ 的值，这不改变虚部。以 $x$ 乘余下的 $R$ 并令 $x\to+\infty$，得到
$$
     \operatorname{Im}
        \frac{\sum_{j=0}^m\binom mj U_j z^{m-j}}
             {\sum_{j=0}^m\binom mj L_j z^{m-j}}
                              \le0 .
$$
确实 $x^{-i}B_{i2}(x,1)\to1$。将 $z$ 换成 $1/v$，商在 $v$ 的上半平面虚部非负。

## 同一份权

分母 $\sum_{j=0}^m\binom mj L_j v^j$ 只有负实根。为证，普通磁窗 $P_r$ 给 $l_i$ 的[倒根表示](interpolate.md#同一对窗的无碰撞概率)。取 $p$ 次导数，在 $v/\rho_p$ 处除以零阶值得到一份同样的表示，其第 $j$ 阶导数是 $l_{p+j}/(l_p\rho_p^j)$，常数及首导数都为一。对有限乘积把自变量换成 $\partial_x$ 作用于 $x^m$，逐因子用交错，再反转系数即可。指数因子相当于平移。逐项取限得所需结论。

把 $v$ 换成 $v/m$，所得分母的常数及首导数仍是一。商减去 $U_0$ 后除以 $v$，由同一[删根证明](atom.md#删根公式)有 (1) 右端括号所列的形式，总权恰为 $U_1-U_0$。令 $m\to\infty$，分子、分母依增长界分别在紧集趋于 $\Psi,\Phi$。取倒根及非负权的共同子列即得 (1)。

## 读出前三阶

记 $R=L_2=\lim \rho_{p+1}/\rho_p$。由 $\sum\gamma_i^2=1-R$，有
$$
      \frac{1}{2}(U_2-R U_0)
            = U_1-U_0-\sum_i \gamma_i\beta_i
              \ \in\ [(1-\sqrt{1-R})(U_1-U_0),\,U_1-U_0] .
$$
在 $p=0$ 与 $p=1$ 代入即得 (2)。在 $p=0$ 处还有
$$
       \frac{U_3}{6}
         =\frac t2 a_1-\sum_i\gamma_i\beta_i
                           +\sum_i\gamma_i^2\beta_i,\qquad
       U_3=3t^2r_* .
$$
这三阶等式在权有多份时仍可共用。特别 $t>0$ 时由 Cauchy 得
$$
                 a_1^2-(2a_2+t r_*)a_1+2t a_2^2\le0 .
$$
确实 $\sum_i\gamma_i\beta_i=a_1-t a_2$，代入
$(\sum\gamma_i\beta_i)^2\le a_1\sum\gamma_i^2\beta_i$ 即得。
