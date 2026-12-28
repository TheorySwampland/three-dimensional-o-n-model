# 两相位的最优误判与支撑权至多损失平方根对数

**伸缩不动磁聚点上的研究推导，待复核。** 沿用[完整环的两相位对数赔率](odds.md#结论)。$p_n,\bar p_n=\tau_\chi p_n$ 为真空与其平移，$a=-\log\rho$，$d=d_\chi$，$\chi\ne0$。置
$$
 \begin{aligned}
        B_n&=\int \min(dp_n,d\bar p_n)
             =\int\sum_t\min(\mu_c(t),\mu_c(t-\chi))\,p_n^C(dc),\\
        q_n&=\int\sum_t\mu_c(t)\mu_c(t-\chi)\,p_n^C(dc).
 \end{aligned}
$$
$B_n/2$ 是等先验时的最小二元误判概率。对正则方环，$q_n$ 就是已知全部余面后独立抽两份相位，商为 $\chi$ 的[物理支撑权](../pulse/weight.md#用同一对正算子测出全部荷)。

## 结论

用 $\varsigma$ 表[赔率极限中的标准差](odds.md#结论)。有
$$
 \boxed{\begin{array}{ll}
       \varsigma=0: & c\le e^{and}B_n\le C,\\[2pt]
       \varsigma>0: & c n^{-1/2}\le e^{and}B_n
                             \le C n^{-1/2}(\log(2+n))^2 .
       \end{array}}                                                \tag{1}
$$
对不能写成两枚更低能量荷之和的 $\chi$，即
$$
          \chi\notin L+L,\qquad
                        L=\{\eta:d_\eta<d\},
                                                                    \tag{2}
$$
另有
$$
                   c B_n\le q_n\le B_n                             \tag{3}
$$
对充分大的 $n$ 成立。特别 (1) 同时给 $q_n$ 的上下盖。因而此时支撑权对数中 $\log n$ 项的系数只能是零或 $-1/2$。任意非平凡群成员 $g$ 上取值非一的最低荷都满足 (2)。上述结论还允许改成内外端各差固定档数的正则方环。

## 上盖

记 $Q_n=e^{and}\sqrt{p_n\bar p_n}$，$Y_n=\tfrac12\log(d\bar p_n/dp_n)$，则有
$$
                    e^{and}B_n=\int e^{-|Y_n|}\,dQ_n .             \tag{4}
$$
[精确根积上盖 (1)](rootbound.md#结论)已给第一种情形的上界。以下用一条投影估计。若删去一些资料，剩下两份边缘 $p',\bar p'$，令 $Y'=\tfrac12\log(d\bar p'/dp')$，则对任何只读剩余资料的事件 $A$，
$$
          Q_n(A,\ |Y_n-Y'|>t)
                     \le 2 e^{and-t}
                                 \int_A\sqrt{dp'\,d\bar p'} .       \tag{5}
$$
确实给定剩余资料，两个条件概率密度比大于 $e^{2t}$ 时，条件根积至多为较大密度乘 $e^{-t}$。交换两份后相加即可。

现设 $\varsigma>0$。去首尾各 $k=\lceil C_1\log(2+n)\rceil$ 层，$m=n-2k$。所余两律为 $p_m,\bar p_m$，按 (5) 取 $t=C_2\log(2+n)$，$C_2$ 充分大于 $2ad C_1$，则 $Q_n\{|Y_n-Y_m|>t\}=O(n^{-2})$。中间段的量已按其实际位置读取。因此 (4) 至多为
$$
                 Q_n\{|Y_m|\le 2t\}+O(n^{-2}).
$$
按[中间段的 (3)](rootbound.md#结论)，取 $C_1$ 足够大，首项至多为 $C\nu_m\{|Y_m|\le2t\}+O(n^{-2})$。由[小区间上盖 (2)](odds.md#正方差时的小区间)得到 (1) 第二行上界。

## 匹配两段的相反区间

下述下界不要求正方差。固定大整数 $g$，用 $n=2m+g$。可依 $n$ 的奇偶在两个相邻大整数间选择 $g$。用 $A_m\times A_m$ 读两头，中间空 $g$ 层。两段边缘均为 $p_m,\bar p_m,\nu_m$。以下选取一个集合 $G_m$，两段都用同一集合，满足 $\nu_m(G_m)>9/10$。在其中要求
$$
      |Y_m|\le C\sqrt m,\qquad
      c_0\le\frac{d\nu_m}{dQ_m}\le C_0 .
$$
这两项由[二阶界](odds.md#结论)及[密度尾 (1)](rootentropy.md#结论)给出；在 $\varsigma=0$ 时首项改为 $|Y_m|\le C$。还要求 $G_m$ 在 $Y_m$ 反号的保测变换下不变，最后与相应镜像取交即可。所有要求均先以足够高的单段概率实现。

由[两段的矩形好集 (5)](joinphase.md#分离两段的上盖)，在 $G_m\times G_m$ 上可以令两段的 $K_p,K_{\bar p}$ 都在 $[1/2,2]$ 内。为明确以下密度的底测度，先将 $G_m$ 取在 $d\nu_m/dQ_m>0$ 的区域，此处 $p_m,\bar p_m,Q_m,\nu_m$ 彼此等价。在两段积上以 $\nu_m\otimes\nu_m$ 为底，得到
$$
        |Y_{m|m}-Y_m^{(1)}-Y_m^{(2)}|\le C,\qquad
          Q_{m|m}\le C\,\nu_m\otimes\nu_m.                         \tag{6}
$$
这里 $Y_{m|m}$ 是删掉中段后的赔率，$Q_{m|m}=e^{2amd}\sqrt{p_{m|m}\bar p_{m|m}}$。

在同一积上还可要求
$$
         Q_n(A)\ \ge\ c\,(\nu_m\otimes\nu_m)(A)
             \qquad\text{对每个 }A\subset G_m\times G_m.             \tag{7}
$$
左端为两段事件在完整表中的原像质量。说明此步如何避免以固定的总变差误差估计很小的匹配事件。

用[两孔 Cauchy (2)](rootphase.md#夹在两个转移之间)，取同一枚荷为 $\chi$ 的盘内制备 $X$，令 $x_1(X)$ 在底层的投影恰为 $v=v_\chi$。取固定充分小的 $\lambda>0$ 和 $w=\lambda^{D_{\rm p}-d}x_1(X)$。端点放在半径 $\lambda\rho^n$ 和 $1/\lambda$，先用稍大的方环，投回当前圆环时根积只增加。因此对非负测试有
$$
       Q_n(F)\ge c_\lambda\,
              |\langle w,U_n(F)w\rangle|,
       \qquad U_j=e^{ajd}T_{\chi,j}.                              \tag{8}
$$
$\|w-v\|$ 可任意小，先固定这一精度。删中间 $g$ 层时，右侧的矩阵元在两段间插入 $\rho^{g(D_{\rm p}-d)}$。底投影项是两段测度
$\langle w,U_m(\cdot)v\rangle$ 和 $\langle v,U_m(\cdot)w\rangle$ 的乘积。两者分别与 $\nu_m$ 的变差距离至多 $\|w-v\|$，由[整荷收缩](../oddgain/contraction.md#结论)。故可在 $G_m$ 上要求各自密度离一至多 $1/10$，并去掉奇异支撑。对其余谱项，用[矩形好集 (5) 的末句](joinphase.md#分离两段的上盖)保留同样高的 $\nu_m$ 质量。先定好集门槛，再选 $g$ 足够大，使余项在该积上的密度模至多 $1/10$。单段所去掉的质量总计可小于 $1/10$，包括镜像、左右两段取交。于是总密度实部至少 $1/2$，由 (8) 得 (7)。

在 $G_m$ 中将 $Y_m$ 的值分成长度至多一的区间，按正负成对，零点可单列。选取两段落在相反区间的事件 $A$。其乘积概率等于各格质量平方和，按 Cauchy 至少为 $c/\sqrt m$，若 $\varsigma=0$ 则至少为常数。$A$ 上 $|Y_{m|m}|\le C$。按 (5) 和 (6)，
$$
      Q_n(A,\ |Y_n-Y_{m|m}|>t)
                     \le C e^{agd-t}(\nu_m\otimes\nu_m)(A).
$$
$g$ 固定，取 $t$ 充分大仍为固定数，使右侧至多为 (7) 下界的一半。于是 $Q_n$ 在 $|Y_n|\le C+t$ 上至少有前述下界的固定倍数。由 (4) 得 (1) 各下界。

## 最短荷的其余标号

总有 $q_n\le B_n$。设 (2) 成立。在 $Q_n$ 下，除去质量至多 $C e^{-cn}$ 的部分，$t,t-\chi$ 中至少一枚是后验质量的最大者。实际还有
$$
      Q_n\left\{\sum_{j\ne t,t-\chi}\mu_c(j)>e^{-cn}\right\}
                                                         \le C e^{-cn}
                                                                    \tag{9}
$$
对某个较小 $c>0$ 成立。证明如下。写 $j=t-\eta$，$\eta\ne0,\chi$。若 $d_\eta\ge d$，在 $Q_n$ 下有
$$
          Q_n\{\mu_c(t-\eta)\ge e^{-c n}\mu_c(t-\chi)\}
                                                   \le C e^{-c n}.  \tag{10}
$$
当 $d_\eta>d$，直接用根积质量上盖：在所测事件上 $\chi$ 根积至多为 $\eta$ 根积的 $e^{c n/2}$ 倍。若等能，[同能荷的区分](../clock/class.md#结论)给一个有界单元读数，均值不同。它在 $Q_n$ 下偏离本荷均值一份固定量的质量为指数小，由[根积的错误均值 (3)](rootrate.md#压强)。在余下部分，该读数对 $\eta$ 有错误均值，故同一比较仍有严格额外指数。取 $c$ 充分小即得 (10)。

当 $d_\eta<d$，(2) 给 $d_{\eta-\chi}\ge d$，从 $t-\chi$ 这一侧用 (10) 即可。有限表求和得 (9)。于是除指数小量外，$t,t-\chi$ 中至少一枚质量大于 $1/3$，两枚之积至少是较小者的 $1/3$。又较小者总由两枚的根积支配。积分并用 (1) 下界吸收例外，得到 (3)。

最后，正则方环上 $B_n$ 的结论由投影单调性夹逼，因两测度的最小值投到子表后由子表最小值上盖。相位平移和投影交换。对 (9) 的证明只须用方环版的[总质量](rootbound.md#闭合与中间段)与[错误均值](rootrate.md#压强)。因此 (3) 同样成立。
