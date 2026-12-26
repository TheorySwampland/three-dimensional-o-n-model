# 单镜双份检验推到整盒外的全部原角

**条件推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。仅假设标准柱曲率 H 有界。把[反对称张量](wedge.md)接到[六臂传递](../screen/crossbox.md)，不要求支撑占目标盒的比例趋零。结论适合给定一块内部历史后的检验。

## 条件预测与联合变差

固定 $0<\rho<1$、$l>\rho$，$R\to\infty$。在 $A=Q_{\lfloor\rho R\rfloor}$ 内给报告 $S$，允许私有随机数。再取任意实 $|X|\le1$，只用 $A$ 与私有数，允许与 $S$ 共用随机数。关于第一坐标为 $\lfloor lR\rfloor$ 的格面，按完全相同的规则读镜像 $T,X'$，其私有数与初始表的私有数彼此独立。令 $B$ 为 $Q_R$ 的全部外部真角，包括边界。下列结论对任意格距列、格距可变的报告都成立，
$$
 \boxed{\quad
 E|\operatorname{Cov}(X,X'\mid S,T)|\longrightarrow0
      \quad\Longrightarrow\quad
      E|E[X\mid S,B]-E[X\mid S]|\longrightarrow0 .
 \quad}                                                             \tag{1}
$$
特别地，镜面可选在**整个目标盒的外面**。

给 $A$ 的一张额外私有报告 $U$ 及对应 $U'$。若
$$
        \sup_{|f|\le1}
          E|\operatorname{Cov}(f(S,U),f(T,U')\mid S,T)|
                                       \longrightarrow0 ,
$$
则
$$
 \boxed{\quad
 E\|\mathcal L(U,B\mid S)-\mathcal L(U\mid S)\otimes\mathcal L(B\mid S)
                                  \|_{\rm TV}\longrightarrow0 .
 \quad}                                                             \tag{2}
$$
上确界只取实函数。两个结论的测试可在每格的整张表上选取，无需先指定一族光滑函数。

## 有界内端的单镜传递

先对任意支于 $Q_{\lfloor\rho R\rfloor}$ 的实 $|Z_R|\le2$ 给出
$$
       t_{\lfloor lR\rfloor}(Z_R)\to0
          \quad\Longrightarrow\quad
              E|E[Z_R\mid B]|\to0,\qquad
     t_h(Z)^2=E[Z\,\vartheta_h Z],
                                                                    \tag{3}
$$
其中 $\vartheta_h$ 为第一坐标 $h$ 处的反射。$t_h$ 为给定该整面的预测二阶范数。若 $l$ 比下文所用高度大，可将高度降到任意 $l'\in(\rho,l)$。事实上反射配对是整面给定后的预测在正转移算子上的矩。具体地，令 $m=\lfloor\rho R\rfloor$，$P$ 为[平稳整面转移](../../ising-ii/plane.md)，$z$ 为给定坐标 $m$ 整面后 $Z_R$ 的预测，移到零面。则 $t_{m+k}=\|P^k z\|_2$。由谱积分及 Hölder，
$$
         t_{m+j}\le 2^{1-j/k}t_{m+k}^{j/k}\qquad(0<j<k).
$$
更高的面只需用单调性。

为说明 (3)，将[短方臂法](../screen/crossbox.md)中 $n$ 换成 $R$、$u$ 换成 $\lfloor(1+\rho)R/2\rfloor$、$w=\lfloor\delta R\rfloor$，$0<\delta<(1-\rho)/100$。所引证明要求 $Z_n$ 支在 $Q_{o(n)}$，因为要对**没有统一上确界**的读数先作小壳预测，再用远处删边。这里各处使用模长界，不用小壳。逐步如下。

* 由最近邻分隔，只需考察 $\partial Q_R$ 上的测试。先在全格只切[六臂的侧墙](../screen/crossbox.md#中间的六个截面)，支撑距测试及 $A$ 都有 $\gtrsim_\rho R$ 余量。所以同文 (2) 直接给任意模一边界测试与 $Z_R$ 配对的改变量 $O_\rho(\delta^{2\epsilon})$，$\epsilon>0$ 来自小接线。再切外盖，按同文 (5) 只须在内部十字形自由图证六个中截面 $C_i$ 的联合预测一阶范数趋零。外盖代价可依赖已固定的 $\delta$。
* 对[逐臂乘积测试](../screen/crossbox.md#分别读取六臂)，先保留根部厚 $\eta R$ 的侧墙，$0<\eta<\delta$。每个删边组与本臂测试一同在自己的法向上和其余所有组、$A$ 保持 $\gtrsim\eta R$ 空隙。依次将四个横向组移向第一坐标正向约 $10R$，负向组先横移再移向第一坐标正向，正向组不动。终点处在 $A$ 与所有组之间可取第一坐标在 $(\rho,(1+\rho)/2)$ 倍 $R$ 的固定格面。反射 Cauchy 第一项用前述 $t_h\to0$，另一项只用[互离删边组 (2)](../stress/door.md#隔开的删边组)。沿各终端区间作同一切向条带的解析回传，任一中途反射平方中的 $Z_R$ 只用上确界，其余组仍间隔固定正比例。于是原位配对趋零。补删根部侧墙时仍只用模长界及细管删除，代价 $O_{\delta,\rho}(\eta^{2\epsilon})$，先送 $R$ 再送 $\eta$。
* 在十字形自由图中从六个乘积换到联合测试，照[分离两截面 (9)–(10)](../screen/crossbox.md#从六枚分别测试到任意联合测试)，只须切各臂一次。$\prod_i p_i$ 为切后各内截面 $W_i$ 的自由边缘积。由 $|Z_R|\le2$ 和 $W_i$ 到新增切口尚有 $\gtrsim\delta R$ 的余量，$E[Z_R;(W_i)_i\in\cdot]$ 相对 $\prod_i p_i$ 已有统一有界的密度。其余各臂两截面间的 Hilbert–Schmidt 界、截秩及基向量截断不含 $Z_R$。于是联合预测的一阶范数也趋零。

最后令 $\delta\downarrow0$ 即得 (3)。在全格先切有限多侧墙与外盖时，比较均可在大自由盒作，截面的有隙距离和各次删边区域均不依赖耗尽尺度。条件于截面后的内部核也只取有限格表。

## 给定历史的残差

按任意模一的实 $h(S)$，取
$$
       Z_R=E[h(S)(X-E[X\mid S])\mid A] .
$$
[整面预测 (1)](wedge.md#结论)给 $\|E[Z_R\mid M]\|_1=o(1)$，$M$ 为高度 $\lfloor lR\rfloor$ 的真面，故二阶范数亦趋零。事实上补上 $A$ 的私有数不改变 $B,M$ 给定 $A$ 后的律。由 (3) 得
$$
             \sup_{|h|,|g|\le1}
         |E[h(S)(X-E[X\mid S])g(B)]|\to0 .                          \tag{4}
$$
这里 $h$ 可逐格选择，因对任意选择均可应用 (3)。对于 (2) 只须在同一式中取 $X=f(S,U)$，允许 $f$ 逐格选择。

给定 $\epsilon'>0$。用[两端有限划分 (3)](../../ising-ii/compact.md#两端有限划分)选 $B$ 的一张有限分箱，箱数只依赖 $\rho,\epsilon'$ 和 H，使 $A,B$ 联合律的一阶误差至多 $2\epsilon'$。具体是对 $B$ 保留其箱，再按真实边缘给定箱的律重抽，内部记录连同私有数不变。所引结论先在两端都分箱，只重抽一侧由三角不等式和收缩至多多付一倍。给定 $A$ 后补充的所有私有数仍可用同一核。故 (1) 中模一联合测试 $H(S,B)$ 只须按箱替换成有限和 $\sum_j h_j(S)\mathbf1_{\{B\text{ 在箱 }j\}}$，代价至多 $4\epsilon'$。由 (4) 及 $\epsilon'\downarrow0$ 就得 (1)。同样处理 (2) 中的 $H(S,U,B)$，只需每箱取一个 $f(S,U)$ 及 $h=1$。条件积的那一项在给定 $S$ 下另取独立 $U$，同样的重抽误差仍然成立。这证明 (2)。

## 真盒筛选的应用

在[带真角报告的磁窗 (1)](wall.md#只要单条普通桥)中取 $A=Q_{4R}$，镜面足够远。只要该式的 $a^2 e\to0$，则 (2)、(3) 的消失结论可将 $B$ 换成 $Q_{\lfloor(4+c)R\rfloor}$ 的完整真外部，$c>0$ 固定。应用 (1) 时需把 $X$ 乘任意 $h(S)$，并未增加在固定 $S$ 下的弦长代价。这里换到整张外部用的是定性消失。它没有保留原有的 $1/6,1/8$ 次幂，不依赖统一正场假设。
