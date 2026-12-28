# 真空错号的根积在全部尺度上有固定倍数的能量上盖

**伸缩不动磁聚点上的研究推导，待复核。** 用[根积的圆环记号](rootrate.md#压强)，$a=-\log\rho$，$\chi$ 任意固定物理荷，$d=d_\chi$。$H_n=H_{\chi,n}$，$M_n=M_{\chi,n}$ 为[更换一枚端点后的上确界](naturalend.md#更换一个端点)。$T_{\chi,n}(F)$ 是从 $\rho^n$ 到 $1$ 的整段物理环算子。下列常数可依赖场、荷和基本倍率。

## 结论

有 $0<c<C<\infty$ 使每个 $n\ge1$ 都满足
$$
       \boxed{\qquad
          c e^{-and}\ \le H_n(1)\ \le M_n(1)
                                         \le C e^{-and}.
          \qquad}                                                 \tag{1}
$$
对 $0\le F\le1$，只读各去 $k$ 层以后的中间 $m=n-2k\ge1$ 层。任给 $A>0$，
$$
 \boxed{\quad
       e^{and}M_n(F)
           \le C_A\left(e^{amd}\|T_{\chi,m}(F)\|+e^{-Ak}\right).
       \quad}                                                     \tag{2}
$$
故对本荷谱隙 $\eta>0$ 有
$$
      \boxed{\qquad
        c\,\nu_\chi^A(F)-C e^{-a\eta k}
              \le e^{and}H_n(F)
              \le C\,\nu_\chi^A(F)+C e^{-a\eta k}.
             \qquad}                                              \tag{3}
$$
当 $k$ 固定较小时加法误差可吸收平凡界。对[根积压强](rootrate.md#压强)，(1) 消除了单位读数的次指数不确定性，(3) 允许同时保留任意多档完整记录。

## 一步去尾

存在固定 $l\ge1$，使对任意 $\epsilon>0$、$n>2l$，及只读中间 $n-2l$ 层的 $0\le F\le1$，
$$
     H_n(F)\le C_\epsilon\|T_{\chi,n-2l}(F)\|
                          +\epsilon M_{n-2l}(F).
                                                                    \tag{4}
$$
以下先在原圆环里面取一只正则方环。内外方框的边长分别在 $(3\rho^n,4\rho^n)$ 和 $(1/2,3/4)$ 内。$l$ 充分大使得保留的圆环从 $s=\rho^{n-l}$ 到 $S=\rho^l$，在这方环内满足以下全部余量。

* 它可作[两孔夹逼](rootphase.md#夹在两个转移之间)的中间读数区。
* [条件行的局部坏事件](endshield.md#结论)全在[端部原角估计](endwall.md#端部的估计)的允许小盒内。内端取 $s/B\ge2r$，外端取 $S<R/8$，其中 $r,R$ 为方框边长。

在保留的读数上，原圆环的根积测度由方环的根积测度上盖，按[投影单调性](rootrate.md#上盖)即可。下面记方环根积为 $H_\square$。

在原格上按[本端有限编号](rootphase.md#选择一枚本端的有限编号)取 $I$，按[局部坏事件 (2)](endshield.md#结论)取参考。记 $u_i(z)=p_N(I=i\mid z)$，$e_i$ 为该页的误差，各编号的条件亲和为 $A_i$。在两份条件样本的局部投影测度 $Q'$ 中，给定 $z$ 后编号 $(i,j)$ 的未归一质量精确为
$$
                \sqrt{u_i(z)u_j(z)}\,A_i A_j
          \ \ge\ c_K^2\sqrt{u_i(z)u_j(z)}
                              (1-2e_i(z)-2e_j(z)).
                                                                    \tag{5}
$$
这是因为每一份条件样本在分支 $i$ 的投影积分为
$\int_{\{I=i\}}\sqrt{P_z\,m_Xm_Y}=\sqrt{u_i(z)} A_i$。$P_z$ 是给定原格余面后的真两孔联合律。

将 (5) 限在差为 $\chi$ 的编号对，乘本侧的 $F$，再取原格极限。得
$$
 \begin{aligned}
 H_\square(F)
 &\le c_K^{-2}\,\langle T_E\Omega,F Q_\chi T_D\Omega\rangle\\
 &\quad+
       2\sum_\alpha\left(
          H_{\square,\chi}^{\rm lift}(E_\alpha F)
                +H_{\square,-\chi}^{\rm lift}(E_\alpha F^\chi)
                       \right).
 \end{aligned}                                                      \tag{6}
$$
其中 $F^\chi(c,t')=F(c,t'+\chi)$，$T_D,T_E$ 为参考投影的单次物理压缩，$Q_\chi$ 为物理荷投影。特别第二行的常数不含 $c_K^{-1}$。

说明 (6) 的极限。给 $c$ 后，本侧相位由编号 $i$ 确定，哪两个编号相差 $\chi$ 是 $c$ 的有限可测表，未用的格一律不选。可将差表和 $F$ 在各编号的值同时用原格 $z$ 的有界强代表逼近，有限差表可始终取部分置换，实际零质量编号的函数值任取。对未改权的两样本，所得读数收敛到相位差和本侧测试，证法见[根积转到局部投影](rootphase.md#根积转到局部投影)。特别实际差表无需由给定单个原格样本的严格物理荷提供。$Q'$ 相对于两样本真律的二阶密度范数至多一，因此这个替换在 (5) 左侧仍成立，该项由[局部投影的 Fourier 公式 (4)](rootphase.md#根积转到局部投影)给出。对右边不含 $e$ 的部分直接取条件质量极限即可。

$e_i$ 项等于在第一份真实样本上插入各 $\mathbf1_{E_\alpha}$，再在 $I=i$ 时乘上
$\sqrt{u_j(z)/u_i(z)}$、差表及本侧测试。$u_i(z)$ 小于 $\delta$ 的项先略去，积分至多为固定倍数的 $\sqrt\delta$，因 $e_i$ 不超过固定的事件数。余下系数按条件质量的强收敛及有界连续截幅传递，得到第一份延长。对 $e_j$ 同理，用另一侧读法，正是 $F^\chi$。这证明 (6)。

第一行用物理盘模两端收缩，上盖为 $c_K^{-2}\|T_{\chi,n-2l}(F)\|$。第二行用[端部事件的 (1)](endwall.md#端部的估计)及 $p(E_\alpha)\le C/\log K$，至多为
$$
                      C(\log K)^{-1/4} M_{n-2l}(F).
$$
相反荷的项在交换两测度并平移整张表后使用同一 $M$，因为它允许四个端点中的任一个变化。取 $K$ 足够大得 (4)。

## 闭合与中间段

取 $b=l+1$。对任意 $\delta>0$，若 $F$ 两端至少各留 $b$ 层，先按[自然锥递推 (1)](naturalend.md#更换一个端点)取误差 $\delta/2$，再对其中的 $H_{n-2}$ 用 (4)，在固定第一步主项常数后才选择 $\epsilon$。另有 $M_{n-2}(F)\le M_{n-2b}(F)$，把两表都投到短表后，任一变化端点只再加空白热步，仍是自然锥单位球内的一根向量。因此
$$
        M_n(F)\le C_\delta\|T_{\chi,n-2b}(F)\|
                                   +\delta M_{n-2b}(F).
                                                                    \tag{7}
$$
对 $F=1$，取 $\delta e^{2abd}\le1/2$，使用
$\|T_{\chi,j}(1)\|=e^{-ajd}$ 迭代，即得 (1) 上盖。下盖用[两孔 Cauchy (2)](rootphase.md#夹在两个转移之间)及稍大的方环，取有非零底投影的同一对制备；所有层数包括小 $n$ 都可将内外余量取固定足够大倍数。

对一般 $F$，若 $j\ge m$ 且是原来向两侧等量加空白的表，
$$
             \|T_{\chi,j}(F)\|
                   \le e^{-a(j-m)d}\|T_{\chi,m}(F)\|.
$$
故 (7) 乘 $e^{and}$，每一步主项均可用 $C_\delta e^{2abd}e^{amd}\|T_{\chi,m}(F)\|$ 上盖。取 $\delta e^{2abd}\le \tfrac12 e^{-Ab}$，迭代 $\lfloor k/b\rfloor$ 步，对终项用 (1)，得 (2)。

为证 (3) 上界，在 (2) 只先去掉 $j=\lfloor k/2\rfloor$ 层，取 $A\ge 2a\eta$。归一转移仍有两边各 $k-j$ 层空白。以 $P$ 表正底投影，$U=e^{amd}T_{\chi,m}(F)$，则按[整荷收缩及其底态二阶界 (1)](../oddgain/contraction.md#结论)，
$$
 \begin{gathered}
           \|U\|\le1,\quad \|PUP\|=\nu_\chi^A(F),\\
           \max(\|PU\|,\|UP\|)\le\sqrt{\nu_\chi^A(F)} .
 \end{gathered}
$$
两个归一空白步各与 $P$ 相差至多 $e^{-a\eta(k-j)}$，故两步夹住 $U$ 的范数至多
$2\nu_\chi^A(F)+2e^{-2a\eta(k-j)}$。得到上界。对下界再用稍大方环的[两孔 Cauchy](rootphase.md#反向的两孔-cauchy)，两端同取一枚有非零底投影的盘模制备，归一后换成其底投影只付 $C e^{-a\eta k}$，得到 (3) 下界。

同一上下盖允许把圆环改为夹在两个只差固定档数的圆环之间的正则方环。只须按根积投影单调性各作一次，要求中间待测段仍有对应的端点余量。特别对总质量，若方环边长比为 $r/R$，则
$$
                     H_\square(1)\asymp (r/R)^{d_\chi}.
$$
