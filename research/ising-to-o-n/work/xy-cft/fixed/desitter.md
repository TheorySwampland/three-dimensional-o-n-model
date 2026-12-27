# 常数源态的 de Sitter 作用与局部因果影

**研究推导，待复核。** 用[常数源的模生成元 (1)–(4)](araki.md#结论)、[真空完整物理共形表示](group.md#表示与局部几何)及[真空的水平投影](../armmotion/boost.md#水平投影与物理网)。三维临界自由 XY 取任一伸缩不动磁聚点。在完整物理空间中，$\mathcal R(U)$ 是时零单位球面开片 $U$ 的物理代数，$\xi_T$ 是常数三球面源态。$T$ 为任意固定实数。

## 结论

取实 de Sitter 空间
$$
  \mathsf S=\{(u,y)\in\mathbb R\times\mathbb R^3:
                         |y|^2-u^2=1\},
  \qquad u=\tan\tau,\quad y=n/\cos\tau,\quad |\tau|<\pi/2 .
$$
因果结构取 $\cos^{-2}\tau(-d\tau^2+dn^2)$。令 $\Sigma=\{u=0\}$，单位轴 $a$ 上快度 $s$ 的推进 $\beta_a(s)$ 保持 $y_\perp$ 且
$$
             (u,y_a)\longmapsto
              (\cosh s\,u+\sinh s\,y_a,\ \sinh s\,u+\cosh s\,y_a).
$$
存在 $SO_0(1,3)$ 的强连续酉表示 $U_T$，保持 $\xi_T$，在球心转动上等于原来的物理转动，在推进上满足
$$
       \boxed{\qquad
          U_T(\beta_a(s))=
          \Delta_{\mathcal R(H_a),\xi_T}^{-is/(2\pi)}
                              =e^{isB_{a,T}} .
              \qquad}                                               \tag{1}
$$
$H_a=\{n:a\cdot n>0\}$。这个群的每一张空间球面 $\Sigma_g=g\Sigma$ 上，对开片 $O\subset\Sigma_g$ 置

$$
                      \mathcal R_{T,g}(O)
                 = U_T(g)\mathcal R(g^{-1}O) U_T(g)^* .
$$
它只依赖面和开片。对另一张面 $\Sigma_h$，记 $\pi_h O$ 为其上与 $O$ 中至少一点有因果关系的所有点，包含光速及重合。则 $\pi_h O$ 是该面内开集，且
$$
           \boxed{\qquad
           \mathcal R_{T,g}(O)
                           \subset\mathcal R_{T,h}(\pi_h O).
                  \qquad}                                          \tag{2}
$$
特别，任意两张面上彼此严格类空的两片，其代数对易。若一片含另一片的整份因果影，就有对应的代数包含。各面的开覆盖生成、规则去缝和时零已知的对偶等式均由酉共轭保留。不要求变形后的表示在真空物理网的非零时刻按原来几何作共轭。

## 从共同的一阶图域积分

把六个生成元在 $\mathscr D=\operatorname{Dom}D$ 上均按反自伴约定写作 $\widehat Z$，即转动取真空微分，推进取 $i B_{a,T}$。视 $\widehat Z$ 为 $\mathscr D\to\mathcal K$ 的有界线性映射。它们的酉群都在 $\mathscr D$ 图范数下强连续，见[图域保持](araki.md#自伴闭包与图域保持)。对任意两个基生成元，在 $\mathscr D$ 上有型等式
$$
                        [\widehat Z,\widehat V]
                                  =\widehat{[Z,V]} .
                                                                    \tag{3}
$$
确实在两个推进之间，全部新增项按[球面速度 (3)](araki.md#两个磁项的交换子相消)化为
$[D,X((a\cdot n)(b\cdot n))]$ 的相反两份，以及两个乘子的零交换子。转动同推进之间的关系由球面窗的实际旋转协变得到，在有限带配对微分再按图连续性延伸即可。

$T=0$ 时六个方向正是 de Sitter 的实矩阵生成元。可按[球柱交换式 (1)–(2)](../copy/cylinder.md#生成元)核对，$[i B_{e_i},i B_{e_j}]=M_{ij}$，对应实矩阵的 $y_j\partial_i-y_i\partial_j$。第一轴的正快度在时零的时间速度为 $n_1$，由[完整盘模的方向](group.md#全部物理荷上的盘模量)固定。也可在紧化零锥中用代表 $(\sin\tau,n,\cos\tau)$ 和二次型 $|n|^2-(\sin\tau)^2-(\cos\tau)^2$，转动及推进只动前四坐标，除以末坐标恰得本页所用的实双曲面。向 $a$ 的推进在球柱坐标的速度为
$$
                (\dot\tau,\dot n)
               =\left(\cos\tau\,(a\cdot n),
                        \ \sin\tau\,(a-(a\cdot n)n)\right).
$$
在以 $a$ 为盘心的立体图中，就是单位盘的真空推进。

给出积分 (3) 的论证，避免对未截断磁迹要求任意高阶公共域。令 $V_Z(s)$ 为一个基方向的已知酉群。对两根 $\mathscr D$ 中的向量微分
$\langle V_Z(-s)\phi,\widehat V V_Z(-s)\psi\rangle$，只需普通范数下求导，在第二槽求导时先把 $\widehat V$ 移到第一槽。因为两份向量图连续，所得导数就是由 (3) 将 $\widehat V$ 换成 $\widehat{[Z,V]}$ 的同式。因此有限维常系数方程给
$$
       V_Z(s)\widehat V V_Z(-s)
                    =\widehat{\operatorname{Ad}(\exp(sZ))V}
                                  \quad\text{在 }\mathscr D .
$$

在单位元附近用六份指数依次相乘的坐标，以相应酉的乘积定义 $V(g)$。沿任意光滑曲线 $g(t)$，由上式及乘积求导
$$
           \frac d{dt}V(g(t))\psi=
             \widehat{\dot g(t)g(t)^{-1}}\,V(g(t))\psi
                                      \qquad(\psi\in\mathscr D).
$$
给 $g(0)=1$ 及固定 $h$，将 $V(g(t))V(h)\psi$ 同 $V(g(t)h)\psi$ 比较。微分方程相同，初值相同，差的范数平方导数为零，故得到局部群律。按路径分段及小方格同伦延到通用覆盖。每个群元可唯一分解为将 $(1,0)$ 搬到指定未来单位时向量的纯推进与一份转动之积。纯推进参数空间可缩，故环路只须检验原来的 $SO(3)$，其酉表示本来就通过 $SO(3)$。这给 (1)。转动和推进都保持 $\xi_T$，且保持 $\Sigma$ 的群元恰为转动，故各面的定义与表示该面的群元选择无关。

## 推进的因果影恰好相乘

先在 $\Sigma$ 上把点 $n$ 经 $\beta_a(s)$ 搬动，再取其在 $\Sigma$ 上的因果影，记为 $P_s(n)$。在球柱坐标中，时间为 $\tau$、方向为 $\omega$ 的点对应闭球冠 $\{m:m\cdot\omega\ge\cos\tau\}$。代入推进得
$$
            P_s(n)=\{m\in S^2:
                 n_\perp\cdot m_\perp+\cosh s\,n_a m_a\ge1\}.
                                                                    \tag{4}
$$
当 $n_a=0$，只剩 $n$。其余点的影子均在原来的同号半球内。把每份开半球等同于双曲平面，映射为
$$
                 n\longmapsto (1,n_\perp)/|n_a| .
$$

由双曲距离的双曲余弦公式，(4) 正是以对应点为心、半径 $|s|$ 的闭双曲球。令 $P_s(O)=\bigcup_{n\in O}P_s(n)$。对开片 $O$，这是开集。在每个开半球中可把闭球的并换成开球的并（$s\ne0$），而在分界大圆上的点原本就在 $O$ 内。沿最短双曲测地线分段，得
$$
          P_s(P_t(O))=P_{s+t}(O)\qquad(st\ge0).
                                                                    \tag{5}
$$
分界大圆始终只取各点自身。这个等式使逐次取时零影子不损失传播范围。

## 从真空推进传给实源推进

真空有
$$
          \operatorname{Ad} e^{is B_a}\mathcal R(O)
                           \subset \mathcal R(P_s(O)).
                                                                    \tag{6}
$$
给出从平面到整球的细节。对每个 $n\in O$，$P_s(n)$ 是半径严格小于 $\pi/2$ 的闭冠，且包含从零到 $s$ 中间各点的因果影。选一枚立体图极点在该闭冠以外。于是整段轨道都处在此平直图中，因位于 $(\tau,\omega)$ 的点属于图内的条件就是 $\omega$ 到极点的角距大于 $|\tau|$。该图在时零将闭冠送到通常的闭因果盘。由紧性，$n$ 的一只小开邻域及其足够小的时空开邻域也能在此图内搬完全程，且最终的全部因果盘都在 $P_s(O)$ 之内。用[真空的局部共形作用](group.md#表示与局部几何)搬到终点，再用[物理网的水平投影 (1)](../armmotion/boost.md#水平投影与物理网)放回目标片。按开覆盖生成，得到 (6)。可选的不同立体图由时零转动相连，论证只用紧内小片。

对任一实有界窗 $f$，
$$
               \operatorname{Ad} e^{it X(f)}\mathcal R(O)
                                                    =\mathcal R(O).
                                                                    \tag{7}
$$
只须对 $O$ 内的紧内小片验证。在其邻域取为一、支在 $O$ 的实光滑截断 $\chi$，将 $f$ 分为 $\chi f$ 和 $(1-\chi)f$。两乘子强对易，第一份的酉在 $\mathcal R(O)$ 中，第二份与该小片对易，见[完整球面磁迹](field.md#一张球面坐标片)。开覆盖生成及参数反号即得 (7)。

最后在整个物理空间上有强极限
$$
       e^{isB_{a,T}}
        =\lim_{N\to\infty}
             \left(e^{i(s/N)B_a}
                   e^{-i(s/N)T X(a\cdot n)}\right)^N .             \tag{8}
$$
确实两份单步酉之积和真一步的强导数在 $\mathscr D$ 上相同，两个差商作为 $\mathscr D\to\mathcal K$ 的算子范数在零点附近有界，由生成元的图界即得。对固定 $\psi\in\mathscr D$，真酉群在有限时段扫出的轨道在 $\mathscr D$ 中紧，故差商之差在这条轨道上一致趋零。用酉性作 $N$ 项望远镜给出 (8)，由稠密性推广，伴随同样收敛。

逐步用 (7)、(6)，再用 (5)，每份乘积的共轭都将 $\mathcal R(O)$ 送进同一 $\mathcal R(P_s(O))$。强极限保留包含。对于任意 $\Sigma_g,\Sigma_h$，把两者共同用 $h^{-1}$ 拉回，再将 $h^{-1}g$ 写成一份推进与时零转动的乘积。转动按真几何作用，刚才的包含处理推进，便是 (2)。同一面上的不交开片局域，故严格类空时的对易亦随之成立。
