# 单位方圈和单键在同一批尺度上的比较

**格点定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。用真实正弦角流
$$
       j_i(x)=\beta_\chi\sin(\theta_{x+e_i}-\theta_x),\qquad
       L_i(x)=\nabla_j j_k(x)-\nabla_k j_j(x),
$$
其中 $(i,j,k)$ 为循环排列，$\nabla_j$ 为向前差分。$L_i$ 只在垂直于 $e_i$ 的一个单位方圈上读数。取
$$
       N(t)=-E[j_i(0)j_i(t e_i)],\qquad
       D(t)= E[L_i(0)L_i(t e_i)],\qquad t\ge1.
$$
两者在各自的中面都是反射平方，因而非负，且由正转移不增。下文用 $D$ 的六次幂作[磁场四点比较](square.md)的基准。这一步不要求双磁点测到守恒向量，更不要求非零应力或共形。

## 加权上确界

固定 $0<\eta<1$ 使无源整数流协方差 $K$ 满足
$$
                    |K_{ij}(x)|\le C(1+|x|)^{-3-\eta}.
$$
这样的 $\eta$ 由[平面绝对和与单步估计 (8)](../../ward/step.md#从平面绝对和到各向点态上界)及[严格磁幂](../../large-charge/magneticpower.md)取得。置
$$
 \begin{gathered}
        a_n=2^{4n}N(2^n),\qquad d_n=2^{6n}D(2^n)
                          \quad(n\ge1),\qquad a_0=d_0=1,\\
        w_m(n)=2^{\alpha(m-n)_++\gamma(n-m)_+},\qquad
        0<\alpha<1,\qquad 1-\eta<\gamma<1,\\
        A_m=\sup_{n\ge0} a_n/w_m(n),\qquad
        B_m=\sup_{n\ge0} d_n/w_m(n) .
 \end{gathered}
$$
则 $d_n\lesssim 2^{(1-\eta)n}$，两份上确界都达到，且
$$
       \boxed{\qquad A_m\asymp B_m\qquad(m\ge1).\qquad}             \tag{1}
$$
特别地，两种读数的无损上界 $N(t)\lesssim t^{-4}$ 与 $D(t)\lesssim t^{-6}$ 等价。不预设上界时仍有常数 $c,\delta>0$ 给出
$$
    \boxed{\qquad
       \liminf_{M\to\infty}\frac1M
            \#\{1\le n\le M:2^{6n}D(2^n)\ge c\}\ \ge\delta .
                 \qquad}                                           \tag{2}
$$

## 由轴向读数控制全核

横向读数分别取 $E[j_i(0)j_i(t e_j)]$ 和 $-E[L_i(0)L_i(t e_j)]$，$j\ne i$。方圈在穿过一条边方向的法向反射下反号，整体反射到同一方圈的平移上。故两种横向读数在 $t\ge2$ 也是非负不增。对任一类型的横向读数 $U$ 和同类轴向读数 $V$，
$$
               U(t)\le\sqrt{U(\lfloor t/4\rfloor)V(\lfloor t/4\rfloor)}
                              \qquad(t\ge32).
$$
在 $x_i+x_j$ 为最接近两中心中值的整数处作面对角反射 Cauchy，镜像的轴由 $i$ 换为 $j$，每份配对沿 $e_j$ 的间距至少 $t/2-2$。再在各份的 $e_j$ 中面附近作反射 Cauchy，可取最近的整数或半整数切面，两项各得一份轴向和一份横向反射平方。常数宽度的端点移动由上述四分之一间距吸收。这也就是[单键的两次反射](../../ward/trace.md#横轴的正下密度)。

先用单键版。以 $w_m(n)2^{-4n}$ 除各二幂横向读数，再取上确界 $Z$。此量因严格幂界有限，且 $Z\lesssim A_m+\sqrt{Z A_m}$，前几步由 $a_0=1$ 支付。故 $Z\lesssim A_m$。沿最大间距坐标的中面反射，就有
$$
           |K_{ij}(x)|\lesssim A_m w_m(n)2^{-4n}
                      \qquad(2^n\le 1+|x|_\infty<2^{n+1}).          \tag{3}
$$
协方差在互异键上等于真实角流配对的相反数，同键另有一项有界常数。

在 $D(t)$ 的两端各有一次**横向**差分。取 $e_i$ 正转移，留出至少 $t/3$ 的中间热隙，[联合谱锥](../../ward/flux/cone.md)将两个差分乘子的费用控制在 $C t^{-2}$，两端范数用距离至少 $t/4$ 的横向单键反射平方。故 $B_m\lesssim A_m$，单键严格幂界同样给 $d_n\lesssim 2^{(1-\eta)n}$。在横向方圈配对中差分允许沿转移轴，保留中间空隙后每次仍只付 $C/t$，由 $|1-e^{-E}|e^{-ctE}\le C/t$ 即得。故方圈的横向读数也至多 $Ct^{-5-\eta}$。

以 $I$ 表无源整数流，以 $R$ 表 $\operatorname{curl} I$ 的协方差矩阵核，旋度采用 $L$ 所用的差分。互不相交的方圈上 $R$ 等于 $-E[L L]$。对方圈重复上一段的横向上确界及最大间距反射，得到
$$
          |R_{ab}(y)|\lesssim
             \min\big\{B_m w_m(n)2^{-6n},\,2^{-(5+\eta)n}\big\}
                     \quad(2^n\le 1+|y|_\infty<2^{n+1}).           \tag{4}
$$
接触项也计入，仍由 $d_0=1$ 支付。

## 撤去两次旋度

键和方圈的位置都用几何中心，不同分量之间的相对位移在相应平移过的整数格上。写 $p_i=2\sin(k_i/2)$，$M(k)v=\mathrm i p\times v$。则 $M$ 为自伴，$M^2=|p|^2P_{p^\perp}$。对 $k\ne0$，由整数流无散，
$$
   \widehat R=M\widehat K M,\qquad
   \widehat K=|p|^{-4} M\widehat R M .                              \tag{5}
$$
这里 $\widehat K$ 连续，在零动量为零，因为它湮灭 $p$，且可沿三个轴趋零。于是 $\widehat R=o(|k|^2)$。由 (4) 有绝对二阶矩，故 $R$ 的零、一、二阶矩逐个分量全为零。又因中心反演，$R_{ab}(y)=R_{ab}(-y)$。

记 $G_{ia,bj}$ 为 $M_{ia}M_{bj}/|p|^4$ 的逆变换。在相应的位移格上可延拓为满足
$$
                  |\partial^l G(z)|\le C_l(1+|z|)^{-1-l}
$$
的光滑函数。确实在原点附近分光滑二进频壳，频率 $s$ 的第 $l$ 阶导数项用分部积分至多 $C_{l,N}s^{1+l}(1+s|z|)^{-N}$。其余部分在相应格上任意次快降，可用互离的小凸起延拓。这里采用中心坐标后符号在频率环面上可能换号，位移格的半格相位恰好消掉该号。乘子局部可积，由 (5) 得
$$
                K_{ij}(x)=\sum_{a,b,y} G_{ia,bj}(x-y) R_{ab}(y).
$$
在每个 $a,b$ 中用中心反演及零矩，把 $G(x-y)$ 换成
$$
       \tfrac12[G(x-y)+G(x+y)]-G(x)
                          -\tfrac12(y\cdot\nabla)^2G(x).
$$
设 $r=|x|_\infty\asymp 2^m$，以 $s=2^n$ 记 $y$ 的壳半径。$s<r/8$ 时括号至多 $C r^{-5}s^4$，$s>8r$ 时至多 $C r^{-3}s^2$。中间各壳上绝对值之和至多 $C r^2$，包括 $x\pm y$ 靠近零时。由 (4)，
$$
          r^4 |K_{ij}(x)|\lesssim
                      B_m\sum_{n\ge0}2^{-|n-m|} w_m(n)\lesssim B_m.
$$
也可固定任意 $m$，在 $r=2^l$ 处用 $w_m(n)\le w_m(l) w_l(n)$。这给 $A_m\lesssim B_m$，得 (1)。撤掉二阶矩的作用是排除一个可能支配远处的三次幂项。

## 方圈的正下密度

由[单键下密度](../../ward/density.md)，有正下密度的 $m$ 使 $a_m\ge c_0>0$。由 (1)，这样的每个 $m$ 都有 $n$ 使 $d_n\ge c_1 w_m(n)$。当 $m\le \varepsilon M$ 时，该 $n$ 一定不超过 $M$，只需固定 $\gamma\varepsilon<\gamma-1+\eta$ 的充分小正 $\varepsilon$ 并取 $M$ 充分大。这里用 $d_n\lesssim 2^{(1-\eta)n}$。

把 $0\le n\le M$ 中 $d_n\ge c_1$ 的步分成极大连续段。由于 $D$ 不增，$d_{n+1}\le64d_n$ 对 $n\ge1$ 成立。故 $n$ 所在段的长度 $l$ 满足 $\log_2(d_n/c_1)\le C l$，首段的有限常数可吸收。每段向两边延长自身长度的固定倍数即覆盖所有上述 $m\le\varepsilon M$。这就证明 (2)。
