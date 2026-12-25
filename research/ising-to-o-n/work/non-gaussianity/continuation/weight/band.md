# 零场真实界面的角度信息与非高斯检验

**研究推导，待复核。** 在[分隔带反号](../report/xy.md#有限图的两种结论)中，固定边界的配分比会遇到整层取极值的代价。以下直接读原图零场下的随机界面，既无同向钉扎，也无需振幅格条件。得到在真实界面上同时有大量角度信息的概率下界，给出它必须延伸到的场强尺度。尚未得到排除该下界所需的上界。

## 真实界面

零场有限铁磁单位球面图，固定 $N\ge3$。沿上引分隔带的分块
$$
              F_0,C_1,F_1,\ldots,C_m,F_m .
$$
只允许块内和相邻块间的边。两端测试分别在 $F_0,F_m$ 内。记 $R_\theta$ 为第一、二色平面的旋转，其余分量不动。各 $F_j$ 非空，分别将其全部自旋按共同的 $R_\theta$ 取商。具体可用本块一个预定点的平面辐角 $\theta_j$ 作基准，以 $R_{-\theta_j}s|_{F_j}=\omega_j$ 表示形状，零振幅是零测事件。令 $\mathcal S$ 为全体这些形状。对每条带定义正光滑函数
$$
 L_j(\theta)=\int\exp\left(\sum_{e=il:\ e\cap C_j\ne\varnothing}
                       J_e s_i\cdot s_l\right)\prod_{i\in C_j}d\mu(s_i),
       \quad s|_{F_{j-1}}=\omega_{j-1},\quad s|_{F_j}=R_\theta\omega_j ,
$$
其中 $\mu$ 是均匀球面概率。每个 $L_j$ 只需两个相邻块直接接到带的真实边界。改变选取基准只会平移其角参数。用 $d\theta/(2\pi)$ 作角测度，令
$$
 p_j=L_j/\!\int L_j,\qquad
 I_j=\int \frac{(p'_j)^2}{p_j},\qquad
 H=\left(\sum_{j=1}^m I_j^{-1}\right)^{-1} .
$$
若有 $I_j=0$，置 $H=0$。$I_j$ 是该角分布对平移的 Fisher 信息。所有概率和期望如无标记都在**原图零场律**中取。$m$ 和界面几何可随图变。

给定 $\mathcal S$，$\theta_0$ 均匀，所有 $\theta_j-\theta_{j-1}$ 相互独立且与 $\theta_0$ 独立，各自密度是 $p_j$。这是把每块的原先验写成均匀角与形状先验的乘积，再积掉各 $C_j$ 得到的精确恒等式。给定形状后两端平面读数的相对角密度是各 $p_j$ 的卷积再作平移。对任意正光滑角密度 $p$，记 $a=\int e^{\mathrm i\theta}p(\theta)$，$I=\int (p')^2/p$。分部积分后用 Cauchy 得
$$
             |a|^2=\left|\int(e^{\mathrm i\theta}-a)p'\right|^2
                  \le (1-|a|^2)I .
$$
所以两端任意一阶角的条件相关模至多
$$
       \prod_j(1+1/I_j)^{-1/2}\le h(H),\qquad
                       h(x)=\sqrt{x/(1+x)}.                         \tag{1}
$$
其中一阶角是指随本端整体旋转乘 $e^{\mathrm i\theta}$ 的模一读数。特别可以用任意两枚非零磁窗的辐角。

## 两个自由外点

取非负权磁窗 $X,Y$，各为前两个实色的向量，单实色方差均归一成一，相关 $c=\mathbb E X_1Y_1>0$。记
$$
 d=1-\tfrac13\mathbb E\left(\frac{X_1+Y_1}{\sqrt{2+2c}}\right)^4,
 \qquad
 F_t(\cos\theta)=\mathbb E e^{t(X_1+\cos\theta\,Y_1+\sin\theta\,Y_2)},
 \quad T_t=(\log F_t)'(1).
$$
这里 $T_t$ 的导数按余弦变量取。写 $B(x)=\int e^{x\cos\theta}d\theta/(2\pi)$，$b(x)=B'(x)/B(x)$。把两枚独立均匀外点角分别按强度 $t$ 接向 $X,Y$，即密度乘以 $\exp[t(e_\alpha\cdot X+e_\beta\cdot Y)]$，$e_\alpha=(\cos\alpha,\sin\alpha)$。此时形状律相对原律的密度和相应期望记为
$$
        W_t=\frac{B(t|X|)B(t|Y|)}{\mathbb E B(t|X|)B(t|Y|)},
                    \qquad \mathbb E_{W_t} .
$$
$W_t$ 只读形状，给定形状后的原角增量律不变。则
$$
 \boxed{\quad b(T_t)\le
    \mathbb E_{W_t}\big[b(t|X|)b(t|Y|)h(H)\big],\qquad
                      |T_t-ct^2|\le Cdt^4.\quad}                   \tag{2}
$$

确实，给定原自旋后两外点角独立，第一 Fourier 系数模为 $b(t|X|),b(t|Y|)$，方向为两磁窗方向。由 (1) 得外点夹角余弦均值的上界。夹角密度正比于 $F_t(\cos\theta)$。按[相对角零点](../../../lee/phase/angle.md#相对转角的零点)的证明，$F_t(x)/F_t(1)$ 是 $\prod_l[1-p_l(1-x)]$、$0<p_l\le1/2$ 的局部一致极限。对一般 $N$，该证明只用[平面荷源稳定逼近](../../../continuity/cone-source.md#两个独立荷源及定向作用)，将正负荷源置为两组窗权乘 $t/2$，第二组另分别乘 $\zeta,\zeta^{-1}$。同时旋转使它们的实部非负，零场点由小正背景取限。因而 $\log F_t$ 在 $[-1,1]$ 上凹且递增，$F_t(x)e^{-T_tx}$ 递增。与密度正比于 $e^{T_t\cos\theta}$ 的律比较即得左界。

按夹角求两次导数及共同旋转不变性，
$$
        T_t=t\,\mathbb E_t Y_1-t^2\mathbb E_t Y_2^2
            =t^2\mathbb E_t X_2Y_2 ,
$$
实场下标 $t$ 指密度正比于 $e^{t(X_1+Y_1)}$。第二式由共同转角的一次分部积分得出。由[全实场四阶界 (1)](../response/ising.md#单层与实场)，$\mathbb E_t X_2Y_2$ 对 $t$ 的二阶导数模至多 $Cd$，一次导数在零点为零。该界仅用各探针受标准化和窗的固定倍支配，逐点重新赋权使和窗成为正特征向量的步骤见[两窗实场](../report/xy.md#实场给出的有限图尺度)。这证明 (2)。

## 逼至亏损倒数的尾下界

固定 $0<c_-<c_+<1$。任意 $\epsilon>0$，存在 $x_0<\infty$、$\delta>0$，使 $c\in[c_-,c_+]$、$x\ge x_0$、$xd\le\delta$ 时有
$$
 \boxed{\quad \mathbb P(H\ge x)
     \ \ge\ \exp\left[-\left(\frac{1-c}{c}+\epsilon\right)x\right].
       \quad}                                                       \tag{3}
$$
不需要先取格距极限。因 $H\le\min I_j$，下界对全部分隔带同时有效。

先记 $M(t,s)=\mathbb E B(t|X|)B(s|Y|)$。对 $t>1$，单轴 Lee–Yang 乘积的下界及 $\log F_t$ 的凹性给
$$
 \log M(t,t)\ge (1+c)t^2-Cdt^4-O(\log(2t)).
$$
这里积分时只取 $|\theta|\le1/t$，逐因子用 $\log(1-p_l(1-\cos\theta))\ge-2p_l(1-\cos\theta)$，并用 (2)，只考虑 $dt^2\le1$。对 $s\ge0$，两外点同向时的配分最大，故 $\log M(t,s)\le(t^2+s^2+2cts)/2$，同样由非负窗的实源乘积得到。固定小 $\eta>0$，取 $s=(1+\eta)t$。由于 $B(x)$ 在 $x\ge0$ 上介于 $C^{-1}e^x/\sqrt{1+x}$ 和 $Ce^x/\sqrt{1+x}$ 之间，得到在 $W_t$ 下
$$
 \mathbb P_{W_t}(\max(|X|,|Y|)>(1+c+\eta)t)
 \le C\exp[-\eta^2 t^2/2+Cdt^4+O(\log(2t))].
$$
这是将 $M(t,s)/M(t,t)$ 写为 $B(s|Y|)/B(t|Y|)$ 的期望，再交换两端。令 $D_t$ 为上式事件的补集。

有 $b(y)=1-1/(2y)+o(1/y)$ 当 $y\to\infty$。这和上述 $B$ 的上下界均可将 $|\theta|\le\pi$ 内的积分按 $\sqrt y\,\theta$ 换元，使用 $1-\cos\theta\asymp\theta^2$ 及支配收敛，分别比较 $B$ 和 $B-B'$。取 $0<\xi<1$，写 $a=(1-\xi)c(1+c)/(1-c)$。由 (2) 及 $b$ 递增，
$$
 1-b(T_t)\ \ge\
   [1-b((1+c+\eta)t^2)^2]\mathbb P_{W_t}(D_t)
  +b((1+c+\eta)t^2)^2 [1-h(at^2)]\mathbb P_{W_t}(D_t,H<at^2).
$$
乘 $2t^2$ 后，左端为 $1/c+O(dt^2)+o(1)$，右端第一项的系数趋于 $2/(1+c+\eta)$，第二项的系数趋于 $1/a$。若 $\eta=0$，则
$$
            a\left(\frac1c-\frac2{1+c}\right)=1-\xi .
$$
故依次取 $\eta,dt^2$ 充分小、$t$ 充分大，在 $W_t$ 下 $D_t\cap\{H\ge at^2\}$ 有至少 $\xi/2$ 概率。两枚自由外点各自的角噪声在这里都作了扣除。在 $D_t$ 上还有 $\log W_t\le(1+c+2\eta)t^2+Cdt^4+O(\log(2t))$。取 $t^2=x/a$，先令 $\xi$ 充分小，再选其余参数即可得 (3)。

特别地，若在相关有极限 $0<c_*<1$ 的图列上存在 $\lambda>(1-c_*)/c_*$ 使 $K=\mathbb E e^{\lambda H}$ 一致有界，就能排除 $d\to0$。定量地，在 $c$ 的一个小邻域及同样严格的 $\lambda$ 上，
$$
                   d\gtrsim (1+\log K)^{-1}.                        \tag{4}
$$
取 $x=\delta/d$ 使用 (3) 和 Markov 即得，$x<x_0$ 时直接改常数。

## 零场高斯检验包括临界指数

取任意固定有限多对两端平面读数，允许有号。若它们收敛到中心高斯，两个颜色独立同律，单色联合协方差非退化，分别在两端白化和奇异值分解，记典型相关系数为 $0\le c_i<1$。可只取一对归一读数。沿该列，对每个非负递增凸连续函数 $\Psi$ 有
$$
 \boxed{\quad
      \liminf\mathbb E\Psi(H)\ge
          \mathbb E_{\rm G}\Psi(\kappa b(\kappa)),\qquad
 \kappa=\left|\sum_i\frac{c_i}{1-c_i^2}\bar X_iY_i\right| .
       \quad}                                                       \tag{5}
$$
这里 $X_i,Y_i$ 是白化后各对高斯平面读数，用复数表示，两个实坐标各有方差一。给定参数的 $\liminf$ 可以是无穷。特别
$$
 \begin{aligned}
   \liminf\mathbb E H &\ge\sum_i\frac{2c_i^2}{1-c_i^2},\\
   \liminf\mathbb E e^{\lambda H}
       &=+\infty\qquad \left(\lambda\ge\frac{1-c_*}{c_*},\
                                      c_*=\max_i c_i>0\right).
 \end{aligned}                                                       \tag{6}
$$
对单一对 $c>0$，还可在每个固定 $x\ge1$ 上得到
$$
       \liminf\mathbb P(H\ge x)
                   \ \gtrsim_c\ (1+x)^{-1} e^{-(1-c)x/c}.            \tag{7}
$$

**证明。** 首先，独立角之和对平移的 Fisher 信息至多为 $H$。给定形状，卷积密度的对数导数等于任一 $p'_j/p_j$ 在给定总角后的条件均值。取系数 $H/I_j$ 加权，条件 Jensen 及独立、中心性给出上界。若某个 $I_j=0$，总角均匀，结论也成立。

对端读数的一个实光滑紧支函数 $g$，令 $\partial$ 为右端整体旋转的导数。用总角分部积分和 $2uv-v^2\le u^2$ 得
$$
              \mathbb E[2\partial g-g^2\mid\mathcal S]\le H .
$$
确实固定形状后，还可先给定左端角，它不改变总角分布。因而对于任一非负有界连续的**两端各自旋转不变**的函数 $W$，有 $\mathbb EW(2\partial g-g^2)\le\mathbb E WH$。

若左侧 (5) 的 $\liminf$ 有限，且 $\Psi$ 非常数，则沿实现该下极限的子列 $H$ 的均值有界，可将其同端点读数一起取联合弱极限。此时不能仅靠均值有界便传递 $\mathbb E WH$。改用在 $\mathcal S$ 上的有界截断。写 $C_g=\|2\partial g-g^2\|_\infty$，上式亦给
$$
            \mathbb EW(2\partial g-g^2)\le\mathbb EW\min(H,C_g).
$$
两侧均可传递。弱极限中给定端点各自旋转的轨道，即可得到上述不等式的条件版本，右侧放宽成 $H$ 的条件均值。只需同时取可数个 $g$。在极限高斯律中，给定两轨道，右端相对角密度正比于 $\exp(\kappa\cos(\theta-\theta_*))$，由高斯密度直接可得。取 $g$ 为负的右端对数密度角导数乘全体读数模长的平滑截断，截断内半径依次取正整数。该导数是读数的二次多项式，截断在每对固定轨道上最终为一，于是
$$
              \mathbb E[H\mid\text{两轨道}]\ge\kappa b(\kappa),
$$
因为右方是该角密度的 Fisher 信息，分部积分即得。再用条件 Jensen 和下半连续性证明 (5)。

高斯角信息的期望是负对数密度的角二阶导数的期望，即 $\sum_i 2c_i^2/(1-c_i^2)$。又 $\kappa b(\kappa)\ge\kappa-C$，可用前面的渐近式。若 $c_i=c_*$，则
$$
      \kappa\ge \frac{c_*}{1-c_*^2} X_i\cdot Y_i
                        -\sum_{j\ne i}\frac{c_j}{1-c_j^2}|X_j||Y_j| .
$$
其余项可同时限制在一有界范围，概率为正且独立于第 $i$ 对。用独立二维标准正态 $U,V$ 写
$$
             X_i\cdot Y_i=\tfrac12(1+c_*)|U|^2
                                     -\tfrac12(1-c_*)|V|^2 ,
$$
即得 (6) 中的发散，包括等号。

最后只取一对。在 (1) 的原样本上，以 $\kappa=c|X||Y|/(1-c^2)$ 作筛选，$c$ 固定取极限相关。在 $\kappa\ge x+C_0$ 的事件 $E$ 上比较端点夹角余弦的均值与 $h(H)$，得
$$
 \mathbb P(H\ge x)\ge
 \mathbb P(E)-\frac{\mathbb E[\mathbf1_E(1-\cos(\arg Y-\arg X))]}{1-h(x)} .
$$
右侧有高斯极限，夹角余弦的条件均值为 $b(\kappa)$。对充分大固定 $C_0$，有
$1-b(x+C_0)\le(1-h(x))(1-c_0/(1+x))$，$x\ge1$，其中 $c_0>0$。例如 $b(y)\ge1-1/(2y)-C/y^2$，这由同样的高斯积分换元得出。在 $|u|\le\pi\sqrt y$ 上
$$
  |e^{-y(1-\cos(u/\sqrt y))}-e^{-u^2/2}|
                        \le C y^{-1}u^4 e^{-c_1u^2}
$$
且 $|y(1-\cos(u/\sqrt y))-u^2/2|\le C u^4/y$，故 $y(1-b(y))=1/2+O(1/y)$。先对大 $x$ 使用下界，再增大 $C_0$ 覆盖有界区间。高斯律下 $\kappa\ge c X\cdot Y/(1-c^2)$，上面独立正态表示给 $\mathbb P_{\rm G}(E)\gtrsim_c e^{-(1-c)x/c}$，证得 (7)。

## 原格上的直接读数

每条带内令 $\psi$ 在左边界取零、右边界取一，内点任选。令 $J$ 为平面旋转生成元，取
$$
    S_j=\sum_{e=il:\ e\cap C_j\ne\varnothing}
           J_e(\psi_l-\psi_i)\,s_i\cdot J s_l .
$$
将带内自旋同时按 $\psi$ 的倍数转角作积分换元，可知
$$
        I_j=\mathbb E\left[
            \mathbb E(S_j\mid s|_{F_{j-1}},s|_{F_j})^2
                              \ \middle|\ \mathcal S\right].        \tag{8}
$$
内条件期望是对应真实角差处的 $p'_j/p_j$。再求一次导数并按角积分，得
$$
 I_j=\mathbb E\left[
    \sum_{e=il:\ e\cap C_j\ne\varnothing}
       J_e(\psi_l-\psi_i)^2(Ps_i)\cdot(Ps_l)
        -\operatorname{Var}(S_j\mid s|_{F_{j-1}},s|_{F_j})
                                     \ \middle|\ \mathcal S\right],
$$
其中 $P$ 为平面正交投影。两式均无外场，条件方差项可由给定两面后两份独立填充之差的平方除以二读出。舍去条件方差只给裸电导上界。在三维相对厚度固定的环带，这一上界仍是 $O(R)$。

取[周期磁化率端点、态和归一化](../report/README.md#模型与假设)，先对固定半径用充分大的偶周期逼近，可取内外体窗与间隙中的同心方壳。结论 (3)–(4) 对任意这样的图直接适用。W 下取有正极限相关且极限协方差非退化的窗列，(5)–(7) 适用。它们没有使用可积二荷纪录作为有限图假设。若可在一条这样的列上证明 (6) 临界参数处指数矩有界，便会推出所求非高斯子列。尚未从 (8) 的真实条件方差得到这个界。
