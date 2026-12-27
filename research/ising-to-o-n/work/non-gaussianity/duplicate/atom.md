# 固定一侧总窗时，每加一枚指定腿只删一枚倒根

**研究推导，待复核。** 零场有限铁磁单位球面图，固定有限 $N\ge3$。用 $z=s^1+\mathrm i s^2$。固定非负窗 $W,P,h$，设所用的各个矩为正。也允许在下式中把 $p$ 枚 $P$ 换成固定的 $p$ 枚非负窗，每次加一枚指定的新窗。记
$$
      B_{p,q}=\frac{\pi[z_W^{p+q}\bar z_P^p\bar z_h^q]}{(p+q)!},
                    \qquad F_p(v)=\sum_{q\ge0} B_{p,q}\frac{v^q}{q!}.
$$

## 删根公式

有非负数 $a,\gamma_i$，$\sum\gamma_i<\infty$，及非负数 $\beta_\infty,\beta_i$，$\beta_\infty+\sum\beta_i=1$，使
$$
 \boxed{\begin{aligned}
   F_p(v)/B_{p,0} &=e^{av}\prod_i(1+\gamma_i v),\\
   F_{p+1}(v)/B_{p+1,0}
          &=\frac{F_p(v)}{B_{p,0}}
                      \left(\beta_\infty+\sum_i
                                \frac{\beta_i}{1+\gamma_i v}\right).
 \end{aligned}}                                                      \tag{1}
$$
$\gamma_i$ 可限于正数，有重数时相应的 $\beta_i$ 可分摊。$\beta_\infty$ 项保留全部倒根。取偶周期热力学极限仍可用。

由[双荷稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)，可先在非负系数、每项正负总荷相等的逼近多项式上作计算。把正源置为 $vW$，负源置为 $h$，固定 $p$ 枚负腿，即得 $v^p F_p(v)$。再加一枚负腿的商
$$
                   v\, F_{p+1}(v)/F_p(v)
$$
在上半平面虚部非负，这是[反号对数导数](../frame/slope.md#一元留数的两次用法)。$F_p$ 的根实负。商的每个极点均为一阶，留数非正，无穷远至多线性，过原点。故除去 $v$ 及零处的比例后恰是 (1) 括号内的形式。每个 $\gamma_i$ 是某个负根模长的倒数。有限逼近时 $a=0$。

将这些倒根递减排列，它们的和在取限过程中有界于 $B_{p,1}/B_{p,0}+o(1)$。按[无碰撞概率](interpolate.md#同一对窗的无碰撞概率)取限，尾部倒根的平方和一致小，故多项式乘积的剩余质量只给出指数 $a$。括号内相应的尾部只需将概率质量并入 $\beta_\infty$。在零的固定小邻域即可取限，完整等式由整函数延拓，负根处先约分。这一论证也适用于固定有限窗的热力学极限，或者仅取任意固定阶系数不等式后过极限。

## 两条反向单调式

直接有
$$
  \boxed{\quad
       \frac{B_{p+1,q}}{B_{p,q}}\ \text{随 }q\text{ 不增},
         \qquad
       \frac{(q+1) B_{p+1,q}}{B_{p,q+1}}\ \text{随 }q\text{ 不减}.
       \quad}                                                       \tag{2}
$$
证明只需在每一份删根中作比较。写该份余下的乘积为 $\sum_q e_q v^q$，被删因子为 $1+\gamma v$，未删时取 $\gamma=0$。除开与 $q$ 无关的正因子，两式对应
$$
              \frac{e_q}{e_q+\gamma e_{q-1}},\qquad
              \frac{e_q}{e_{q+1}+\gamma e_q}.
$$
其中 $e_{-1}=0$。由 Newton 不等式，前者不增，后者不减。对缺项先乘 $e^{\epsilon v}$ 再取限，代入 (1) 的凸组合即证。特别有
$$
       \frac{B_{p,q+1}}{(q+1)B_{p,1}}
          \le \frac{B_{p+1,q}}{B_{p+1,0}}
          \le \frac{B_{p,q}}{B_{p,0}} .
$$
在第一份比值上，唯一的删根权给出所有次数，不能按 $q$ 单独选它。

## 三荷实际单位的反向界

在[多臂可变一行](residue.md#结论)的三维、周期态、W 及尺度条件下取同一 $W,P,h=h_0$，令 $z$ 改成该页的 $S$。记 $l_j,M_j,d$ 如该页。只用该页 (4) 的纯反号项，得到
$$
   B_{2,k-2}=(1+o(1))d\,l_k,\qquad B_{3,k-3}=l_k M_k
$$
后式是定义。于是对 $3\le j\le k$，
$$
 \boxed{\quad
      \left(\frac jk-o(1)\right) M_j\le M_k
            \le (1+o(1))
                   \frac{l_j/l_{j-1}}{l_k/l_{k-1}}\,M_j .
      \quad}                                                       \tag{3}
$$
上界直接用 (2) 首式。下界取[实际多臂 (8)](residue.md#所有次数只留一个标量)，若只用 (2) 次式则分数为 $(j-2)/(k-2)$。上式允许 $l_k/l_{k-1}$ 任意小，因而是一份带比值的反向界。

更完整地，取 $\sigma=l_3/l_2$，从所用共同列中再取
$$
        L_q=\lim\frac{l_{q+2}}{l_2\sigma^q},\qquad
        U_q=\lim\frac{l_{q+3} M_{q+3}}{l_3 M_3\sigma^q}
                       \quad(q\ge0).
$$
这里使用所有固定次数的两枚内腿公式，如只具有限阶则只取相应阶。$L_0=L_1=U_0=1$，$0\le U_q\le L_q\le1$ 由 (2) 和 Newton 即得。
对 $p=2$ 的 (1) 把 $v$ 换成 $v/\sigma$，两边各以自己的常数项归一。左组的一阶导数趋一，故可再取相同的极限表示，
$$
 \begin{aligned}
      \sum_{q\ge0}L_q\frac{v^q}{q!}&=e^{a v}\prod_i(1+\gamma_i v),
                                 \qquad a+\sum_i\gamma_i=1,\\
      \sum_{q\ge0}U_q\frac{v^q}{q!}&=
      \left(\sum_{q\ge0}L_q\frac{v^q}{q!}\right)
             \left(\beta_\infty+\sum_i\frac{\beta_i}{1+\gamma_i v}\right).
 \end{aligned}                                                       \tag{4}
$$
因此若 $l_4 l_2/l_3^2\to1$，则 $\sum\gamma_i^2=1-L_2=0$，两组系数全部为一，$M_k/M_3\to1$ 于每个固定 $k\ge3$。这一条件只读连续三阶的外臂比值。
