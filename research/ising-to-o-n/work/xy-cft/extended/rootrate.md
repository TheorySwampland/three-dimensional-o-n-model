# Hellinger 根积的压强等于带荷环算子的对数谱半径

**伸缩不动磁聚点上的研究推导，待复核。** 取 $0<\rho<1$，$a=-\log\rho$。用[完整环](../clock/rate.md#观察和结论)中 $\rho^n<|x|<1$ 上的真空记录 $A_n=(C_n,t)$，$\mu_c$ 是给定 $C_n=c$ 的相位后验。对固定物理荷 $\chi$ 置
$$
       H_{\chi,n}(dc,t)=p_n^C(dc)\sqrt{\mu_c(t)\mu_c(t-\chi)}.
$$
取单元 $\rho<|x|<1$ 内的一份有界非负 $A$ 读数 $F$，允许任意小的严格端点余量，因而其[物理环算子](../clock/word.md#有限字母的转移) $T_\chi(F)$ 可夹在两段正长空白热步内。$F_j$ 为同一份读数缩至 $\rho^j$ 的副本。以 $\operatorname{spr}$ 记谱半径。

## 压强

有
$$
        \boxed{\quad
          \lim_{n\to\infty}\frac1n\log
                 \int \prod_{j=0}^{n-1}F_j\,dH_{\chi,n}
                       =\log \operatorname{spr} T_\chi(F).
             \quad}                                               \tag{1}
$$
取 $\log0=-\infty$。同一公式适用于共同圆环改成两端只差固定档数且仍含全部被测读数的正则方环。$F=1$ 时，
$$
           \lim_{n\to\infty}
               -\frac1{an}\log H_{\chi,n}(1)=d_\chi.               \tag{2}
$$
特别 $F=e^{zB}$，$B$ 为有界实读数，$z$ 为小实数时，(1) 的右端为
$$
              -a d_\chi+z\nu_\chi^A(B)+O_B(z^2).
$$
故对任意 $\epsilon>0$ 有 $c_*>0$ 使
$$
       \boxed{\qquad
       H_{\chi,n}\left\{\left|\frac1n\sum_{j=0}^{n-1}B_j
                                   -\nu_\chi^A(B)\right|>\epsilon\right\}
                       \le C e^{-an(d_\chi+c_*)}.
              \qquad}                                             \tag{3}
$$
可把固定若干层合成一个单元，在两端略掉固定多层。这里估的是未归一根积测度。

## 上盖

两份正测度投影到较小表后，其根积支配原根积的投影，由给定小表的 Cauchy 即得。这里取更短的环时，真空相位平移也和投影交换，因为保留的每份实施者都平移同一特征标。特别只要保留同一份内层实施者，在圆、方两环之间夹逼就可用此单调性。

在给定共同环内取一只正则方环，内片、外框边长分别与 $\rho^n,1$ 可比。略去首尾固定 $k$ 层，$k$ 充分大，使余下的整段可用[根积的转移上盖 (1)](rootphase.md#夹在两个转移之间)。于是对每个 $0<\theta<1$，
$$
       \int\prod_{j=0}^{n-1}F_j\,dH_{\chi,n}
        \le \|F\|_\infty^{2k} C_\theta
                        \|T_\chi(F^{1/\theta})^{n-2k}\|^\theta .
$$
按谱半径公式，左侧的 $n$ 次根上极限至多为
$\operatorname{spr}(T_\chi(F^{1/\theta}))^\theta$。令 $\theta\uparrow1$，用算子范数连续和谱半径上半连续即得上界，包括谱半径为零的情形。

## 反向用端点的稠密性

取一只稍大的正则方环覆盖所给环，使[两孔 Cauchy (2)](rootphase.md#夹在两个转移之间)可直接读从 $\rho^n$ 到 $1$ 的整段，内外制备位置 $h=\lambda\rho^n,k=1/\lambda$，$\lambda$ 为充分小的固定正数。两道正则边长允许在固定比例范围内选取，$\lambda$ 不需改变。由前述单调性，写 $T=T_\chi(F)$，即对任意荷为 $\chi$ 的盘内收缩 $X,Y$ 有
$$
       \int\prod_j F_j\,dH_{\chi,n}
              \ge
       \left|\left\langle
          \lambda^{D_{\rm p}}x_1(Y), T^n \lambda^{D_{\rm p}}x_1(X)
                      \right\rangle\right| .                        \tag{4}
$$
两端允许向量的线性包分别稠密于整荷。确实 $x_1(X)$ 的稠密性由盘模定义的图核心及群投影给出，再用 $\lambda^{D_{\rm p}}$ 自伴、单射。亦见[环的两侧模读数](../oddgain/contraction.md#盘模坐标上的锥)。

只须处理 $s=\operatorname{spr}T>0$。因端点余量和[径向热迹](../copy/purity.md#结论)，$T$ 紧。取模等于 $s$ 的特征值的总 Riesz 投影 $P$。$T^nP$ 落在固定有限维算子空间内，且 $\|T^nP\|\ge s^n$。由上述两端的稠密性，可选有限对允许向量，使该空间内每枚算子的范数均由对应矩阵元绝对值的最大者乘一固定常数上盖。又 $\|T^n(1-P)\|=o(s^n)$，故 (4) 右边在这有限对中至少一个达到 $c s^n$。由此得 (1)。此处不要求环算子自伴或其谱半径为简单特征值。

零参数的 $T_\chi(1)=\rho^{D_{\rm p}}|_{\mathcal K_\chi}$，给 (2)。最大特征值为孤立正单根，有正单位底态 $v_\chi$。以 $T_\chi(e^{zB})$ 作范数全纯扰动，零点的特征值导数为
$\langle v_\chi,T_\chi(B)v_\chi\rangle=\rho^{d_\chi}\nu_\chi^A(B)$，用[平稳带荷律 (2)](../clock/word.md#带荷的平稳概率)。故实轴上的对数谱半径有上述展开。对正负小参数用指数 Markov 即得 (3)。
