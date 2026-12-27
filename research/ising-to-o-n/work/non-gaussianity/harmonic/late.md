# 出大盒以后回访近点

**研究推导，待复核。** 在[普通桥](infinite.md)的三维最近邻零场模型、任意固定有限 $N\ge3$、端点选态下，以下回访上界不要求 W。取实际步列、实际时间 $T_y$，包含末次访点。做法是在一份原桥上把中段反向，两枚切点各给一对同号腿。参照 XY 的[逆向切段](../../large-charge/densityescape.md#前缀条件下的两次访问)。这里直接按球面普通桥密度，也可先在有界度数和有界非负键强的任意有限图使用。

## 两枚指定的有序访问

令 $\mathbb P_{a,x}$ 为按 $G(a,x)>0$ 归一的普通桥，记 $z_i=s_i^1+\mathrm i s_i^2$。取两处不同位置 $v,y$，$v\prec y$ 表示在某次访问 $y$ 前已访问过 $v$。可以重复访问。置 $u=\delta_a+\delta_y$，则
$$
  \boxed{\begin{aligned}
    \mathbb P_{a,x}(v\prec y)
       &\le C \left(1+\frac{G(y,x)}{G(a,x)}\right)
                                      \pi[z_u^2\bar z_v^2]\\
       &\le C' \left(1+\frac{G(y,x)}{G(a,x)}\right)
                                        (G(a,v)+G(y,v))^2 .
     \end{aligned}}                                                 \tag{1}
$$
右侧可同时控制 $\mathbb E_{a,x}[\mathbf1_{\{v\prec y\}} e^{c(N_v+N_y)}]$，只需按固定 $c>0$ 改常数，$N_j$ 为访问次数。

先积分原桥两个实际时刻，要求先在 $v$ 后在 $y$。切成三条桥 $a\to v,v\to y,y\to x$，将中段倒转，不改[共表密度 (4)](../traceaxis/active.md#普通链的绝对时间)。每份收缩都有两枚腿内积二。三条指定桥的共表总质量因此至多为
$$
       \pi[z_u^3\bar z_v^2\bar z_x]
            \le 3 G(u,x)\,\pi[z_u^2\bar z_v^2]
            \le 6 G(u,x)G(u,v)^2 .
$$
第一个上界保留 $a,y,y$ 三枚正腿及所指定配对，其余项全非负。下一步固定正源 $u$，在负侧按[同号插入比](../frame/orient.md#同号端撤场)先去掉 $x$ 腿，最后用两次相同的比较。各处都允许标记点与原端点重合。

说明从有序时刻回到有序访问的代价。固定有限路线后，各次停留在每个位置上只受正单纯形约束，密度含 $(1-T_j)^{\kappa-1}$ 及全图剩余方向配分。条件于 $v,y$ 以外的全部停留，在两处改变时间仅改动有界条边，故与去掉这部分配分影响后的两份独立单纯形律之比有固定上下界。于是指定的一次 $v$ 停留与一次 $y$ 停留，时长乘积的条件均值至少为
$$
                        c_0/[(N_v+\kappa)(N_y+\kappa)] .
$$
若 $v\prec y$，先在路线中挑一对这种访问。将邻接 $v,y$ 的所有边各升强 $e^{c+1}$ 倍，未归一桥密度至少增大 $e^{(c+1)(N_v+N_y-1)}$ 倍，见[局部访问](infinite.md#非爆炸与局部访问)。故带次数指数矩的事件质量至多为升强图上两时刻积分的固定倍。

在升强图上用刚才的三桥界。两点及 $\pi[z_u^2\bar z_v^2]$ 与配分比只增大固定倍。后一项可写成
$8\pi[s_u^1 s_v^1 s_u^2 s_v^2]$，由两对指定配对或轴旋转直接计算。给定各坐标绝对值，按两色的奇点集分别用[逐边的升强比较](infinite.md#有限改动后的换端)即可。除以原图桥质量得到 (1)。在周期图上先取局部极限时也可给实际路线截断步数，再放开截断。

## 大盒和小盒

回到三维端点，取 $a=0$，$Q_R=\{|i|_\infty\le R\}$，$g_R=G(0,R e_1)$。记 $E_R(y)$ 为在首次出 $Q_{4R}$ 后访问 $y$。对 $|y|_\infty\le R$，
$$
 \boxed{\qquad
     \mathbb P_{0,x}(E_R(y))
          \le C (R g_R)^2
                         \left(1+\frac{G(y,x)}{G(0,x)}\right).
        \qquad}                                                     \tag{2}
$$
确实此前至少经过 $R$ 个不同的 $v$，$2R\le |v|_\infty\le4R$。在这些位置对 (1) 第二式求和，两个至 $v$ 的磁二点均由[轴值上界](../../continuity/prediction.md#逐点的尺度比较)控制。由[红外消失](../summable/vanish.md)，$R g_R\to0$。

说明先取体积的次序。对固定的原始两端，在充分大的周期图上出 $Q_{4R}$ 必须访问该壳的至少 $R$ 个不同点，哪怕以后一直走到周期接缝。单次访问按[第一停留的证明](infinite.md#非爆炸与局部访问)由 $C G(0,v)G(v,x)/G(0,x)$ 控制。故固定 $x$，先取周期上极限，再令 $R\to\infty$，出盒质量至多 $C_x(R g_R)^2\to0$。固定盒内的总步数由同文逐点指数矩控制。因此普通桥在热力学极限中仍是总质量一的有限路线，以上格点事件及有序访问可直接使用。

若 $r,R$ 都是[两团比较](../onset/pin.md#结论)的合格半径，$2r\le R$，$b_R^2=\pi[z_0^2\bar z_{R e_1}^2],\,d_r=b_r/g_r$，则
$$
    \boxed{\qquad
     \mathbb P_{0,x}\{\text{出 }Q_{4R}\text{ 后回到 }Q_r\}
         \le C r^2 R^2 \frac{b_R^2}{d_r}
                   \left(1+\max_{y\in Q_{2r}}\frac{G(y,x)}{G(0,x)}\right).
       \qquad}                                                      \tag{3}
$$
在回到 $Q_r$ 的路上还要经过至少 $r$ 个不同的 $y\in Q_{2r}$。对每份 $v,y$ 用 (1) 第一式，三项 $\pi[z_u^2\bar z_v^2]$ 按两团上界均为 $O(b_R^2/d_r)$，其中远团合点。于是对两个壳求和后除以 $Rr$ 即得 (3)。不用纪录而只用 (1) 第二行，也有将 $b_R^2/d_r$ 换成 $g_R^2$ 的版本。

## 无穷远桥的全部局部访问

假设 W。固定 $D$ 有限，让终点 $|x|\to\infty$。到 $x$ 的真实普通桥在 $D$ 内的全部访问记录，包括先后、连续停留时长及每次访问相邻的出入步，按全变差收敛到[无限桥 (2)](infinite.md#逐个真实步的极限)的同一记录。事实上先截到首次出 $Q_{4R}$，由该文的[首出](infinite.md#任一固定区域的首出)即得收敛。按 (2) 对 $D$ 求和，未读记录出现任何访问的概率上极限至多 $C |D|(Rg_R)^2$，用到固定 $y$ 的 $G(y,x)/G(0,x)\to1$。对无限桥也有同一尾界，先截到固定步数用有限桥极限即可。最后送 $R\to\infty$。

特别地，以下为等式，$\mathcal L_j$ 按复线性延拓，
$$
  \boxed{\qquad
       \mathbb E_{a,\infty} T_y
          =\lim_{|x|\to\infty}\frac{\pi[z_a z_x\bar z_y^2]}{2G(a,x)}
          =\tfrac14(\mathcal L_1+\mathrm i\mathcal L_2)
                                      (z_a\bar z_y^2).
        \qquad}                                                     \tag{4}
$$
这里用[有限桥一访](../traceaxis/active.md#普通链的绝对时间)、[有号极限](infinity.md#结论)及 $T_y\le1$。任意固定有限位置的联合时长矩也可先以有限桥计算。尤其对合格半径 $r$ 和 $|y-a|_\infty\asymp r$，
$$
        \Pr_{a,\infty}\{N_y>0\}\asymp
                  \mathbb E_{a,\infty}T_y\asymp b_r .
                                                                    \tag{5}
$$
在有限桥公式中令 $x$ 沿更远宽纪录趋于无穷，用[指定端点的近侧访问 (7)](../onset/pin.md#指定端点的真桥)即可。

## 无穷远桥的期望占时轮廓

仍假设 W，取 $3/2<\rho<2$ 的宽二荷纪录 $r$，$\alpha=1/\sqrt2$。对任意固定 $0<\delta<C$，
$$
  \boxed{\qquad
    \frac1{r^3}\sum_{\delta r\le |y|_\infty\le Cr}
       \left|\frac{\mathbb E_{0,\infty} T_y}{b_r}
                  -\alpha \frac{G(0,y)}{g_r}\right|^2
                                       \longrightarrow0 .
         \qquad}                                                   \tag{6}
$$
故在整盒内用一次绝对误差求平均也趋零，按 $r^3 b_r$ 归一的平均占时在格胞极限中有密度 $\alpha\mathcal G$，$\mathcal G$ 为 $G/g_r$ 的分离磁核极限。

确实，以 $i/r$ 为真二荷位置，$j/r$ 为普通磁腿，分属有正间隙坐标面隔开的两盒。对每个 $r$ 先取终点 $x$ 沿更大纪录充分远，使
$$
        \pi[z_x z_j\bar z_i^2]/(2G(0,x))
                   =\mathbb E_{0,\infty}T_{i-j}+o(b_r)
$$
在所需位置上一致，由 (4) 和平移不变性即可。将其代入[一根弱腿和真二荷 (1)](../blocktilt/stiff.md#结论)的 $k=1$ 式，得到
$$
      r^{-3}\sum_{j/r\text{ 在第二盒}}
          \left|\frac{\mathbb E_{0,\infty} T_{i-j}}{\alpha b_r}
                           -\frac{G(i,j)}{g_r}\right|^2\to0
                   \quad\text{关于第一盒内的 }i\text{ 依测度}.
$$
这里实际的一阶张量是上面三处矩除以 $\alpha b_r\sqrt{r^3}$，参考张量是 $2(1+o(1))G(i,j)/(g_r\sqrt{r^3})$。由 (5) 上界可在 $i$ 上再平均。把第一盒取得充分小，使每个所需位移在稍大的第二盒中可取，一共有限个这种盒对覆盖给定环带，便得 (6)。最后在 $|y|_\infty<\delta r$ 用[一近一远 (3)](../twoplane/regular.md#结论)沿更大纪录送终点，得
$\mathbb E_{0,\infty} T_y/b_r\lesssim (r/(1+|y|_\infty))^\rho$。磁核也有同一上界，故该部分对一次平均至多付 $C\delta^{3-\rho}$。
