# 逐胞扣去磁窗后，以符号簇控制真竖边压强

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的偶周期热力学极限。用[补偿磁场](../duplicate/approach.md#参数)的 W、可积二荷纪录及主磁窗 $v$，初图单轴磁核 $K$ 取算子范数一。令 $d=\tau^2=\eta^4$ 为主窗亏损，$1<\rho<3/2$ 为本列的纪录指数。按所引充分大偶周期逼近，空间盒的直径是固定倍数的 $R$。沿用 $Y,Y',M,M',U,W,B$ 的各自单位，特别
$$
     M=Y_v,\qquad U=M\cdot M',\qquad
     W=\sum_iY_i\cdot Y_i',\qquad B=W-U .
$$

## 结论

存在只需依赖 $\rho$ 的 $\omega,c>0$，使对任意随图趋一的参数 $q_R\le1-\tau^\omega$ 有
$$
    \boxed{\qquad
         \eta^N\mathbb E e^{U+q_R B}\longrightarrow
                                      \mathcal I(0)D(1)^N.
      \qquad}                                                       \tag{1}
$$
常数沿[次临界压强](../largefield/pressure.md#记号和结论)的共同子列。证明的主要估计如下。设 $q_*\to1$ 且 $\eta^N\mathbb E e^{U+q_*B}\le C_*$。令
$$
 \begin{gathered}
    q\in[1/2,q_*],\qquad s=1-q\ge\tau^\omega,\qquad
    q_*-q\ge\vartheta s,\qquad \epsilon=\sqrt{\tau/s},\\
    X=\sqrt s(Y-vh),\qquad X'=\sqrt s(Y'-vh),
                 \qquad h\in\mathbb R^N,\quad |h|\eta\le L .
 \end{gathered}
$$
取 $h$ 沿第一轴，$0<\vartheta<1$ 固定，令 $Q$ 为权
$e^{q W+s h\cdot(M+M')-s |h|^2}/J_q(h)$ 的真实双层图。则
$$
       \boxed{\qquad 0\le p=s\,\mathbb E_Q B
                          \lesssim_{L,\vartheta,C_*} s^c .
                    \qquad}                                       \tag{2}
$$
这里仍缺 $s$ 小于 $\tau^\omega$ 的区间。证明用的是**第二层内部**的一轴符号簇。决定其支撑和大小时可以读取完整的第二层及独立随机数，不用读取第一层。

## 低空间模式与一层内部的符号簇

固定
$$
    \frac1{3-\rho}<\theta<\frac1\rho,\qquad
                         \delta=s^\theta .
$$
记 $P=I-vv^{\mathsf T}$。将立方盒按各空间方向分成边数 $\asymp 1+\delta R$ 的小胞，用 $F$ 表向各胞内 $v$ 的限制所张成的空间作正交投影。若 $\delta R<1$，直接取单点胞。$F$ 逐项非负。置 $D=I-F$。固定一根横轴 $a\ge2$，置 $A=\mathbb E_Q X^a(X^a)^{\mathsf T}$，两层该轴边缘相同。由[有号投影 (1)](center.md#结论)，
$$
    w^{\mathsf T}A w
           \lesssim s\,w^{\mathsf T}K w+(v^{\mathsf T}w)^2
                  \qquad (w\ge0),\qquad \|A\|_{\rm F}\lesssim1 .
                                                                    \tag{3}
$$
因 $v_i\asymp R^{-3/2}$，且
$$
       K_{ij}\lesssim v_i v_j (R/d_{ij})^\rho,\qquad
             d_{ij}=(1\vee|i-j|_\infty)\wedge R ,
$$
有 $\operatorname{tr}(FK)\lesssim\delta^{-\rho}$，按胞求和即可。在 (3) 所引有号估计中依次用 $v$ 在每胞的归一化限制，将其中的共同主模标量 $V_a$ 换回本层 $X_v^a$，只多付差模式方差 $O(s)$。故
$$
      \mathbb E_Q\|F P X^a\|^2\lesssim s\delta^{-\rho}+\epsilon.    \tag{4}
$$
于是 $\mathbb E_Q\langle F P X^a,FP (X')^a\rangle$ 已由 Cauchy 控制。

在第二层的全部横向 $a$ 符号上抽内部 FK 边。具体地，给定该层自旋，按其符号 Ising 耦合 $J_{ij}^{(a)}$，对同号边独立以概率 $1-e^{-2J_{ij}^{(a)}}$ 开，否则关闭。在有限周期的整个第二层操作，簇只在读数时限回空间盒。对每个簇 $C$ 置
$$
       (w_C)_i=|(X_i')^a|\mathbf1_{\{i\in C\}},\qquad
                              L_{\rm FK}=\sum_C w_C w_C^{\mathsf T}.
$$
给定第一层、第二层除该轴符号外的资料及上述内部开边后，各簇符号独立，条件均值为
$$
                 t_C=\tanh((q/s)\langle X^a,w_C\rangle).
$$
这是同号边展开，唯一未用的作用是竖直项 $(q/s)X_i^a(X_i')^a$。因此由 $u\tanh u\ge\tanh^2 u$ 和[竖边小指数矩](../duplicate/approach.md#条件均值与差的协方差)，
$$
   \mathbb E_Q\sum_C t_C^2\le(q/s)\,\mathbb E_Q
                            \langle X^a,(X')^a\rangle\lesssim 1/s .
$$
下文将证，对于某个 $b_*>0$，
$$
  \boxed{\quad
   \mathbb E_Q\sum_C \langle X^a,D w_C\rangle^2\lesssim s^{1+b_*}.
     \quad}                                                         \tag{5}
$$
这给
$$
   \left|\mathbb E_Q\langle D X^a,(X')^a\rangle\right|
         =\left|\mathbb E_Q\sum_C t_C\langle X^a,Dw_C\rangle\right|
         \lesssim s^{b_*/2} .
$$
(5) 可以在**同一根轴**完成，不必经过反对称部分。

使用内部 FK 图的两个正性估计，
$$
    \mathbb E_Q L_{\rm FK}\le A\quad\text{逐项},\qquad
            \|\operatorname{tr}(K L_{\rm FK})\|_{L^l(Q)}
                                            \lesssim_l1             \tag{6}
$$
对任意固定有限 $l$ 成立。确实给定两层除该轴符号以外的全部资料，可在整张双层图上抽取 FK 边。取其第二层内部边，正好得到上述抽样。每一对位置在内部连通蕴含在全图连通，后者给出第一式。对整数 $l$，展开迹的 $l$ 次幂，内部要求各指定对都连通，因而全图中每个簇都含偶数枚标号。用全图簇的独立符号，
$$
       \mathbb E_Q\big[(\operatorname{tr}(K L_{\rm FK}))^l\big]
                      \le\mathbb E_Q\big[(((X')^a)^{\mathsf T}K(X')^a)^l\big] .
$$
两侧均指幂在期望内。右端有界。沿空轴的非负源保留右半平面稳定性及奇次为零，对 $2l$ 枚普通腿与真空用[偶数表交换 (3)](../radiallaw/charge.md#任意标号同时换表)再平方，逐对抽取给出至多常数 $C_l$ 乘全部 $A$ 配对积之和。逐次求和每个圈给交替的 $K,A$ 迹，两者二范数有界。这里不移动竖边，也不需要指数关于 $l$ 一致的常数。

## 扣掉每胞的局部投影

若 $\delta R<1$，(5) 左端为零。以下 $\delta R\ge1$。记 $\mu$ 为起始单层加 $h\cdot M$ 的律，$T=\mathbb E_\mu Y^a(Y^a)^{\mathsf T}$。在[单根有号磁窗的 Laplace 上界 (2)](mask.md#在任意两根窗上保留高斯主项)中用 $Y_w^a$ 和 $Y_{Fw}^a$，$w\ge0$。由该文 (3) 前的比较，
$$
         T(w,w)\lesssim K(w,w),\qquad
              -\operatorname{cum}_{4,\mu} Y_v^a\lesssim\tau^2 .
$$
又 $Fw\le C\delta^{-3}(v^{\mathsf T}w)v$，于是
$$
      -\operatorname{cum}_{4,\mu}Y_{Fw}^a
            \lesssim \tau^2\delta^{-12}(v^{\mathsf T}w)^4 .
$$
这里用非负窗的单轴磁根随每个系数不减，见[磁根单调 (3)](../larger/high.md#沿一条射线的表示)的实稳定多项式证明。对本图直接取横轴 $a$ 的实稳定逼近即可，其余轴的实场不破坏稳定性。

将两窗同除以 $\sqrt{K(w,w)+K(Fw,Fw)}$，则方差有界，后一窗的亏损四次根至多 $C\eta\delta^{-3}$。取 $\omega$ 小到 $\epsilon\delta^{-3}\le1$。用
$$
       L_1=D T D+(\epsilon\delta^{-3})^{2/3}(K+F K F)
$$
替代[整层选择 (3)–(4)](mask.md#以初图磁核作单位的自适应选择)的 $L_0$。同样的代入先给
$$
          s\log\mathbb E_\mu
                  \exp\!\left\{\frac{\pm w^{\mathsf T}D X^a}
                                {s\sqrt{L_1(w,w)}}\right\}
                         \lesssim1 .
$$
从而给定整个第二层 $\mathcal F'$，存在一个有全部固定高矩的共同因子 $U_*$，使
$$
         \mathbb E_Q[(w^{\mathsf T}D X^a)^2\mid\mathcal F']
                               \le U_* L_1(w,w)\quad(w\ge0).
$$
因内部开边只再依赖一组独立随机数，拿每个 $w_C$ 代入后相加，
$$
     \mathbb E_Q\sum_C \langle X^a,Dw_C\rangle^2
                        \le \mathbb E_Q U_* \operatorname{tr}(L_1 L_{\rm FK}).
                                                                    \tag{7}
$$

$K(Fw,Fw)\lesssim\delta^{-\rho}(v^{\mathsf T}w)^2$，因为 $\max_{ij}(FKF)_{ij}/(v_i v_j)$ 至多是这个量级，按胞求和即可。故由 (6)，$\operatorname{tr}(L_1 L_{\rm FK})$ 的任意固定次均值范数至多 $C_l\delta^{-\rho}$。其一次均值则有更好上界，
$$
   \mathbb E_Q\operatorname{tr}(L_1 L_{\rm FK})
        \lesssim \sum_{ij}|(D K D)_{ij}|\,A_{ij}
                                +\tau^\zeta+\epsilon^{2/3}\delta^{-2}
                                                            \tag{8}
$$
其中 $\zeta>0$ 只需依赖 $\rho$。确实由[原单层强场磁核的平方速度 (5)–(7)](strong.md#两次正分解)，$\|T-K\|_{\rm F}\lesssim\tau^\zeta$，该处初图相对密度的积分阶数取在 $(2,3/\rho)$。将 $T$ 换回 $K$ 用 (6) 第一式及 Cauchy，$\|A\|_{\rm F}\lesssim1$。最后一项中的 $K,F K F$ 也都是逐项非负且二范数有界。

## 在核的两个变量上同时取差分

对 $t=d_{ij}/R$，
$$
         |(D K D)_{ij}|\lesssim v_i v_j\,t^{-\rho}
                                          \min(1,\delta^2/t^2).
                                                                    \tag{9}
$$
说明所用正则性。$F$ 作用在 $w_i/v_i$ 上就是胞内按 $v_i^2$ 平均。故 (9) 左端除以 $v_i v_j$ 后，恰是 $K_{ij}/(v_i v_j)$ 在两个变量各减去本胞平均。$t\lesssim\delta$ 时用核本身的界及平均后至多 $C\delta^{-\rho}$。否则取单格差分，$K_{ij}$ 每一阶多付 $C/d_{ij}$，这里需直到两次。

确实按[普通核的一次差分](chart.md#主磁窗仅沿一条坐标的内区差分)，可取三根空间坐标或面对角法向，均在 $i,j$ 间有宽 $c d_{ij}$ 的投影空带，且张成整数格。沿任一根的二次差分由[整侧的正转移收缩](chart.md#空带上的一维延拓)得出，谱乘子多付 $C/d_{ij}^2$。为说明不同方向的混合差分也适用，取相隔最大坐标的单位向量 $u$，选择其符号使投影为正。另两轴 $w$ 均取投影非负的符号。已知沿 $u$ 及每个 $u+w$ 的任意固定阶差分界。下面对任意这两根方向 $a,b$ 说明混合二次界。

令 $B_h^a$ 为沿 $a$ 的对称一阶差商，步长 $h$，$h$ 取二进整数至 $c'd_{ij}$。在这段范围内保留空带。去掉共同的核上界因子，$B_h^a-B_{2h}^a$ 作用于核的代价至多 $C h^2/d_{ij}^3$，由第三次差分的界即得。再取 $B_h^b$ 至多多付 $1/h$。因此 $B_h^a B_h^b$ 和 $B_{2h}^a B_{2h}^b$ 的差至多为 $C h/d_{ij}^3$。最大步长处直接用核界，望远镜相加给 $h=1$ 时的 $C/d_{ij}^2$。由对称差商改成向前差分只需二次差分的界。因而普通坐标的混合差分也有此界。$v_i$ 的相邻差至多 $C v_i/R$，由 $v=K v$ 及核的一次差分在 $\rho<2$ 时可求和。于是对分母各取一次差分不改变所需阶数。胞内两个方向分别走 $O(\delta R)$ 步即得 (9)。这些空间估计只在零场原格态上用，然后对每个固定 $R$ 取足够准确的有限周期逼近。

对 $1/R\le u\le1$，有
$$
   \sum_{d_{ij}\le u R}v_i v_j A_{ij}
                     \lesssim s\,u^{3-\rho}+u^3 .
$$
事实上用 $O(u^{-3})$ 个边长 $O(uR)$ 的盒覆盖，两端相距至多 $uR$ 时可同在一盒。$u=1$ 直接用整盒。每个盒把 $v$ 限在该盒内作 (3) 的 $w$，则 $w^{\mathsf T}K w\lesssim u^{6-\rho}$。因 $A$ 逐项非负，即得上式。

故按 $u$ 二进分档，
$$
 \begin{aligned}
   \sum_{ij}|(D K D)_{ij}|A_{ij}
    &\lesssim \sum_{u}\min(1,\delta^2/u^2)
                             \big(s u^{3-2\rho}+u^{3-\rho}\big)\\
    &\lesssim s\delta^{3-2\rho}+\delta^{3-\rho}.
 \end{aligned}
$$
用到 $0<3-2\rho<3-\rho<2$。代入 (8)，因 $\theta(3-\rho)>1$，两项均小于 $s$ 一个固定幂。再取 $\omega>0$ 使
$$
           \zeta/\omega>1,\qquad
              (1/\omega-1)/3-2\theta>1 .
$$
由 $\tau\le s^{1/\omega}$，(8) 中最后两项也小于 $s$ 一个固定幂，且满足上文 $\epsilon\delta^{-3}\le1$。在 (7) 用任意高的固定阶 Hölder，再将第二因子的一次均值与二次均值插值，因二次均值范数仅 $O(\delta^{-\rho})$，保留更小的正幂即可。这证明 (5)。

## 合并所有轴

由 (4)–(5) 及 $\theta\rho<1$，每根横轴的 $\mathbb E_Q\langle P X^a,(X')^a\rangle$ 都是 $O(s^c)$。纵轴记为 $1$。设 $C_a$ 是 $X^a,(X')^a$ 的跨层中心协方差矩阵，所有轴用同一记号。实场下有 $|(C_1)_{ij}|\le(C_a)_{ij}$，见[真实协方差的比较](../../continuity/real-wick.md#被标记的一条路)。而 $v^{\mathsf T}C_a v$ 在各轴上均为 $1/2+O(s+\epsilon^2)$，由[主模方差及差模式](../duplicate/approach.md#结论)。另有
$\|P\,\mathbb E_Q X^1\|^2\lesssim s+\epsilon$，在[低模式的一根确定单位列](predict.md#一层自适应选择)上取该均值的方向即可。
故纵轴余迹亦由一根横轴的余迹加 $O(s+\epsilon)$ 所控制。非主模的正展开或共同报告均给 $p\ge0$，完成 (2)。

最后若 (1) 失败，按[首次超额](../largefield/level.md#先取压强的一个水平)在某逆例子列上选 $q_*\le q_R$ 实现严格高于预测值的固定有界压强水平。此时 $1-q_*\ge\tau^\omega\gg\tau$。用[余迹微分和压强转换 (8)–(10)](../duplicate/cycle.md#传到压强)，在
$$
         q\in[1-a,\,1-(1-q_*)/(1-\vartheta)]
$$
上，$p$ 按 $dq/s$ 的积分至多为 $C a^c$，对 $|h|\eta\le L$ 一致。式 (10) 第一式的其余误差同样可积。先取格距极限再令 $a\downarrow0$，由该文同一证明得到右端的补偿场压强剖面在紧集上一致收敛到预测值。取 $\vartheta$ 充分小，最后一段可由右端的小指数矩推进到 $q_*$，仍由该文末段。或直接用其判据 (1)，由 $p$ 的积分趋零及该文 (6)、(10)，从左端到右端积分 $\operatorname{Var}_Q(sB)$ 即得所需的四阶正部积分趋零。于是 $q_*$ 的压强等于预测主项加 $o(1)$，矛盾。
