# 三个零方向的乘积界与同图两次相遇

**研究推导，待复核。** 有限图上的零场铁磁单位球面模型，固定有限 $N\ge3$。不要求磁场 Wick 反设。三个颜色方向各自的一批腿可用不同的非负窗，但同一批内所有腿用同一个窗。这使[同一图上的两条桥](../symmetric/shared.md)在两个格点的共同访问上界只付二荷，允许 $b_R/g_R\to0$。这里两次相遇各用同一个格点，任意偏移的访问用[另一份估计](forest.md)。

## 三个方向

取实单位色 $e$，令 $A,B,C$ 各为一份 $(e+\mathrm i u)\cdot s_f$，其中 $u\perp e$ 为实单位向量，$f\ge0$ 为有限图上的窗，不同批次可有不同 $u,f$。各批自缩并为零，两批间双线性内积非负。对整数 $a,b,c\ge0$，记
$$
     M_{abc}=
       \frac{\langle A^{a+b} B^{a+c} C^{b+c}\rangle}
          {(a+b)!(a+c)!(b+c)!} .
$$
编号腿中恰有 $a$ 对 $AB$、$b$ 对 $AC$、$c$ 对 $BC$。写 $m=a+b$。则
$$
    \boxed{\quad
       M_{abc}\le \frac{2^m}{\binom ma}M_{ab0} M_{00c}
                 \le \frac{2^m}{\binom ma} M_{a00}M_{0b0}M_{00c}.
       \quad}                                                       \tag{1}
$$
更精确地可将 $2^m$ 换成 $m^m/(a^a b^b)$，零次幂取一。特别
$$
     \langle A^4 B^4 C^4\rangle\le
       576\,\langle A^2 B^2\rangle
             \langle A^2 C^2\rangle\langle B^2 C^2\rangle .
                                                                    \tag{2}
$$

## 逐个加同方向的腿

用 $H=yB+zC$，$y,z>0$。先取正耦合连通的图、非零窗及互异方向，最后按连续性放开。对 $0\le j\le m$ 和整数 $l\ge m+2c$，令
$$
       F_j(t)=\langle A^j(1+tH/l)^l\rangle,\qquad
       u_j=[t^j]F_j .
