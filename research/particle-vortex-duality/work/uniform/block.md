# 给定一张荷表和实源后的能量块

**研究推导，待复核。** 延续[真实带荷实倾斜](tilt.md)与[消角区的旋度平方](variance.md)。当磁荷按自己的总质量归一，不能再以指数小误差以外的绝对误差直接除回分母。下面将该代价计入块长。

## 参数和结论

取 $c\ge c_0>0$，冻结质量 $R^{-2}\le M=M(c)\le C/R$，$\lambda v^2\ge L_0$。实边表 $t$ 和整数零和荷 $q$ 支在 $Q_{CR}$，$\|q\|_1\le C,\ \|t\|^2\le C R$。令
$$
       p=\log(2+R)+\|t\|^2,\qquad
       L=\lceil A p/M\rceil,\qquad v\ge L,
$$
$A\ge1$ 为固定数。取 $|J|\le C_1 L^3$ 条链，$T'$ 表将 $T=*d$ 中 $J$ 的列置零，$T_J$ 为所关列。定义
$$
          Y=n+T'b/(2\pi),\qquad B(Y)=\|T_J^\mathsf T Y\|^2 .
$$
撇号表以 $Y$ 替代 $X$ 的模型，保留全部协变标量跳跃。记 $m=E'_0 B$ 为撇号**无源真空**均值；$P'_{q,t}$ 用 $[q;e^{(t,Y)}]'$ 归一。每层先送周期，则存在 $a,C'>0$，
$$
      \boxed{\quad
          E'_{q,t}\exp\big(a|B(Y)-m|/L^2\big)\le C'.
         \quad}                                                    \tag{1}
$$
此式也可在有限环面中取上极限，$m$ 随各环面而取。特别当 $v/L\to\infty$，任意固定 $K$ 有
$$
        E'_{q,t}\left|e^{K(B-m)/v^2}-1\right|^2\le C_K L^4/v^4 .
                                                               \tag{2}
$$
(1) 未假设 $MR$ 有正下界。给定 $q,t$ 后仍以真空均值为中心。

## 任意方向的小倾斜

保留同一模型，在真空中插入 $e^{sB(Y)}$。若 $|s|\le a_1M^2$，所用面方差 $A_s=(c^{-1}I-2sT_J T_J^\mathsf T)^{-1}$ 满足
$$
          (c-C|s|)I\preceq A_s\preceq(c+C|s|)I .
$$
取 $a_1$ 足够小。对 $|s|\le s_*\le a_1 M^2$，所有这些真空的 $Y$ 协方差矩阵 $V_s$ 居于
$$
       V_{b_-}^{\rm V,per}\preceq V_s
         \preceq V_{b_+}^{\rm V,per}+C v^{-2}I,\qquad
          b_\pm=c\pm C_2(s_*+v^{-2}).
                                                               \tag{3}
$$
这里 $C_2$ 足够大，$R$ 也取充分大，因 $v^{-2}=o(M^2)$。证明与[消角区的矩阵比较 (3)](variance.md#逐链估计)相同，下端先用冻结 $A_s$ 再降到 $b_-$。该处协方差计算对 $s$ 的正负都适用。

$b_\pm$ 的质量与 $M$ 可比，由[平方质量连续模](slope.md#结论)。端点差逐面在送周期后至多 $C(s_*+v^{-2})/M$，用[能量行和](energy.md#温度块的指数矩)积分。差矩阵半正定，每根 $T_l$ 只有四个非零元。故如 (3) 取 $s_*=|s|$ 后沿零至 $s$ 积分，
$$
    \log E'_0 e^{s(B-m)}
              \le C L^3 |s|(|s|+v^{-2})/M+o_{\rm per}(1).
                                                               \tag{4}
$$
周期误差只由固定端点给出。以真空为分母的任意 $[q;e^{s(B-m)}]'$ 仍有相同的上界，因为多出因子是倾斜后荷比 $z_{A_s,T'}(q)\le1$。后者由 Poisson 求和的正角表示取模。

## 从未归一的荷比恢复条件概率

在原模型与撇号模型中均有
$$
          [q;e^{(t,Y)}]'\ge e^{-C p},\qquad
                   [q;e^{(t,X)}]\ge e^{-C p}.                     \tag{5}
$$
确实 $[q;1]$ 与 $[q;1]'$ 都以冻结 $c$ 处的荷比下控，由[矩阵夹逼](magnetic.md#把矩阵夹逼用于带荷总质量)。[整层下界和点荷合并](tilt.md#无实倾斜时)给后者至少为 $R^{-C'}$。再用 Cauchy–Schwarz，
$$
         [q;1]'^2\le [q;e^{(t,Y)}]'[q;e^{-(t,Y)}]',
$$
及负源上的高斯支配便得 (5)。有限环面上先固定该层，再使周期足够大即可。真空无荷无源的特例亦包括在 (5) 中。

