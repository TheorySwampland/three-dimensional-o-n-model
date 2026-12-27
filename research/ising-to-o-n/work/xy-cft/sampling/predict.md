# 实际匹配后验在一个加权局部空间中的压缩

**原格及固定律推导，待复核。** 使用[同一实际访问的乘积](visit.md)、[固定字母真实重块](../relative/matched.md)和[固定律反向预测](../relative/reverse.md)。不假设 W。本页给一种用实际样本估计 [R28 (13)](../relative/matched.md#真实根规格的加权入口) 的办法。保留均方，但在每种支撑半径上选一份大于等于一、有略高于一阶矩的权，不使用原格自由盒范数。

## 结论

$\gamma>1/2$ 如[小接线严格幂](../smoothing/pin.md)。先取
$$
                 1<\sigma<2\gamma,\qquad
                 1<p<2\gamma/\sigma .
$$
将[实际更新](../relative/matched.md#结果)中的固定奇数 $b$ 取足够大。在任一段实际访问中，写 $Y^j$ 为第 $j$ 层字母，$q_j$ 为该层的律。定义
$$
             \mathcal L_j F=E[F(Y^j)\mid Y^{j+1}].
$$
格子按各层单位计，$B_r$ 为中心半宽 $r$ 的字母盒。可固定大整数 $A$，置 $r_k=A 2^k$，$k=0,1,\ldots$。有每层每个半径的权 $V_{j,k}=V_{j,k}(Y^j)$，
$$
                  V_{j,k}\ge1,\qquad
                   \|V_{j,k}\|_{L^p(q_j)}\le2 .                    \tag{1}
$$
取 Banach 空间 $\mathcal B_j$，范数为
$$
 \|F\|_{\mathcal B_j}
      =\inf_{F=\sum_k F_k}
            \sum_{k\ge0} 2^{\sigma k}
              \big(E[V_{j,k}|F_k|^2]\big)^{1/2},\qquad
                   F_k\text{ 只读 }Y^j_{B_{r_k}} .                 \tag{2}
$$
和在真实 $L^2$ 中取。记 $d=\lfloor\log_2 b\rfloor-4$。每一支在 $B_{r_k}$ 的 $F$ 有
$$
 \boxed{\qquad
   \|\mathcal L_j F\|_{\mathcal B_{j+1}}
       \le C\, 2^{\sigma(k-d)_+}
                              \big(E[V_{j,k}|F|^2]\big)^{1/2}.
        \qquad}                                                    \tag{3}
$$
$C$ 可在选 $b$ 前固定，$A$ 在 $b$ 和通道以后选，均不随访问长度变化。因而大半径 $k\ge d$ 的各项从 (2) 到下一层可直接付 $C' b^{-\sigma}$。小半径部分只用同一个有限盒的输入。这里每个输出都是真实条件均值，未把给定有限盒后验和给定整表后验等同。

取上述访问实现的任意一份[平稳固定律](../relative/reverse.md#测试空间及结论) $q$，可令 $V_{j,k}=V_k$ 和 $\mathcal B_j=\mathcal B$ 不随 $j$ 变。对某个 $\delta>0$ 有
$$
      \boxed{\qquad
          \|\mathcal L^t F-qF\|_{\mathcal B}
                       \le C_* e^{-\delta t}\|F\|_{\mathcal B}
                                       \qquad(t=0,1,\ldots).
            \qquad}                                                \tag{4}
$$
这里 $\mathcal L$ 是该固定律的后验预测。$C_*,\delta$ 可依赖选定的律及全部固定参数。(4) 给一个 Banach 空间上的有界逆，没有高次半径损失。未把这个逆当成正向规格导数的逆。

## 乘积中保留每个半径所覆盖的层数

先说明[实际乘积 (2)](visit.md#结论)的一项加强。取第 $j$ 层 $0\le h_j\le1$，满足该文 (1)，参数为 $n_j\ge N$。另给整数 $0\le t_j\le C_b\log(2+n_j)$。则对固定 $s<4\gamma$，取 $N$ 充分大可得
$$
   E\prod_{j\in J} h_j
                 \ \le\ b^{-s\, |\bigcup_{j\in J}[j,j+t_j]|}.      \tag{5}
$$
右边按整数层计数，区间可伸到所用的最后一份实际报告以外。各层的函数均预定，可以彼此不同。

用该文证明的 $L=1$。在[配给见证的区间 (6)](visit.md#互离时的实际积)中将右长度 $v$ 扩大至至少 $t_j$，仍有 $v\le\epsilon^2 w$。设所有指定的例外事件 $A_j$ 都发生，各取一枚见证。对每个被 $[j,j+t_j]$ 覆盖的整数 $x$ 任选一个覆盖它的 $j$，在该见证区间中以 $x$ 代替原来的中心，左段长度至多 $(1+\epsilon^2)w$，右段仍至多 $\epsilon^2 w$。该区间在[最优不交权和的增量](visit.md#单侧区间的取舍)下质量仍至少 $w$。照原证明分左、右两类，至少可选到并集整数个数乘 $1-C\epsilon$ 的不交权和。同一个见证可以供多个 $x$ 指向，但在不交方案和对见证的取并中始终只出现一次。故该文 (9) 指数内的层数可以换成并集大小。未发生 $A_j$ 的项各至多 $C e^{-c n_j}$，可覆盖丢去的 $1+t_j$ 枚整数并留任意固定余量。先留严格大于 $s$ 的指数，再增大 $N$ 吸收二项和，得 (5)。

(5) 也适用于上述平稳固定律与它的前后链。事实上所用的多盒事件是有限字母柱，固定任意多个层号、见证半径及事件函数后，按[实际入口实现](../relative/matched.md#真实报告环的分隔)取联合边缘极限。各层初始的有限柱小概率在逼近中可多留固定倍，再用同一常数的多盒界，最后取极限。可数次取并和 (1) 的逼近只在已经取得的固定律上进行。此处没有为无限表函数另作连续性假设。

## 两份输出条件律和一份权

下文暂时略去 $j$。用 $X,Y$ 表相邻细、粗字母。在输出半径 $r_l$ 处写 $\mathscr D_l=\sigma(Y_{B_{r_l}})$。细输入侧取由 $B_{\lfloor r_l/2\rfloor}$ 中全部粗格胞所含的细字母合成的记录 $Z_l$。令
$$
 \begin{aligned}
       \mu_y&=\mathcal L(Z_l\mid Y=y),\qquad
       \mu_{l,y}=\mathcal L(Z_l\mid\mathscr D_l)(y),\\
       D_l(y)&=\|\mu_y-\mu_{l,y}\|_{\rm TV}.
 \end{aligned}
$$
此处 $\mathcal L(\cdot\mid\cdot)$ 表条件律。由[匹配分隔 (1)](../relative/matched.md#结果)，$E D_l\le C e^{-c r_l}$。若将 $\mu_y$ 换成给定 $Y_{B_r}$ 的核，$r\ge 2r_l$，则 $D_l$ 在一阶平均中的误差至多 $C e^{-c r}$。两次都只用同一个真实样本上的条件总变差，许可内端保留细字母。

给 $U=U(Y)\ge1$ 且 $\|U\|_p\le4$，取 $P_l^U$ 为按 $U\,dq_Y$ 在 $\mathscr D_l$ 上的正交投影。置
$$
       h_l(U)=\tfrac12\big(D_l+
                        \min(1,E[U D_l\mid\mathscr D_l])\big).
$$
这些函数在 $[0,1]$ 中，满足 (5) 所需的[一阶小量和局部逼近](visit.md#结论)，$n_j=r_l$。确实后一项只读 $B_{r_l}$，其期望至多 $4(E D_l)^{1-1/p}$。第一项使用前段的逼近。常数一致，虽 $U$ 本身可以读全部粗表。

若 $F=F(Z_l)$ 且 $G=E[F\mid Y]$，则
$$
      \boxed{\quad
     E[U|G-P_l^UG|^2]
                      \le C E[|F|^2 U h_l(U)] .
            \quad}                                                 \tag{6}
$$
为此，在给定 $\mathscr D_l$ 后，两次独立按 $U/E[U\mid\mathscr D_l]$ 乘原条件律抽取整表 $y,z$。用
$$
       |\mu_y F-\mu_z F|^2
          \le 2(D_l(y)+D_l(z))(\mu_y |F|^2+\mu_z |F|^2).
$$
这是对有号测度作 Cauchy，按事件差上确界取总变差。条件方差是差方的一半，乘回 $E[U\mid\mathscr D_l]$，按两份对称性把 $|F|^2$ 留在 $y$ 份。另一份的距离平均至多
$$
    E[U D_l\mid\mathscr D_l]/E[U\mid\mathscr D_l]
                    \le \min(1,E[U D_l\mid\mathscr D_l]).
$$
积分即得 (6)。因此即使需要第二份表，右边也只在同一条实际链上取期望。投影只是用来分解 $G$，未更换 $G$ 的真实后验。

## 逆向定义半径权

选 $\eta>0$ 和 $s<4\gamma$ 使
$$
                     D=2\sigma+\eta<s/p .
$$
取一个充分小的常数 $\theta>0$，只依赖这些参数。有限段最后一层各 $V$ 均取一。已有第 $j+1$ 层的 $V$ 时，记
$$
      U_l= V_{j+1,l}+V_{j+1,l+1},\qquad k_0=(k-d)_+.
$$
用该层 (6) 的 $h_l=h_l(U_l)$，定
$$
 \boxed{\quad
 V_{j,k}=1+\theta E\left[
       U_{k_0}+\sum_{a\ge0}2^{D a}
                         h_{k_0+a}U_{k_0+a}
                               \ \middle|\ Y^j\right].
        \quad}                                                     \tag{7}
$$
各项非负。关键是这给 (1) 的共同上界。证明用反向归纳。假设在严格以后的各层上界已成立，把 (7) 的右端反复展开，只展开每次显式出现的 $U$，$h_l$ 按已选函数保持。按真实链的 Markov 性，每项是给定 $Y^j$ 后一批后续 $h$ 乘积的期望。

具体地，一条经过 $m$ 次期望的项从 $k_0'=k$ 起，每步 $i=1,\ldots,m$ 有两种选择。

* 不取 $h$ 时，$a_i=0$。
* 取 $h$ 时任选 $a_i\ge0$，所读因子是第 $j+i$ 层下标 $l_i=(k_{i-1}'-d)_++a_i$ 的 $h$。

两种情形都令 $k_i'=(k_{i-1}'-d)_++a_i+\epsilon_i$，$\epsilon_i=0,1$ 对应 $U$ 的两项。取 $h$ 的步组成 $I$。系数是 $\theta^m 2^{D\sum a_i}$。由 (5) 和条件 Jensen，这条路径的条件期望在 $L^p$ 中至多
$$
                      b^{-s M/p},\qquad
            M=\left|\bigcup_{i\in I}
                         [i,i+\lfloor l_i/d\rfloor]\right| .         \tag{8}
$$
确实 $r_{l_i}=A2^{l_i}$，所需右长度只有对数级。$A$ 充分大时所有小概率门槛同时满足。这里 $I$ 为空则 $M=0$。

有确定的不等式
$$
                              \sum_i a_i\le d M .                   \tag{9}
$$
置 $z_0=0$，$z_i=(z_{i-1}-d)_++a_i$，末步后继续取 $a_i=0$ 直到归零。则 $\sum_i\min(d,z_i)=\sum_i a_i$。每一处 $z_i>0$，取最后一次有正 $a_t$ 的步，必有 $t\in I$ 且 $z_t\le l_t$，于是 $i\le t+\lfloor l_t/d\rfloor$。这就给 (9)，也解释了为什么在 (5) 中需要把末条区间延到访问的终点之外。

由 $d\le\log_2 b$，这条路径含系数的范数至多
$$
                         \theta^m 2^{-(s/p-D)\sum_i a_i}.
$$
选
$$
          2\theta\left(1+\sum_{a\ge0}2^{-(s/p-D)a}\right)\le1/2 .
$$
逐路径求和，连同长度为零的常数项，$L^p$ 范数至多二。因所有项非负，可先取有限个分支，再用单调收敛。这证明 (1)，同时验证 (7) 有限。

若各层同律且转移相同，(7) 是同一个保序运算。选用 $\min(1,E[U D_l\mid\mathscr D_l])$ 而不直接保留条件比，正是为了保序。从全一开始反复作用，逐点非降且有 (1)。单调收敛给满足 (7) 的同一族 $V_k$。所用的单点版本可在可数个下标上一并选取。

## 各支撑的投影差

固定输入 $F$ 支在 $B_{r_k}$。每个 $l\ge k_0$ 时，$F$ 均只用 $Z_l$，因为所需粗格胞半宽至多 $\lceil r_k/b\rceil+1$，小于 $r_l/2-1$。取 $G=\mathcal L_j F$，$G_l=P_l^{U_l}G$。$G_{k_0}$ 是首项，随后取 $G_{l+1}-G_l$。$G$ 有界，因 $F$ 是有限字母柱。由 (6)、Hölder 及 $E h_l\le C e^{-c r_l}$ 知 $G_l\to G$ 于真实均方。

首先
$$
                 E[V_{j+1,k_0}|G_{k_0}|^2]
                         \le E[|F|^2U_{k_0}].
$$
对相邻差，$V_{j+1,l+1}$ 同时被 $U_l,U_{l+1}$ 上盖。用 (6) 得
$$
        E[V_{j+1,l+1}|G_{l+1}-G_l|^2]
             \le C E[|F|^2(U_l h_l+U_{l+1}h_{l+1})].
$$
将这些项按 (2) 的权求和，平方时用 Cauchy 及 $\sum_{a\ge0}2^{-\eta a}<\infty$。于是
$$
 \begin{aligned}
        \|G\|_{\mathcal B_{j+1}}^2
           &\le C 2^{2\sigma k_0}
             E\!\left[|F|^2
               \left(U_{k_0}+\sum_{a\ge0}2^{D a}
                          U_{k_0+a}h_{k_0+a}\right)\right]\\
           &\le C\theta^{-1}2^{2\sigma k_0} E[|F|^2 V_{j,k}].
 \end{aligned}
$$
这就是 (3)，常数独立于 $b,A$。

## 固定律上的指数收敛

(2) 是各个有限维均方空间的加权 $\ell^1$ 和按求和映射取商，因此完备。其单位球在真实 $L^2$ 中紧且闭。确实，取近最优分解，各固定项在有限维中可取共同收敛子列，半径下标大于 $k$ 的余和的二阶范数至多 $C2^{-\sigma k}$。逐项取极限并用 Fatou 即得。

由 (3)，单位球的 $\mathcal L$ 像包含在一份紧集 $K$ 加半径 $\alpha=C_1 b^{-\sigma}$ 的同一单位球内。确实用范数和至多二的分解，$k<d$ 各项总和的像在一个有界有限维集合内，其余项按 (3) 估计。可在所有选择前令 $b$ 大到 $3\alpha<1$。于是
$$
          \|\mathcal L F\|_{\mathcal B}
                  \le 3\alpha\|F\|_{\mathcal B}+ C_2\|F\|_2 .       \tag{10}
$$
否则有单位球中 $F_i$ 满足 $\|F_i\|_2\to0$ 而左边大于 $3\alpha$。写 $\mathcal L F_i=g_i+w_i$，$g_i\in K$，$\|w_i\|_{\mathcal B}\le\alpha$，取 $g_i\to g$ 于 $\mathcal B$。真实均方收缩给 $w_i\to-g$ 于 $L^2$，由上面的闭性，$\|g\|_{\mathcal B}\le\alpha$。故左边上极限至多 $2\alpha$，矛盾。

[擦去初始中心 (4)](../relative/reverse.md#擦去初始中心)对半宽 $r_k$ 的任一项给
$$
        \|\mathcal L^t F_k-qF_k\|_2
                   \le C(1+r_k)e^{-c t}\|F_k\|_2.
$$
因 $\sigma>1$，相加得 $C_A e^{-c t}\|F\|_{\mathcal B}$。对居中的输入逐步用 (10)，求两条几何级数的卷积，得到 (4)。对一般输入先减常数，均值泛函连续，常数函数属于 $\mathcal B$。

(4) 在中心化空间给 $1-z\mathcal L$ 的有界逆，$|z|\le1$。允许的空间依赖固定律、通道及其各个有限半径投影。对于不同实际访问，(3) 未产生一张共同的解析坐标图。尤其未证明相邻先验的真实得分在这些加权空间有相对紧的半径尾。
