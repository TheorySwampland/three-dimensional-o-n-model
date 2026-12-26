# 给定中面后在邻面截断整面预测

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取[全格距非零磁极限 W](../normalization.md)。下文用到[柱曲率及正场检验](entry.md)。对切向有界的磁词，比较两种预测。第一种给定整张面，第二种只给其中心方片，但还给距离 $s$ 的另一张完整中面。用临时真角盖的条件互信息支付 $s$，用两份条件律之间的 Hellinger 距离处理方片已给定以后的随机方向。

## 结论

先用格距 $1/r$，$X_v$ 表高度 $v$ 的整张真角，$X_{v,R}$ 限制到切向最大范数 $\le R$。高度作格点取整。取 $0<s\le1$，$F$ 为高度 $s+[a,b]$ 内的有限项实磁词，$0<a<b$ 固定，窗口只在固定切向范围内，满足[磁窗归一 (1)](../mask/covariance.md#磁窗阵列)。允许水平单层窗及体窗。记
$$
     f_s=E[F\mid X_s],\qquad L_R=X_0\vee X_{s,R}.
$$
对任意 $\epsilon>0$ 和 $N>0$，充分大 $R$ 有
$$
 \boxed{\quad
    \limsup_{r\to\infty}\|f_s-E[F\mid L_R]\|_1
        \le C_{\epsilon,N}
               (\sqrt s\,R^{-9/8+\epsilon}+sR^{-1+\epsilon}+R^{-N}).
       \quad}                                                       \tag{1}
$$
常数只另依固定的窗界及几何。特别地，任给 $\eta>0$，在 $R\ge s^{-\eta}$ 可吸收末项。对数次幂均可纳入 $\epsilon$。由任意固定高矩及插值，在此范围内对足够接近一的 $p>1$ 有
$$
    \limsup_{r\to\infty}\|f_s-E[F\mid L_R]\|_p
                \le C_{\epsilon,\eta}\sqrt s\,R^{-1+\epsilon}.     \tag{2}
$$
例如先在 (1) 取 $\epsilon/4$，插值的损失 $s^{-\delta}R^\delta$ 用 $s^{-1}\le R^{1/\eta}$ 支付。反射后的下侧亦同。给定 $X_s$ 后两侧独立，故 $E[F\mid L_R]=E[f_s\mid L_R]$。

这里的次项 $sR^{-1+\epsilon}$ 在固定 $s$、无限扩框时不足以乘一次面积平方根求和。在 $s$ 的固定负幂范围以内，(2) 则可和到任意小的幂损失。

## 先补真盖再消直接项

记 $X=X_0$、$W=X_s$、$V=X_{s,R/2}$、$L=X\vee V$。取 $\Lambda=\{i\in\mathbb Z^2:|i|_\infty\le R/32\}$，$F_i$ 为同一个 $F$ 的切向平移 $i$，$n=|\Lambda|\asymp R^2$。取
$$
                  u=R/(1000\log^2R).
$$
在高度 $[u,2u]$ 内选切向半径 $R/3$ 的真角盖 $Y$，使
$$
       a_* = I(W:Y\mid L)
           \le I(W:Y\mid X)\le C s R^{-1}\log^6 R .                \tag{3}
$$
取 $r$ 足够大使取整后间距至多 $2s$。第一步用 $V\subset W$ 和链式，第二步同[硬角盖 (7)](../mask/covariance.md#选择一张硬角盖)。将整面与盖之间的信息写成高度的递减函数，对两种高度相差 $s$ 的值作差并在所取区间平均，只余首端 $O(sr)$ 项，每项按 H 至多 $C(R/u)^2$。

设 $D_i^0$ 为给定 $L,Y,W$ 和给定 $L,Y$ 的两个 $F_i$ 预测之差。任意 $J$ 都有
$$
             \limsup_{r\to\infty}\max_i\|D_i^0\|_2\le C_J R^{-J}.   \tag{4}
$$
此处 $W$ 包含紧邻 $V$ 边沿的真角。用下面两步把它们与中心各腿隔开。

* 在立方体 $Q_{R/8}$ 和 $Q_{R/4}$ 之间加一份白报告 $Z$，其各格点精度至多 $C R/\chi_{\lfloor Rr/8\rfloor}$，$\chi$ 为普通盒和。给定 $L,Y$ 后它对每个 $F_i$ 的二阶预测改动小于任意负幂，精度可在此界内任意变化。确实，[远白报告的估计 (4)–(5)](../mask/far.md#盖内不再看见白报告)在这里可直接使用。避开 $X,Y$ 的路从每个窗去报告前，必须先在两张硬面之间横走 $\gtrsim R$，因为 $2u<R/8$，盖的边沿更远。故[夹层估计 (9)](../mask/covariance.md#夹层与远端两项)给任意快降。另给 $V$ 只增加回避限制。报告根到真角的距离权可按三张整面分别上盖，原来的 $2\nu\alpha<1$ 保证对三者仍可积，且无 $s$ 的反幂。精度乘 $\chi_r$ 至多 $CR$，其余逐根高矩、鞅等距和磁词差商保持。
* 由[多段分隔 (1)](../transmission/ramp.md#结论)，可在上述精度界内选一份 $Z$，使 $I(s_{Q_{R/8}}:s_{Q_{R/4}^c}\mid L,Y,Z)\le C_K R^{-K}$，$K$ 任意预先指定。这里盒和半径用物理单位表示，多段的精度参数取 $R$，在各段中间按规定线性增读。先固定 $R$ 再使 $r$ 充分大。三张真角属于固定张数的长方体，$X$ 可先取任意大方片，按条件信息的极限或直接取各预测的鞅极限，参数界先对公开计划积分。由于 $V$ 已知，补 $W$ 只用外端，$F_i$ 全在内端。故加读 $W$ 的改动在二阶为任意快降，先用有界截断、Pinsker，再用一致高矩。最后按条件 Jensen 从 $L,Y,W,Z$ 撤去 $Z$，与第一步合并得 (4)。

在第二步直接取鞅极限时可保留公开参数作 $Z$ 的一部分。对 $X$ 取有限方片时仍须保留覆盖上述立方体的部分，故第一步的夹层界始终有效。

## 两份条件律相互比较

取小 $\delta>0$。令 $U$ 为向量 $(F_i)$ 逐项截到 $[-R^\delta,R^\delta]$，任意所需高矩下截断代价为 $O(R^{-\infty})$。记 $P$ 下标表示向相应资料作条件平均，写
$$
     D=P_{L,W}U-P_LU,\qquad
     B=P_{L,Y}U,\qquad e=P_{L,Y,W}U-B .
$$
由 (4) 有 $E|e|^2=O(R^{-\infty})$，下文这种写法一律指任给所需负幂后取格距上极限。向量长度是欧氏范数。特别有
$$
              P_{L,W}B-P_LB=D-P_{L,W}e .
$$
设 $A_0,A_1$ 分别为给定 $L$、给定 $L,W$ 后 $B$ 的条件协方差算子范数，$M$ 为给定 $W$ 后 $U$ 的同一范数。给定 $W$ 后 $X$ 与 $U$ 条件独立。由条件方差分解及 (4)，
$$
 \begin{aligned}
        A_0&\le E[M+|D|^2\mid L],\\
        A_1&\le 2M+2E[|e|^2\mid L,W],\\
        EM&\le C_\delta R^{3/4+\delta}.
 \end{aligned}                                                       \tag{5}
$$
第一行先从 $B$ 退到 $U$，第二行将 $B$ 写成 $P_{L,Y,W}U-e$。末行只在**整张面** $W$ 上用[条件协方差算子 (2)](../mask/covariance.md#磁窗阵列)，按固定倍数改 $r$ 可覆盖全部支撑，截断按元素恢复。这里没有把关于 $W$ 适应方向的指数矩界用在局部真片上。

令 $h$ 为 $Y$ 给定 $L,W$ 及给定 $L$ 两律的 Hellinger 距离，平方定义为两密度平方根之差的平方积分。则 $E h^2\le a_*$。令 $b=P_{L,W}B-P_LB$，在两份资料固定后取方向 $v=b/|b|$，零时任取单位方向。对 $v\cdot(B-P_LB)$ 配两密度之差，分解成平方根之差与平方根之和，用 Cauchy 得
$$
                   |b|^2\le 2h^2(A_0+A_1+|b|^2).
$$
在 $h\le1/2$ 上吸收末项，其余用 $|b|\le C R^{1+\delta}$。用 (5)、$E|D|^2\le C R^{1+\delta}E|D|$ 及 $x=E|D|$ 得
$$
     x\le C\sqrt{a_*(C_\delta R^{3/4+\delta}+R^{1+\delta}x)}
                  +C R^{1+\delta}a_*+O(R^{-\infty}).
$$
故 $x\le C_\delta R^{3/8+\delta}\sqrt{a_*}+C R^{1+\delta}a_*+O(R^{-\infty})$。代入 (3)，除以 $\sqrt n$，即给各点一阶误差的平均界。

最后对每个 $i$ 将 $L$ 的邻片放大到以 $i$ 为中心、半径 $R$ 的方片，记新资料为 $L_i'$。对任何 $Z$，
$$
           E|Z-P_{L_i'}Z|\le2 E|Z-P_L Z|.
$$
取 $Z=P_WF_i$，切向平移使左端等于 (1) 所需的同一个量。于是用平均界，取 $\delta$ 充分小即得 (1)。

## 稀疏的二进读数

下面把 (1) 的第二项也换成严格可和的幂。额外使用[双白环的真盒条件比较](../mask/buffer.md)。记 $q=2\Delta>1$，固定 $1<q_0<q$。在上面各真角面和方片的任意子表给定下，两个相距 $d$ 的单位真盒中取有界读数，允许共同依赖已知资料，平均绝对条件协方差为 $O(d^{-q_0})$。若第二端含 $m$ 个互相也至少相距 $d$ 的真盒，允许另付 $C m^{C}$。单位可改用固定倍数。以下使用这些上界时一律先固定物理几何再取格距上极限。

令 $U_i$ 现在为上述位置的任意局部真盒读数，允许依赖 $X$，各阶矩有统一上界。各真盒支在 $0\le z\le b+2$，切向位置与 $i$ 距离为 $O(1)$。设 $C$ 为 $X$、$L$ 或 $X\vee W$，取同一张 $Y$ 使 (3) 和
$$
              I(X_{b+3}:Y\mid X)\le C_b R^{-1}\log^6 R
$$
同时成立。只须在选高度时对两项分别除以其平均上界再求和。由整面分隔、链式及数据处理，即有 $I(U:Y\mid C)\le C_b R^{-1}\log^6 R$。下文常数记作 $c_1,c_2,\ldots$ 或用 $\lesssim$ 区分。

存在 $\gamma>0$ 使
$$
       E\sum_{i\in\Lambda}|P_{C,Y}U_i-P_C U_i|^2
                                      \lesssim R^{1-\gamma}.       \tag{6}
$$
选充分小的 $\lambda>0$。将指标按两个坐标分别对 $\lfloor R^{1-\lambda}\rfloor$ 取余分组，每组有 $m\asymp R^{2\lambda}$ 个单位盒，间距 $\gtrsim R^{1-\lambda}$。各组内对 $U_i$ 先截到 $[-R^\delta,R^\delta]$，其中 $\delta>0$ 充分小，误差任意快降。再独立抛一枚条件均值为 $U_i/(2R^\delta)$ 的符号 $\xi_i\in\{\pm1\}$。任取组内次序，令 $\xi_{<i}$ 表本组中在前的符号。条件熵链式给出
$$
 \begin{aligned}
   \sum_{i\ {\rm 同组}} I(\xi_i:Y\mid C)
       &\le I((\xi_i)_{\rm 同组}:Y\mid C)
                  +\sum_{i\ {\rm 同组}} I(\xi_i:\xi_{<i}\mid C)\\
       &\lesssim R^{-1}\log^6R+m^{c_1} R^{-(1-\lambda)q_0}.
 \end{aligned}
$$
第二行中，符号正号概率甚至给出其余符号后仍在 $[1/4,3/4]$，其熵在此 Lipschitz。所需预测改变量的一阶范数，用差的符号作对偶，即为本点和全部前点一个有界函数的条件协方差平均上界。先对各私有硬币积分，再用双白环。由 Pinsker，每个左端信息至少为 $c R^{-2\delta}E|P_{C,Y}U_i-P_CU_i|^2$。先使 $(1-\lambda)q_0-2\lambda c_1>1$，再令 $2\delta<\lambda$，对 $O(R^{2-2\lambda})$ 组求和即得 (6)。

## 在整面与局部片之间改进次项

先回到 (1) 的 $F_i$，取 $U_i=F_i$。按 (4) 与 (6) 对 $C=L$ 有
$$
               E|D|^2\lesssim R^{1-\gamma},\qquad
               D=P_{L,W}U-P_L U ,
$$
因为 $P_{L,W}U=P_{L,W}P_{L,Y}U+P_{L,W}e$。于是 (5) 给 $E[A_0+A_1+|b|^2]\lesssim R^{1-\gamma'}$，其中 $0<\gamma'<\min\{\gamma,1/4\}$。这一次直接用 $|b|\le\sqrt2 h(A_0+A_1+|b|^2)^{1/2}$ 后取期望，用 Cauchy 及 (3) 即可，不须对 $h$ 分档。保持同样的中心平移，得到某个 $\alpha>0$ 使
$$
      \limsup_{r\to\infty}\|f_s-E[F\mid L_R]\|_1
                 \le C_N(\sqrt s\,R^{-1-\alpha}+R^{-N}).           \tag{7}
$$
特别地对每个 $\eta,\epsilon>0$，有 $p>1,\ \alpha'>0$ 使 $R\ge s^{-\eta}$ 时左侧的 $p$ 阶版本至多 $C_{\eta,\epsilon}s^{1/2-\epsilon}R^{-1-\alpha'}$。这里也可取 $\epsilon=0$，牺牲一部分 $\alpha$，仍用 $s^{-1}\le R^{1/\eta}$。

## 投影以后再读盖

在 (6) 的一般局部读数条件下，记
$$
       U_i'=P_{X,W}U_i,\qquad d=P_{X,Y}U'-P_X U' .
$$
有某个 $\alpha>0$ 使
$$
                 \limsup_{r\to\infty}\frac1n\sum_i E|d_i|
                              \le c_2\sqrt s\,R^{-1-\alpha}.        \tag{8}
$$
若读数是同一份测试的切向平移，且将上盖改作同高度、半径 $R/4$ 的真角，则对原点单项有同一上界。确实，所有平移小盖都在所选大盖内，逐项用条件 Jensen 即得。这一估计允许先取真格极限才有每阶统一矩，例如每个固定 $s,R$ 在该极限有统一的归一磁差矩。

为证 (8)，记 $e'=P_{X,W,Y}U-P_{X,W}U$。由 (6) 对 $X$ 和 $X\vee W$ 分别使用，
$$
      E|e'|^2+E|d|^2\lesssim R^{1-\gamma},\qquad
          d=P_{X,Y}U-P_XU-P_{X,Y}e' .
$$
设 $v_i$ 为 $d_i$ 的符号。对给定 $X,Y$ 及给定 $X$ 两份 $W$ 的条件律，记 Hellinger 距离为 $\widetilde h$。由 (3) 中去掉 $V$ 的版本有 $E\widetilde h^2\lesssim sR^{-1}\log^6R$。令 $C_1,C_0$ 为这两份律下 $U'$ 的协方差矩阵。沿同一份 $v$ 比较两律，
$$
     \sum_i |d_i|\le \sqrt2\,\widetilde h\,
            [v^\top(C_0+C_1)v+n|d|^2]^{1/2}.                       \tag{9}
$$
即使给定 $X$ 的参考律中也将 $v$ 固定在刚选的方向。矩阵序有
$$
       C_0\le\operatorname{Cov}(U\mid X),\qquad
       C_1\le2\operatorname{Cov}(U\mid X,Y)
                      +2E[e'(e')^\top\mid X,Y].
$$
这两式只用正交投影，第二式先在两律中的实际律下补 $Y$。对原读数矩阵逐元用双白环，必要时以充分高阶矩截断并稍减 $q_0>1$，得
$$
          E[v^\top(C_0+C_1)v]\lesssim n R^{2-q_0}+nR^{1-\gamma}.
$$
故 (9) 取平均用 Cauchy 即给 (8)，可取 $\alpha<\frac12\min\{q_0-1,\gamma\}$。这里先对 $U$ 估计局部两点，再经 $W$ 投影。$U'$ 本身不要求在单位盒内可读。