$$
由[独立可选腿](diagram.md#复颜色与两个可选次数)，$F_j$ 及 $F_{j-1}+v F_j$ 分别在相应开右半平面内无根。这里 $l$ 个相同因子先各用一个独立变量，$H$ 沿两个允许方向加非负源。逐点加权后仍在同一闭锥内。$F_j$ 系数非负，只有与 $j$ 同奇偶的幂，最低次为 $j$，因为每根 $A$ 都须与 $H$ 相接。系数 $u_j$ 严格正，可在图中分别沿路完成指定配对。

这些性质给出逐系数不等式
$$
       \frac{F_j(t)}{u_j t^j}
              \ \preceq\ \frac{F_{j-1}(t)}{u_{j-1}t^{j-1}}
                           \qquad(1\le j\le m).                    \tag{3}
$$
事实上 $R=F_j/F_{j-1}$ 是奇实有理函数，在右半平面实部非负，否则可令 $v=-1/R$。两多项式的根都在虚轴，零处约去后 $R$ 有一阶零点。由部分分式，
$$
       \frac{R(t)}{t}=d_0+\sum_{\tau>0}
                                   \frac{d_\tau}{1+t^2/\tau^2},
                              \qquad d_0,d_\tau\ge0 .
$$
确实在虚轴极点附近从右半平面沿各方向趋近，实部非负要求每个极点至多一阶且留数为正实数。无穷远处同理，至多线性增长。共轭合并给上式。所有 $d$ 的和为 $u_j/u_{j-1}$。分母 $1+t^2/\tau^2$ 在右边的归一多项式 $F_{j-1}/(u_{j-1}t^{j-1})$ 中确有相应因子，余因子系数非负。除掉任一个因子只会减小每个系数，取凸组合即得 (3)。

迭代到 $j=m$，取 $t^{2c}$ 系数，再送 $l\to\infty$。用 $[t^k](1+tH/l)^l\to H^k/k!$，得
$$
    [t^{m+2c}]\langle A^m e^{tH}\rangle
       \ \le\ [t^m]\langle A^m e^{tH}\rangle
                                 \,[t^{2c}]\langle e^{tH}\rangle .
$$
右端末因子恰为 $(yz)^c M_{00c}$，左端只在 $B,C$ 分别至少出现 $c$ 次时非零。除以 $m!(yz)^c$ 后化为
$$
        \sum_{k=0}^m M_{k,m-k,c}\, y^k z^{m-k}
                \le M_{00c}\sum_{k=0}^m M_{k,m-k,0}\, y^k z^{m-k}.
                                                                    \tag{4}
$$

## 抽取中间系数

(4) 是正半轴比较，不直接逐项比较 $y,z$。右端和式 $P(y,z)$ 是齐次稳定多项式。确实它是 $\langle A^m e^{yB+zC}\rangle/m!$ 的最低次齐次项，也可对 $\langle A^m (1+(yB+zC)/l)^l\rangle$ 取最低次项，差一个正标量。用正尺度同时缩向零并除以该尺度的 $m$ 次幂即可。齐次性把开右半平面稳定换成上半平面稳定。因此 $P(y,1)$ 只有非正实根。

写 $h_k=M_{k,m-k,0}/\binom mk$。由 Newton 不等式，$h_k$ 对数凹，当前正则化下均严格正。故可取 $\xi>0$ 使 $h_a\xi^a$ 在全部 $h_k\xi^k$ 中最大。于是
$$
      M_{abc}\le M_{00c}\,\xi^{-a}P(\xi,1)
               \le 2^m h_a M_{00c}.
$$
取 $0<a<m$ 时还可改用 $y=\xi a/m,z=b/m$，以二项式公式求和后除以 $y^az^b$，得到所述较小系数。端点用单侧极限。

最后，$M_{ab0}$ 中所有 $B,C$ 都接到 $A$。可将 $B,C$ 同时转到与 $A$ 共轭的方向，并各乘常数使它与 $A$ 的内积不变。此时 $M_{ab0}$ 正是 $\langle\exp(A+y B+z C)\rangle$ 中 $y^a z^b$ 的系数。在固定 $A$ 后的同号变量上用[同号偏导的负相关](../symmetric/shared.md#一处四荷给出确切接触质量)，对应混合偏导在零处至多是两份单向偏导的积，因 $\langle e^A\rangle=1$。除掉 $a!b!$ 即得 $M_{ab0}\le M_{a00} M_{0b0}$。这证明 (1)。取 $a=b=c=2$ 时，换回未除阶乘的常数是 $(8/3)(4!)^3/4^3=576$。

## 同图的两处接触

取四根或更多同窗实磁腿，指定 $k$ 条编号桥，按[单实轴单位](../symmetric/shared.md#一处四荷给出确切接触质量)用 $X=s^1$、$f\ge0$、$\langle X_f^2\rangle=1$。$\Pi_k$ 为未归一测度，$T_i^a$ 为第 $a$ 条桥在 $i$ 的真实时间。记
$$
      z_i=s_i^1+\mathrm i s_i^2,\qquad
      K_{ij}=\langle z_i^2\bar z_j^2\rangle,\qquad
      U_i=\int T_i^1\,d\Pi_1=\langle z_i^2\bar z_f^2\rangle/4.
$$
则有
$$
 \boxed{\quad
       \int T_i^1 T_i^2 T_j^1 T_j^2\,d\Pi_2
                              \le 12 K_{ij} U_i U_j .
      \quad}                                                        \tag{5}
$$
事实上对 $k\ge2$ 同时有
$$
       \int\prod_{a=1}^k T_i^a T_j^a\,d\Pi_k
          \le 4^k\binom{2k}{k}
                       \left(\frac{K_{ij}U_i U_j}{8}\right)^{k/2}.
                                                                    \tag{6}
$$

为证，取 $A=z_i,\ B=\bar z_j,\ C=(e_1+\mathrm i e_3)\cdot s_f$。在 $\langle A^{2k}B^{2k}C^{2k}\rangle$ 中按[矩阵切口](../tensor/cut.md#原格点恒等式)保留每条桥各读一枚 $i$ 标记和一枚 $j$ 标记的图。三种颜色中，$A,B$ 两色的内积为二，$C$ 色与这两者的内积均为一，故每条桥在两种次序下都给系数二。磁端配对有 $(2k-1)!!$ 种，各方向的 $k$ 枚编号标记各有 $k!$ 种分派，合计系数 $2^k(2k-1)!!(k!)^2=(2k)!k!$。所有其它收缩都非负。$i=j$ 时同样按[同点切口](forest.md#用同一根零向量切一对位置)在各次停留内积分。

将 (1) 取 $a=b=c=k$，再除以这个系数，右端为
$$
        4^k\binom{2k}{k}
        \prod_{(P,Q)=(A,B),(A,C),(B,C)}
                         \frac{\langle P^k Q^k\rangle}{k!}.
$$
每项 $\langle P^k Q^k\rangle/k!$ 对 $k$ 对数凹，由转为共轭方向后的[两荷 Newton 不等式](../symmetric/shared.md#一处四荷给出确切接触质量)。故各自至多为其二次项的 $k/2$ 次幂。由于另外两个内积均为一，$\langle A^2 C^2\rangle=U_i$，$\langle B^2 C^2\rangle=U_j$。这给 (6)，继而得 (5)。

## 可积纪录上的逐格相遇

取[真桥相遇](../continuation/meeting/critical.md)的三维最近邻周期磁化率端点、分离盒 $I$ 及端窗，$b=b_R$，$Y_R=R^3 b^2$。若 $b_l\lesssim b(R/l)^\rho$，$1<\rho<3/2$，则
$$
  \begin{aligned}
      &\int\left(\frac1{Y_R}\sum_{i\in RI} T_i^1T_i^2\right)^2
                             d\Pi_2\le C,\\
      &\frac1{Y_R^2}
        \sum_{\substack{i,j\in RI\\|i-j|_\infty\le l}}
             \int T_i^1 T_i^2 T_j^1 T_j^2\,d\Pi_2
                         \le C(l/R)^{3-2\rho},\qquad 1\le l\le R .
  \end{aligned}                                                     \tag{7}
$$
两式均可把时间换为访问指示。事实上[单桥一访](../symmetric/intersection.md#一访和高次时间)给 $U_i\lesssim b$，轴向支配给
$K_{ij}\lesssim b^2[R/(1\vee|i-j|_\infty)]^{2\rho}$，同点用 $b\gtrsim R^{-\rho}$。代入 (5) 按壳求和即得。界先在热力学极限成立，固定 $R$ 后传到充分大偶周期图。给定两份完整访问集合，将四项负对数按[时间与访问的比较](../continuation/scales/ordinary.md#去掉时间并对位置求和)用 Jensen 即得指示版。

(7) 对共同预算的两条真实桥成立，按二荷单位计费。若单点接触的均值除以 $Y_R$ 有正下界，则实际相遇数至少为 $cY_R$ 的概率有正底。此处没有证明该均值下界，也不能把同一格点的两枚标记拆到不同格点后仍直接使用 (5)。
