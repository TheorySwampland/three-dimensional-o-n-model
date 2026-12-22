# 混合累积量中的逐阶抵消

**研究推导，待复核。** 续[多个点窗的累积量方程](appell.md)。在 $\beta_*$ 或 $\beta_{\rm ord}$ 及[原文所取的全格态](radial.md)，对每个固定 $\alpha<3/4$，有
$$
 \boxed{\quad N\to\infty,\quad 1\le R\le N^\alpha
      \quad\Longrightarrow\quad
           \mathbb E D(f,h) F=L^F(f,h)+o(1) .\quad}                  \tag{1}
$$
窗、测试及投影 $L^F$ 如[平方根窗口](window.md)。故有 Gram 表的高斯近似，且 $R\to\infty$ 时有[磁窗四点及变差的严格首项](coefficient.md#结论)。所到的幂次上端与本论证中使用的二点误差 $\rho=N^{-3/4}\log(2N)$ 相配。没有证明固定 $N$ 的非高斯性。

按[两次消项](twice.md)，只须考虑 $N^{1/2}\le R\le N^\alpha$，$1/2<\alpha<3/4$。沿用[上页记号](appell.md#尺度与位置)，特别
$$
        q=A^{-1/3},\quad d=q^{3/2},\quad
         \epsilon\le\lambda q^2,\quad \rho\le\lambda q^3,\quad
         \lambda=A^{-\kappa},\quad q^{1/2}\le\lambda .
$$
用 $[s]_I$ 表示位置上界时，下标 $I=\varnothing$ 的局部项在本文中一律为零。每个 $\lesssim_*$ 允许固定次对数。上界中的有限表阶数预先固定，可以按次数付出不同对数幂。

## 行方程与需消去的项

对任意 $I$，包括空表，在[通用行方程](ladder.md#通用行方程)中取 $T_I$。置 $r=(i,v)$，取[能量系数](contact.md) $d_0=2\sum_z P(z)K(z)-1$，这里 $P$ 是无限时间逆卷积核。令
$$
       \Delta_I(i,v)=\Theta_{I+r}(i)-\epsilon d_0 V_I(i,v).
$$
由[累积量乘法 (2)](appell.md#带标号的测试)，有
$$
 \begin{aligned}
 E_I(i,v)
   &=(1-\delta-d_0)\epsilon^2 V_I(i,v)-\epsilon\Delta_I(i,v)+B_I(i,v)\\
   &\quad-\epsilon\sum_{\varnothing\ne J\subseteq I}
       \{Y_J(i) V_{I-J}(i,v)+\Theta_{I-J}(i) W_J(i,v)\},\\
 (b/b_0)L_i V_I(i,v)&=-\Theta_I(i)g(i,v)+E_I(i,v)+\mathcal G_I(i,v),\\
 \Theta_I&=z_I^F+\mathcal D_A(E_I)+O_*(q^6)
                             -\mathcal D_A(\Theta_I(g-K)).
 \end{aligned}                                                       \tag{2}
$$
$B_I$ 是微分误差。$z_I^F$ 与 $\mathcal G_I$ 只含平滑导数，因为每枚点窗微分后余下的 $T_{I-t}$ 均值为零。由[原来的平滑窗界](ladder.md#通用行方程)及[能量首项 (2)](contact.md)，有
$$
      |z_I^F|\lesssim_* q^6,\qquad |\mathcal G_I(i,v)|\lesssim_*q^{15/2},
                  \qquad |1-\delta-d_0|\lesssim_* \epsilon.          \tag{3}
$$

暂设 $d\le M\le1$，在所需各阶有 $|V_I(i,v)|\lesssim_* M$，窗 $v$ 任意许可。由[梯度表 (3)–(4)](ladder.md#通用行方程)，
$$
 \begin{aligned}
     B_I&=B_I^{\rm sm}+
       \epsilon\sum_{t=(x,u)\in I} B^{x,u}(V_{I-t})+B_I^{(2)},\\
     |B_I^{\rm sm}(i,v)|&\lesssim_* \epsilon q^{15/2}
                                         +\rho q^6\|v\|_1,\\
     |B_I^{(2)}(i,v)|&\lesssim_* \epsilon^2 M[5/2]_I(i).
 \end{aligned}                                                       \tag{4}
$$
$B^{x,u}(V)$ 是[上页 (10)](appell.md#把新点窗取在输出位置)右边去掉 $-z_i^{xu}V(i,j)$，故在列窗 $v$ 上至多为
$C M(\mathbf1_{i=x}+|u_i|)\|v\|_1$，允许对数幂。二次项要用
$|\mathbb E D(i,v)D(i,w)T_{I-t}|\lesssim_* M$。在[乘法式 (2)](appell.md#带标号的测试)第二行把 $Z_i$ 换成 $D(i,w)$，右边每项恰含一个混合行读数，最多用到 $|I|$ 阶，故该估计成立。

## 两个在插入位置用的界

令 $V$ 对称、对角零，取许可窗满足
$$
 \begin{aligned}
     |V(i,v)|&\lesssim_* M,\\
     |V(i,j)-V(i',j)|&\lesssim_* D,\\
     |V(i,v)-V(i',v)|&\lesssim_* D+D'[3/2]_I(i),
                                      \qquad i\sim i',\quad D\ge M/A^4 .
 \end{aligned}
$$
记 $E^{x,u}(V)=B^{x,u}(V)-z_i^{xu}V(i,j)$。则
$$
 \left|\mathcal D_A(E^{x,u}(V))(x)-d_0 V(x,u)\right|
      \lesssim_* D+(\rho+q^6)M+D'[3/2]_I(x).                        \tag{5}
$$
在[插入位置界 (6)](profile.md#在插入位置计算系数)的证明中，只有
$\mathbf1_{i=x}(V(j,u)-V(x,u))$ 用到一般许可窗的一阶差分。写 $j=x+w$，沿由 $w$ 决定、长至多 $3|w|$ 的格路平移作望远镜和。对 $D'$ 的贡献直接取热核和 $P_A$ 的绝对值。于 $l\le\sqrt{1+t}<2l$，每个沿途的平移给出一份 $[3/2]_I$，权重总和至多
$$
  C\int_{\text{本段}}\sum_{y,w}|P_A(y-x)|p_t^y(x)p_t^y(x+w)|w|\,dt
                                                        \lesssim 1.
$$
事实上将第一根热核的衰减与第二根对 $|w|$ 的一次矩合并得 $C l^{-2}$。各权重与 $x,u$ 无关，故保留 $[3/2]_I$，证明 (5)。

还要控制新点窗的纯能量与其投影之差。若 $|a_i|\lesssim_*[3/2]\,(i)$，则
$$
               \|\mathcal D_A(a_i V(i,j))\|_\infty
                                                 \lesssim_* D\sqrt A .\tag{6}
$$
用 $|V(i,j)|\lesssim_* D |i-j|$。两根热核的平均及关于热核中心的 $k\le2$ 阶差分至多 $O_*(D l^{1-3/2-k})$，因为一份距离可由核的尾部付出。再用[有限时间逆卷积 (4)](diagonal.md#有限时间的逆卷积)得一份 $1/l$，乘时间长后每段至多 $O_*(D\sqrt l)$，求和即得 (6)。特别地，系数 $d[3/2]$ 在此只付 $O_*(D)$。

## 先在给定单行界下消项

假设起始有
$$
 \begin{aligned}
        |\Delta_I(i,v)|&\lesssim_* B+q^2 M[1]_I(i),\\
        |\Theta_I|&\lesssim_* B+q^2 M[3/2]_I+q^{7/2} M[1]_I,
                              \qquad q^4 M\le B\le1 .
 \end{aligned}                                                       \tag{7}
$$
取 $B=1$ 由固定阶矩成立。我们证明在损失固定阶数后可将 $B$ 换成 $q^4 M+q^{1/2}B$，其中 (7) 的位置项均可保留。

首先由[纯能量界 (6)](appell.md#不带磁测试的方程)、(2)–(4) 及 (7)，行误差可取两表
$$
 \begin{aligned}
    e&\lesssim_* \epsilon B+
       \epsilon M\{[5/2]_I+d[3/2]_I+q^2[1]_I\},\\
    h&\lesssim_* \rho q^6+\epsilon M[5/2]_I .
 \end{aligned}                                                       \tag{8}
$$
的确 $q^4 M\le B$ 已含能量系数余项及纯能量的一致余项。$\Theta_{I-J} W_J$ 直接用 $W_J$ 有界即可。

按[位置界 (1)–(4)](profile.md#在另一个中心读出)，(2) 末行给出
$$
    |\Theta_I|\lesssim_* q^6+\epsilon\sqrt A\, B+
       \epsilon M\big\{[3/2]_I+d[1]_I+q^2[1/2]_I\big\}.              \tag{9}
$$
此处 $\rho q^6 A\le q^6$，$\rho A$ 也允许吸收原二点误差。最后一个位置项可以按一致上界 $q^4 M$ 计，而 $q^6\le q^4 M$。于是 (7) 的第二行已更新。

为估 $\Delta$，先从 (2) 的单行取差分，终时用 $A^2$，用 (7) 的旧界即可。所得 $V_I$ 可用 (5)–(6)，取
$$
            D=q^2 M+\sqrt A\, B,\qquad D'=\epsilon M\sqrt A .        \tag{10}
$$
逐项看，终值为 $O_*(A^{-3/2})$，$\Theta_I g$ 一致系数付 $O_*(\sqrt A\, B)$，局部系数按[单行乘积 (1)](appell.md#尺度与位置)只付 $O_*(q^2 M)$。$\mathcal G_I$ 及平滑 $h$ 项至多付 $O_*(A(q^{15/2}+\rho q^6\sqrt A))$。$e$ 一致项付 $O_*(A\epsilon B)$，位置项只付 $O_*(\epsilon M)$。$h$ 的位置项在单点列上同样只付 $O_*(\epsilon M)$，在一般窗上由[热核差分的位置界](profile.md#在另一个中心读出)付 $O_*(D')[3/2]_I$。这说明了为何要区别两种列。

现在加上新窗 $t=(x,u)$，在 (2) 末行对 $I+t$ 于 $x$ 取值。由 (4) 的一次项与子集 $J=\{t\}$ 的 $-\epsilon z^{xu} V_I$ 合成 $\epsilon E^{x,u}(V_I)$。其对角作用减去 $\epsilon d_0 V_I(x,u)$ 后，按 (5) 至多付
$$
     O_*\big(\epsilon D+\epsilon(\rho+q^6)M\big)
                              +O_*(\epsilon D')[3/2]_I(x).
$$
这已经在欲证范围内。下面逐项说明其余误差。

* (8) 的一致源及终值付 $O_*(q^6+q^{1/2} B)$。所有仅用旧窗的 (8) 位置项，可按 (9) 中的三种上界在 $x$ 计入 $q^2 M[1]_I(x)+q^4 M$。这里是对各项按来源分类，尚未丢掉是哪一枚窗。
* (4) 中微分新窗的二次项付 $O_*(\epsilon^2 M)$。$Y_{\{t\}}-z^{xu}$ 乘 $V_I$ 的部分，系数 $q^4$ 已在一致源内，系数 $d[3/2]$ 用 (6)，付 $O_*(\epsilon D)$。若 $|J|\ge2$，由[纯能量界 (6)](appell.md#不带磁测试的方程)其位置项至多为 $q^2[1]$，乘行值再作对角测试只付 $O_*(\epsilon q^2 M)$，可使用全部新旧窗。
* $-\epsilon\Delta_{I+t}$ 的位置项由 (7) 同样只付 $O_*(\epsilon q^2 M)$。所有 $\Theta W$ 的位置项由 (7) 也至多付这么多，无需再保留位置。
* 对 $\mathcal D_A(\Theta_{I+t}(g-K))$，用 (9) 先在**全部位置**估 $\Theta_{I+t}$。一致部分只乘 $O_*(\rho A)$。三种位置项按[原二点修正 (4)](profile.md#原二点的误差)的费用总和至多
  $$
      O_*(\rho\epsilon M(1+d+q^2\sqrt A))\lesssim_* q^4 M.
  $$

由于 $\epsilon D\le q^4 M+q^{1/2} B$，$\epsilon D'\le q^2 M$，(7) 第一行也完成更新。特别每轮只须多留固定阶数，取两阶即足够。$M\ge d$，从 $B=1$ 起用十二轮可得
$$
                  |\Delta_I(i,v)|\lesssim_* q^4 M+q^2 M[1]_I(i).    \tag{11}
$$
这里每次均可把 $B$ 取为两个幂次中较大者，对数幂及常数并入 $\lesssim_*$。

## 更新单行并回到磁窗

在 (8)–(9) 取 $B=q^4 M$，保留 $\epsilon$ 的实际大小及 (9) 最后一个位置项。现在对 (2) 的行指标加热到 $A^2$。终值及平滑源 $\mathcal G_I$ 付 $O_*(d)$。一致源由
$$
    A^{3/2}(q^6+\epsilon\sqrt A\, q^4 M)
         + A^2(\epsilon q^4 M+\rho q^6\sqrt A)
                                     \lesssim d+\lambda M
$$
控制。$\Theta_I g$ 的三个位置项由[单行乘积 (1)](appell.md#尺度与位置)至多付
$$
              O_*(\epsilon M(1+d\sqrt A+q^2 A)).
$$
同一费用也控制 $e$ 的位置项。$h$ 的位置项只付 $O_*(\epsilon M\sqrt A)$。由此在可用阶数减少一个固定数后，
$$
                     |V_I(i,v)|\lesssim_* d+\lambda M .
$$
从 $M=1$ 起取固定充分多轮，使 $\lambda^k\le d$，可得 $M=d$。每轮重新从 $B=1$ 起使用 (7)，故预先保留足够多阶即可。此时再取 (11) 于空表有
$$
       |V_\varnothing(i,v)|\lesssim_* d,\qquad
           |\Delta_\varnothing(i,v)|\lesssim_* q^4 d .
$$
空表没有旧窗。在 (2) 第一行，可取
$$
          e\lesssim_* \epsilon q^4 d+\epsilon q^{15/2}
                                                   =o(A^{-5/2}),
                  \qquad h\lesssim_* \rho q^6 .
$$
第一式中 $\epsilon q^4 d\le\lambda A^{-5/2}$，固定余量吸收所有对数损失。

最后于 $U=V_\varnothing-(b_0/b)L^F$ 用[平滑窗单行估计 (3)](window.md#只加热一行)。此时 $U$ 在两份 $\sigma$ 上的双线性常数独立于 $N$，没有对数。列的一次范数上限为 $\sqrt A$。令 $a=(b_0/b)(\Theta_\varnothing-z_\varnothing^F)$，则
$$
 \begin{aligned}
    \|a\|_\infty&\lesssim A^{-2}+\sqrt A\,e+
                           A(h+C\rho\|\Theta_\varnothing\|_\infty),\\
    \sup_{i,v}|U(i,v)|&\lesssim A^{-1/2}+A^{3/2}\|a\|_\infty+
              A^2\big(e+\sqrt A(h+C\rho\|\Theta_\varnothing\|_\infty)\big).
 \end{aligned}
$$
因 $|z_\varnothing^F|\lesssim R^{-2}$，$\rho A\le\lambda$，依次得到 $O(A^{-2})$ 和 $O(A^{-1/2})$。再乘另一枚平滑窗的一次范数 $O(\sqrt R)$，费用趋零。由 $b_0/b\to1$ 得 (1)。高斯分部积分、协方差收敛及单窗结论依[原来的极限论证](window.md#以原行响应控制收缩)。

在此论证中，局部系数只需精确计算一次。随后各阶因使用混合累积量，微分最新点窗恰好留下前一阶的同一行矩阵。于是每一阶的线性项都能使用同一个 $d_0$。若要继续放宽半径，除了二点比较还需控制 $1-\delta-d_0$ 与局部系数的下一阶误差，当前单行积分分别按绝对值计费会留下 $O_*(A^2\epsilon^3)$。
