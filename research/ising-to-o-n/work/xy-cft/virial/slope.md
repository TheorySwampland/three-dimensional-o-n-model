# 在同一批非高斯纪录上取得全部过去的荷比幂降

**研究推导，待复核。** 取[二荷振幅](charge.md)的零场自由 XY，$\beta_\chi$。写 $R=2^j,\ r=2^i,\ X_R=\sum_{Q_R}G,\ a_R=X_R/R^3$，$K$ 是二荷二点，$b_R=\sqrt{K(Re_1)}$。$d_j$ 是[同盒四阶亏损](record.md)。固定一次 $0<\alpha<1/4$，使[带全部过去的非高斯部分 (5)](record.md#回到实际纪录)成立，再固定 $3-\alpha<\rho<3$，取
$$
      A_j=\max_{i\le j}2^{-\rho(j-i)}a_{2^i},\quad
      B_j=\max_{i\le j}2^{-\rho(j-i)}b_{2^i},\quad
      V_j=\log_2(A_j/B_j),\quad w_j=2^{3j/2} B_j .
$$
全篇最大值从格点单位 $i=0$ 起取。

## 两项同时的单向比较

存在 $c,\delta,\epsilon>0$、$C<\infty$ 及下密度至少 $c$ 的二进指标集 $\mathcal E$。在每个 $j\in\mathcal E$，
$$
 \begin{aligned}
   &d_j\ge\epsilon,\qquad
    X_r/X_R\le C(r/R)^{1+\alpha},\qquad
                       V_j-V_i\ge\delta(j-i)-C \quad(0\le i\le j),\\
   &B_j\lesssim b_R,\qquad w_j\gtrsim1,\\
   &\boxed{\qquad
          X_r/X_R\lesssim(r/R)^{3/2+\delta}\, w_i/w_j
                                       \qquad(0\le i\le j).
            \qquad}                                                 \tag{1}
 \end{aligned}
$$
这在原格上同时给出过去每个位置的荷比上界与一份带二荷费用的超三半增长界。下文有一个只问二荷末端上尾的充分条件，去掉最后的 $w_i/w_j$。

由[平滑荷比 (2)](../drift/ratio.md#任意前两尺度的单向界)，
$$
            L_j=\max_{i\le j} V_i,\qquad
       0\le L_j-V_j\le C_\rho,\qquad
                v_j=L_j-L_{j-1}\in[0,C'_\rho].
$$
末式由两个上包络的相邻对数增量有界得到。对[全部前缀的平移表](record.md#长段只需一个历史量)加入 $v_j$，并保留 $D_j$，即普通增长指数 $1+\alpha$ 的最大违反量。任取经验极限 $\nu$。设 $E$ 为 $D_0<\infty$ 且根场非高斯的事件，$\nu(E)$ 有统一正下界，且 $E$ 平移不变。则
$$
                    \int_E v_0\,d\nu>0.                              \tag{2}
$$
事实上若为零，由非负性，在 $E$ 上几乎每张表的 $v_i$ 对所有整数 $i$ 都为零。在这里选一张双向复返支撑表，根场上[所有高阶同号点裂消失](../kelvin/orbit.md)，且某列向内返回的间隔 $m\to\infty$ 上 $D_{-m}$ 一致有界。对实现该表的格点根 $j$，先固定一个这样的 $m$，令 $j\to\infty$。两端 $i=j-m,j$ 上 $A_l\asymp a_{2^l}, B_l\asymp b_{2^l}$，因为普通历史有统一的 $1+\alpha$ 幂界，用[两向纪录传递 (1)](../winding/record.md#两方向的纪录传递)。另一方面 $L_j-L_{j-m}\to0$，所以两端实际的 $b/a$ 之比有与 $m$ 无关的正上下界。由[一次远标后的同号两腿下界 (2)](../drift/visits.md#同号两腿下界)，以 $r=2^{j-m}$ 的概率窗及其关于 $x_1=2R$ 的镜像作同号平方配对，除以 $a_R^2$ 后下界严格正，常数不随 $m$ 改变。先过格距极限，再送 $m$，即得非零同号点裂。这与所取表矛盾。

因此可选固定的 $M<\infty$、$\epsilon,\zeta,c_0>0$，使
$$
        \mathcal F=\{j:D_j<M,\ d_j\ge\epsilon,\ v_j>\zeta\}
$$
下密度至少 $c_0$。若不存在这样的参数，取 $M\to\infty$、其余三个门槛趋零的一列违反前缀，抽取经验极限。在 (2) 中同时要求 $D_0$ 小于固定有限数、$v_0$ 超过固定正数、固定非负光滑内窗的负四阶累积量超过固定正数，仍有正概率。开集下极限及内窗与 $d_j$ 的比较给出矛盾。

在 $\mathcal F$ 中只保留每个 $0\le i<j$ 都有
$|\mathcal F\cap(i,j]|\ge c_0(j-i)/2$ 的末端 $j$。从最右违反指标开始删去一段见证区间，再在余下指标中向左重复。所取不交区间删去的 $\mathcal F$ 指标数至多为整个前缀长度乘 $c_0/2$。于是剩余集 $\mathcal E$ 仍有正下密度，且 $L_j-L_i\ge\zeta c_0(j-i)/2$，证明 (1) 第一行。第二行用[末端二荷振幅 (5)](charge.md#真二荷及面窗)。第三行用
$$
             X_r\le r^{3/2}w_i 2^{V_i},\qquad
             X_R\asymp R^{3/2} w_j 2^{V_j}
$$
即可。可以随时减小 $\delta$。

## 只检验真实末端的上尾

令 $u_j=2^{3j/2}b_{2^j}$。若
$$
          \lim_{M\to\infty}\liminf_{n\to\infty}
                \frac{\#\{1\le j\le n:u_j>M\}}n=0,                  \tag{3}
$$
则存在一份**非高斯双向复返场**，由一条同时满足
$$
          X_s/X_R\le C(s/R)^{3/2+\delta/2}
                              \qquad(1\le s\le R)                    \tag{4}
$$
的原格列给出。其两向盒质量指数在 $[3/2+\delta/2,2)$。特别原二点分片常数延拓局部强平方收敛，原格单层磁迹亦收敛。这是[同列选择](../slope.md#合并两种选择时的精确损失)的另一项充分条件。

事实上
$$
 w_i=\max_{l\le i} 2^{-(\rho-3/2)(i-l)}u_l .
$$
取 $\omega=\min(\delta/2,\rho-3/2)$，在 $j$ 处记 $U_j=\max_{l\le j} 2^{-\omega(j-l)}u_l$，则 $w_i\le 2^{\omega(j-i)} U_j$ 对所有 $i\le j$。若 $U_j>M$，某个 $l\le j$ 有 $u_l>M2^{\omega(j-l)}$。由 $b$ 递减，$u_{l-h}\ge2^{-3h/2}u_l$。因此在从 $l$ 倒退 $\lfloor(2\omega/3)(j-l)\rfloor$ 个指标内都满足 $u_i>M$。取 $M>u_0$，这一段不会跨过零号。把该段延长到 $j$ 后，仍有固定正比例的指标满足 $u_i>M$。按上节相同的不交区间计数，
$$
            \#\{j\le n:U_j>M\}\le C_\omega\#\{l\le n:u_l>M\}.
$$
故在 (3) 下有固定 $M$ 及一列前缀，使 $\mathcal E$ 中 $U_j\le M$ 的指标占此前缀固定正比例。由 (1) 即得 (4)，中间整数半径按单调性补齐。补充相应的普通历史常数作坐标，取经验极限后用闭条件保留正比例，四点下界如[半次纪录的选择](record.md#在互不相交的两类表上付费)。在其中取复返支撑点即可得到上述结论。

若保持同一模型的假设而同列结论对任意严格大于三半的回看指数均不成立，则必有
$$
 \begin{gathered}
     \lim_{R\to\infty}\frac{\log Y_R}{\log R}=0,\qquad
     \lim_{R\to\infty} Y_R/\log R=\infty,\qquad Y_R=\sum_{Q_R}K,\\
      \lim_{M\to\infty}\liminf_n n^{-1}\#\{j\le n:u_j>M\}
                                      \ge c/(2 C_\omega)>0 .
 \end{gathered}                                                      \tag{5}
$$
最后一式直接由上述证明，$c$ 是 (1) 的下密度。它按一范数壳求和给第二个极限。第一个极限由[二荷和的正增长纪录](../winding/record.md#同一列的两个性质)取逆否命题，若有严格正上指数，则在一列前缀上有正比例的 (4) 型指数及统一四点亏损，同样可以取复返。这里 (5) 是尚须排除的情形。

即便落在 (5)，(1) 对每个 $j\in\mathcal E$ 仍给出
$$
          X_s/X_R\le C(s/R)^{3/2+\delta/2}
                       \qquad(1\le s\le R\,Y_R^{-1/\delta}).
$$
这是由 $w_i\lesssim\sqrt{Y_R}$ 得到的。此时 $R\,Y_R^{-1/\delta}=R^{1-o(1)}$，但最后一段的二点平方质量仍需单独控制，不能由固定的相对幂次范围传给局部平方收敛。
