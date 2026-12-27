# 附加桥的一访绝对连续性与真实前缀的活动端

**研究推导，待复核。** 用[余图中段的无场平方和](middle.md#读完一根弱桥以后)的三维最近邻零场四分量单位球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂、合格初表 $q$。仍用该页的非负非零光滑磁窗 $F$，$m=s^3 b_s$，$\Pi$ 是已完成的指定共表桥，$p$ 为其末图。可以有固定条普通桥和一条**任意弱端** $W\to f$，其余端窗在 $[0,F]$，$V_q(W,F)\le C$。也可以没有旧桥，直接在 $q$ 上开始。

## 结论

再读一条主桥 $\Gamma:w\to F$，$0\le w\le F$。按主桥任一真实停法 $\sigma$ 选一批格点 $D\subset sK$，$K$ 为 $\{F>0\}$ 的内紧盒。停法可以读全部旧桥及主桥到此为止的格步和时间，可用独立随机数，不预读剩余停留和实际终点。未停或已结束时 $D$ 取空。$p_*$ 为读完主桥后的表，$I_t$ 是未缩放格点，$\zeta$ 是寿命，所有时间除以 $m$。记 $L'$ 是在 $p_*$ 上新开的 $F\to F$ 桥的时间。则
$$
   \boxed{\begin{aligned}
       &\int d\Pi\int d\mu^p_{w,F}\int L'(D)\,d\mu^{p_*}_{F,F}
                                             \longrightarrow 0\\
    \Longrightarrow\quad
       &\int d\Pi\int d\mu^p_{w,F}
             \left(\int_\sigma^\zeta\mathbf1_D(I_t)\,dt\right)^4
                                             \longrightarrow 0 .
   \end{aligned}}                                                     \tag{1}
$$
起窗 $w$ 可由旧桥选取。各测度均未归一。结论保留 $\Pi$ 的联合读法，不能在看到一份概率趋于零的特殊旧桥报告后，仍将其不计代价地归一。下面先以[四分量中段回用](../duplicate/recycle.md)证明 (1)，再把主桥切到真实的活动端。

## 要用的带场比较

在平面 $A=(Y,Z)$ 加实场 $\lambda Y(F)$，实轴乘 $\sqrt2$，$\lambda\ge1$ 固定，另两根实轴的条件符号二点为 $B,C$。$P_p$ 表带场与无场的配分比，$\mathbb E_{p,\lambda}$ 含分块半径平均，约定
$$
           \mathcal E_\lambda U
                   =\int d\Pi\,(P_p/P_q)\mathbb E_{p,\lambda} U .
$$
把任意真实桥再读下去时，场留在全部已读桥的余图。固定 $\lambda$ 可对这些桥和有界的微观筛选撤场，也可乘固定紧盒的全程时间的任意固定次幂。确实[两份带场测度](../frame/fresh.md#两份带场测度)中末图的方差恢复、四阶亏损及配分比高矩对任意固定条数同样成立。用同一 $F$ 支配所有普通腿后，指数的第 $2j$ 项只多固定数目的磁腿，[同窗磁矩](../unmarked/extra/weak.md#同窗磁矩)的级数仍收敛。真实时间用[多添普通桥](../frame/restart.md#多添普通桥)的高矩。

设 $a$ 为平面平方半径，$H_{ij}=\widehat E_{a,\lambda} Z_i Z_j$，$v_i=H(i,F)=\lambda^{-1}\widehat E_{a,\lambda} Y_i$。用
$$
 \alpha=1/\sqrt2,\qquad p_F=G*F,\qquad
         \phi=F/(\alpha p_F),\qquad r_i=m^{-1}\phi(i/s)v_i ,
$$
其中 $G$ 是磁核分离极限，$\phi$ 用未定标的函数，$r$ 已是点权。有
$$
      \limsup_s\mathcal E_\lambda B(r-F,r-F)\lesssim\lambda^{-1},
              \qquad \limsup_s\mathcal E_\lambda B(r,r)\lesssim1,       \tag{2}
$$
且 $C$ 也成立。列出从[末图的角图换窗](../frame/fresh.md#均值中的两张核)到本式的两处变化。

* (2) 非负，旧桥各普通腿均可放大到 $F$。此时去掉全部旧桥后，另开 $F\to F$ 桥的零、一、二次读数与在 $q$ 上直接读相同，只多旧桥质量的极限因子。按[子表总变差](../frame/restart.md#多添普通桥)与时间高矩即可，需要时先令 $F$ 的方差为一。$q$ 上的读数按该页 (1) 计算，取包含 $\operatorname{supp}F$ 的更大正窗作比较。故将 $B(r,r)$ 中的两臂换成共表时，平方展开三项的极限仍相消。
* 所需的近对粗界可把全部旧桥都染在 $X$ 轴，此处 $X$ 取 $B$ 的实色。记 $D_i^0=(X_i^2-Z_i^2)/2$，有 $h$ 条普通旧桥和一条弱桥时
  $$
         \mathcal E_\lambda[B_{ij} H_{ij}]
              \ \le\ \langle X(W)X(F)^{2h+1}D_i^0 D_j^0\rangle_q .
  $$
  没有弱桥就把磁因子换成 $X(F)^{2h}$。同所引页 (3)，先在末图旋转，放开磁配法后各新增项非负。场端在 $Y$ 轴，故两块格条件给无场上界。两枚标记不上磁桥时，用[两平面分离](middle.md#在两平面间分开旧桥与圈)提出磁腿，剩一次二荷核。上磁桥时必两枚都上路，允许分属不同桥，紧区上的总和除以 $m^2$ 有界，由时间高矩。由于 $3-2\rho<0$，这给出所引页 (4) 第一行的原幂。第二行只用新桥的最大胞时间，仍由同一分格得到。于是逐档 Cauchy 支付换成共表的总差，格距上极限为 $O(1/\lambda)$，证得 (2)。

## 只在无场上求平方和

在平面中记 $A^0$ 为同一份 $a$ 的无场二点，$z=(Y+\mathrm iZ)/\sqrt2$。有
$$
   \widehat E_{a,\lambda}z_i\bar z_l
         =H_{il}+\tfrac{\lambda^2}2 P_{a,\lambda}(iF;lF)
         \le A^0_{il}+\tfrac{\lambda^2}2 v_i v_l .                   \tag{3}
$$
这里 $P_{a,\lambda}(iF;lF)$ 是带场两条指定横桥的质量。等式按[角图的两种配法](../duplicate/angle.md#逐路差和双角上界)展开，第二项用该页 (4)。第一项 $H_{il}\le A^0_{il}$，由无场圆周中给出 $Z$ 的平方表，$Z$ 的符号二点递增，$Y$ 的场配分递减，应用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)的同一证明即可。这里两块均为单轴，交叉对数导数只用 Ising 的第二 Griffiths。不需要带场横向核对 $a$ 单调。

沿用[两张真实磁窗](../duplicate/recycle.md#两张真实磁窗)的四枚有序时刻 $k,i,l,j$，全部在 $\sigma$ 以后，各乘 $\phi$，须 $j\in D$，$i,l$ 分在固定互离的 $I,J$。首段在 $A$ 读 $w\to k$，占用量为 $T^\chi$，时长为 $t_\chi$。令
$$
     U_{kj}=(v_k v_j)^{-1}
       \int \mathbf1_{\{\sigma<t_\chi,\ j\in D\}}
                      v_j(a-T^\chi)\,d\mu^{a,\lambda}_{w,k}(\chi).
$$
零分母取零。由 $w\le F$ 与 $v$ 的单调性得 $0\le U\le1$。按所引页 (2) 的拼接，在主桥一次、新桥一次均加 $\phi$，给出
$$
       d_\lambda=\mathcal E_\lambda\sum_{k,j}
                  U_{kj}r_k r_j B(k,F) C(j,F)\longrightarrow0 .      \tag{4}
$$
这是用 (1) 的前提，固定 $\lambda$ 撤场，额外的主桥一次时间可先截断再用高矩。

在主桥四刀测度上五段依次给 $A,B,A,C,A$。先读首尾，再将中间角横桥用原角图的 $\widehat E_{a,\lambda}z_i\bar z_l$ 上控，按 (3) 分两项。暂只计
$$
            B(k,r)\le2B(k,F),\qquad C(j,r)\le2C(j,F),
                     \qquad P_a(\lambda F)\le L ,                   \tag{5}
$$
最后一处是**角图本身**的带场与无场配分比。由 $v_i v_l$ 给出的项逐行求和后至多为 $2\lambda^2 d_\lambda$。$A^0$ 项由[两列 Schur 检验](../duplicate/interior.md#中间两枚时间)上控为
$$
        2 d_\lambda^{1/2}
          \left(\mathcal E_\lambda
                     \mathbf1_{\{P_a\le L\}}\|\mathcal T_0\|_{\rm HS}^2
           \right)^{1/2} .
$$
$\mathcal T_0$ 取[无场中段 (1)](middle.md#读完一根弱桥以后)，再乘两枚 $\phi$。确实两列的权分别为 $\sqrt{r_k/B(k,r)}$ 和 $\sqrt{r_j/C(j,r)}$。这里由 $\mathcal E_\lambda$ 回到无场分块只多因子 $P_a/P_q\le L$，故固定 $\lambda,L$ 时误差趋零。

## 在真实四刀上删去大值

高配分比及坏行均在使用 (3) 以前处理。先截主桥在 $\operatorname{supp}\phi$ 上的总时间至多 $M$，删去部分在固定场的格距上极限中由无场高矩控制。把 $B,C$ 两段都改到 $A$，使 $a$ 只增。按[同一底层的改色](../traceaxis/color.md#一份公共的底层测度)，保留真实格步、全部时间和最终场，$P_a>L$ 仍成立。去掉四个时间标记后至多付 $M^4\|\phi\|_\infty^4$ 倍的
$$
             \mathcal E_\lambda
                      \big[\mathbf1_{\{P_a>L\}} H(w,F)\big]
                                  \lesssim_\lambda L^{-1}.
$$
确实 $H(w,F)\le v_F$。回到无场平均后用
$$
     P_a\,\mathbf1_{\{P_a>L\}}v_F
       \le (\lambda L)^{-1}
               \widehat E_{a,0}e^{\lambda Y(F)}
               \ \widehat E_{a,0}\!\left[|Y(F)|e^{\lambda Y(F)}\right].
$$
右边在旧桥和无场分块下由 Cauchy 及固定场磁矩支付。故可固定 $\lambda,M$ 先送 $L\to\infty$。

若 $B(k,r)>2B(k,F)$，只将 $C$ 段改到 $A$，$B$ 不动，$r$ 只增。去掉后两枚时间，按[坏行的两段](../duplicate/recycle.md#将另一张单轴图的那一段放回角图)余下费用至多为
$$
   C M^2 \mathcal E_\lambda \sum_k r_k |B(k,r-F)|
       \le C M^2
            \sqrt{\mathcal E_\lambda B(r,r)
                        \mathcal E_\lambda B(r-F,r-F)} .
$$
另一坏行将 $B$ 段给 $A$，去掉前两枚时间。由 (2)，固定 $M$ 送 $\lambda\to\infty$ 可去掉两项，再放开 $M$。恢复四刀的无场测度，只取四处都在 $D$ 的部分。中间两处近对由最大胞时间及总时间高矩去掉，余下用有限对互离盒。因 $\phi$ 在 $K$ 有正底，得到 (1)。

## 在较早的真实前缀另起步

按 $d\Pi\,d\mu^p_{w,F}$ 在未结束的任意停法 $\tau$ 给出报告 $\omega$，用 $\mathcal R$ 表它的边缘。当前表为 $Q$，当前非负活动端为 $Y$，可为真点。将 $Y$ 按 $V_Q(Y,F)=1$ 归一，则给定报告的续路恰为 $\mu^Q_{Y,F}$。允许在 $\omega$ 上选择任意格点终窗 $0\le g\le F$，写 $h_\tau=V_Q(Y,g)$。假设在所用报告上
$$
       \lim_{\epsilon\downarrow0}\limsup_s
                     \mathcal R\{h_\tau<\epsilon\}=0 .              \tag{6}
$$
对 $g=F$ 无此要求。用 $\mathcal R$ 和续路概率 $\mu^Q_{Y,g}/h_\tau$ 作联合读数，记积分为 $\mathbb E^g$，其中 $h_\tau=0$ 的报告略去。续路任一停法 $\sigma$ 的报告可保留 $\omega$。以 $T_j^{>\sigma}$ 表未定标余时，写
$$
      m_j=\mathbb E^g_\sigma T_j^{>\sigma},\qquad
      C_j=\mathbb E^g_\sigma\int T_j\,d\mu^{p_*}_{F,F}.
$$
则在报告 $\{h_\tau\ge\epsilon\}$ 上有
$$
   \boxed{\qquad
     \lim_{L\to\infty}\limsup_s
       \mathbb E^g\frac{\mathbf1_{\{h_\tau\ge\epsilon\}}}{m}
                   \sum_{j/s\in K} m_j\mathbf1_{\{m_j>L C_j\}}=0 .
     \qquad}                                                        \tag{7}
$$
所以按 $\mathcal R$ 看，活动端桥下的条件尾依概率趋零。若直接取 $g=F$，(7) 就是[奇异部分的排除 (6)](../frame/column.md#尚未消去的量)，在这类活动端的报告平均下成立。不要求未归一的 $Y$ 有磁响应下界。

说明换终窗的一步。设 $B_0$ 为主桥的实际终点，$\chi_g=g(B_0)/F(B_0)$，在原测度以 $\mathbb E_\sigma$ 表合并停法的条件期望，$h_\sigma=\mathbb E_\sigma\chi_g$。若 $C_j^0$ 表 $g=F$ 时的 $C_j$，则
$$
       \mathbb E^F \frac1m\sum_{j/s\in K}
                         h_\sigma |C_j-C_j^0|\longrightarrow0 .     \tag{8}
$$
这是[终点与一枚新增时间 (1)](../duplicate/terminal.md#结论)，其中主桥开始以前已经有旧桥。其证明的输入在这里逐项满足。末图 $p_*$ 或再读一条 $F\to F$ 后的表对任意格点子窗的磁行，依[末图整行](relative.md#支配窗以下及真点起步)和[受控磁腿](../arrival/linear.md#结论)逐条比较，参考行改成 $V_q(\cdot,F)$。验证此总变差时先把全部非弱端放大至 $F$。先读含 $W$ 的一条，按[任意弱起窗的分拆 (5)](relative.md#旧桥的起窗也任意弱)对 $F_i\delta_i$ 求和，Cauchy 即得整行误差。再读其余普通桥。每步的普通窗方差及四阶亏损均恢复，由同一末图估计。带紧区时间的比较由开篇所用高矩截断。将磁配分逐项恢复以后，所引页 (4) 的两项分别来自主桥的终点和主桥在 $j$ 处切开，均在 $\sigma$ 的当前图上读。该页 (5) 只用一枚插入时的 Rayleigh 比较即给 (8)，容许在报告上选 $g$。

固定 $\epsilon$。若 $\mathbb E^g[\mathbf1_{\{h_\tau\ge\epsilon\}}\sum_D C_j/m]\to0$，再限 $h_\sigma\ge\delta$，则按 (8) 在原测度有 $\mathbb E^F\sum_D C_j^0/m\to0$，其中临时限制并入 $D$。由 (1) 余路 $D$ 时间趋零。换回 $g$ 至多乘 $\epsilon^{-1}$。$h_\sigma<\delta$ 的报告在换回后的质量至多 $C\delta/\epsilon$，时间高矩仍至多多付 $\epsilon^{-1}$，故可令 $\delta\downarrow0$。取 $D=\{j\in sK:m_j>L C_j\}$ 作对角抽取，得 (7)。最后由 (6) 去掉 $\mathcal R$ 中的低响应报告只断言依概率结论。

这里的主起窗在进入真实停法链以前仍受一枚普通磁窗支配。单独给定任意弱端，若没有这份历史来源，不能在 (1) 里直接用它作 $w$。