现在取 $s=\pm a_2 M^2/p$。对式 (4) 中的 $2s$，第一项至多 $C p$，因 $L\asymp p/M$。因此
$$
  \begin{aligned}
     E'_{q,t}e^{s(B-m)}
      &\le e^{C p}\left([q;e^{2(t,Y)}]'[q;e^{2s(B-m)}]'\right)^{1/2}
       \le e^{C' p}.
  \end{aligned}
$$
周期误差可在此先吸收进 $C'$。$|s|L^2\ge a_3 p$。取正负两式、将指数缩到 $a/L^2$ 后用 Jensen，就得到 (1)。再用 $|e^x-1|\le |x|e^{|x|}$ 得 (2)。

## 改动边窗时还能使用的尾界

以下 $I$ 为至多 $C L^3$ 个面，$S$ 为至多 $C L^3$ 个站。给定任意 $D>0$，则在原格和撇号的 $q,t$ 概率中，除至多 $e^{-Dp}$ 的事件外，
$$
   \begin{aligned}
        &\sum_{i\in S}(r_i^2-v^2)^2\le C_D L^3/\lambda,\qquad
           \max_{i\in S}|r_i^2-v^2|\le C_D\sqrt{p/\lambda},\\
        &\sum_{e\in I} Y_e^4\le C_D L^3,\qquad
            \max_{e\in I}|Y_e|\le C_D\sqrt p,\\
        &\left|(T_J T_J^\mathsf T t,Y)\right|\le C_D p .
   \end{aligned}                                                   \tag{6}
$$
最后一行在原格中须把 $Y$ 写成 $X$ 再扣 $T_J b_J/(2\pi)$。以下解释这一差额。

第一行用[整块半径界](radial.md#结论)，再按 (5) 和 $2t$ 的高斯支配恢复倾斜，至多付 $e^{C p}$ 乘原概率平方根。第二行先用各自面场 $Z=Y,X$。无源时对任一 $k$ 元子集 $U\subset I$，以标准高斯源求平均，得到 $[q;e^{a\sum_{e\in U}Z_e^2}]\le e^{Ck}$。按同一代价恢复倾斜，再对 $\binom{|I|}{k}$ 个子集取并，按大小递减的第 $k$ 项满足
$$
            |Z|_{(k)}^2\le C_D\big(\log(e|I|/k)+p/k\big).
$$
这里可将 $C_D$ 增大以对全部 $k$ 同时成立，因 $\log(2+L)\le C p$。各项平方求和至多 $C_D(|I|+p^2)$，而 $p^2\le C L^3$。在原格中再用逐面 $|X-Y|\le 2$。第三行若用 $Z$，由单个线性源的高斯支配和 $\|T_J T_J^\mathsf T t\|\le C\sqrt p$ 立得。

为在第三行把 $X$ 换回 $Y$，只需界住 $T_J^\mathsf T T_J T_J^\mathsf T t$ 接触的链角。它们至多 $C R^3$ 根，且一范数至多 $C R^{3/2}\sqrt p$。单独的二范数尾比一范数估计更方便。给定 $n,r,b_{J^c}$，有
$$
          X=Y+T_J b_J/(2\pi) .
$$
在首两行的好集上，若 $S$ 已包括接触 $J$ 的各站、$I$ 已包括接触 $J$ 的各面，每一根链在其余角给定时，正密度为
$$
        \text{常数}\cdot
             \exp\{\rho_l\cos b_l+\alpha_l b_l-\beta_l b_l^2\},
     \quad \rho_l=r_i r_j\ge v^2/4,\quad
          |\alpha_l|\le C_D\sqrt p,\quad 0\le\beta_l\le C .
$$
这由 $Y$ 的最大值、$\|t\|\le C\sqrt p$ 及其余角在主值区间直接得到。将链按任两根同色不在同面着色。给定其它颜色，每色内条件独立，单链估计
$$
      E(e^{s b_l}\mid\text{其余})
         \le\exp\{C(s^2+|\alpha_l s|)/v^2\}
$$
对一切实 $s$ 成立。确实无 $\alpha_l$ 时由偶矩的高斯界得全轴二次上界；对数矩母函数为偶凸函数，其导数在 $x>0$ 处至多以 $2x$ 的函数值除 $x$，故可在有 $\alpha_l$ 时积分导数。条件在 $n,r,b_{J^c}$ 后按颜色 Hölder，因此除 $e^{-Dp}$ 外，线性表 $a$ 的偏移至多
$$
                 C_D\left(\sqrt p\,\|a\|/v
                             +\sqrt p\,\|a\|_1/v^2\right).
                                                               \tag{7}
$$
取 $a=T_J^\mathsf T T_J T_J^\mathsf T t/(2\pi)$ 得不超过 $C_D p$，因 $v\ge L\gtrsim R$。这就证明 (6)。对未覆盖 $J$ 的初始 $I,S$，先扩大到覆盖集合，规模不变。
