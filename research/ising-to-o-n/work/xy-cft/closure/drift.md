# 正反真空坐标在同层扣去近处伙伴后的二阶漂移

**原格推导，待复核。** 本页 C120 取 [C115 的同层系数](shell.md#换算)、[C116 的激发界](sample.md)、[C118 的递推](nested.md#所得的有限递推) 和 [C119 的读数](readout.md#结论)。沿用 $a=d^{\gamma+o(1)}$ 和 $v_*$ 为绝对活动在三次非磁层的模和极限单位标签。实际速度仍记 $v(t)$，$w=|v(t)|+\sigma(t)$，其中 $\sigma(t)$ 只是速度包络的两端指数尾。$M=M(t)$ 是全部实对称三次层的实际定标矩阵。$P_{\rm bot}$ 投到**全部**非磁三次正底轨道的单位和，$P_{\rm x}$ 还包括三次激发。

## 结论

保留 [两向坐标 (1)](../extended/ray.md#两个实际坐标) 的任何一份符合 Ga7、C114 和所用精度的网格。每个固定实 $l$ 和每条非磁三次正底轨道 $O$ 有
$$
 \boxed{\begin{aligned}
        P_{\rm bot}v(t)
            &=-P_{\rm bot}M e(t)
                -2\pi a^2 P_{\rm bot}\mathcal C(v_*,v_*)
                         +o(a^2+w),\\
   \frac{r^\pm_O(t+l)-r^\pm_O(t)}{c_{\pm,O}}
            &=-l\big\langle e_O,\,
                  M e(t)+2\pi a^2\mathcal C(v_*,v_*)\big\rangle
                         +o_l(a^2+w).
 \end{aligned}}                                                       \tag{1}
$$
$c_{\pm,O}>0$ 就是 [E89 (1)](../extended/slope.md#结论) 的同一份固定几何的插入导数。首行中 $M$ 亦可取 [实对称的 $D_*$](../extended/codazzi.md#结论)。注意 $e(t)$ 用 [C115](shell.md) 的 $\lambda_3(X-Y)$ 的非磁投影，$e(t)/a\to v_*$。尚未把这里的 $M$ 换成对角矩阵，也没有将 $e(t)$ 仅凭一次等价换成归一后的 $r^\pm$。特别 (1) 中的负号对应由带权端向实际端恢复时对两枚指示作容斥。若能把所需的异荷块改为 $-4\pi$ 乘一次融合，则相应的二次项还要加回这一整项。

## 真实坐标在固定时间差下的导数

先记
$$
       r^\pm_O(t+l)-r^\pm_O(t)
                  = l c_{\pm,O}\langle e_O,v(t)\rangle+o_l(w).
                                                                    \tag{2}
$$
说明为何 [全纯读取 (1)](../extended/scalar.md#结论) 的 $O(w)$ 值误差不会影响本式。工作在该文 (3) 的加权序列压缩上，使用真实偏移的系数，末端长度先取共同的 $N$，两份原末端及其余截断仅付两端指数尾。可在 $2^i$、$4^i$ 两种权上同时有严格压缩。$d_i(t)$ 表该文的衰减解，和实际小参数 $d$ 分开。基点真空到本轨道的全部源系数 $b_*,h_i$ 为零，因此 $\sup_i4^i|d_i(t)|\to0$，按其 (2)、(5) 的共同尾及固定项收敛即可。

在相差 $l$ 的两处，任一固定长度的真实源系数之差等于 $l$ 乘基点的插入导数作用于 $v(t)$，加 $o_l(w)$。确实每一固定偏移的实际表都趋于同一基点，按 [原表的一次变化 (1)](../extended/series.md#结论)，在这一段上速度为 $v(t)+o_l(w)$，各处的导数均为 $\mathcal U(Z_Q)v(t)+o_l(w)$。固定有限开口作普通乘积及逆矩阵微分，正是 [同一有限图变分](../extended/slope.md#对任意固定长度先取一次变分)。而长度为 $i$ 的 $h_i$ 之差有 $C_l16^{-i}e^{\epsilon i}w$ 及指数尾的上盖；$K_{ij}$ 之差有 $C_l16^{-(i-j)}e^{\epsilon i}w$ 及指数尾的上盖。这里用[保留长标记的时间比较](../extended/scalar.md#非中性项与实际值)，$\epsilon$ 预取充分小。把两次递推相减，$K_{ij}$ 变化乘原解的部分在 $2^i$ 权至多 $C_l w\sup_i4^i|d_i(t)|=o_l(w)$，包括相邻因子的逆矩阵差。源的归一差在 $2^i$ 权按几何尾逼近。故相减后解的第零项正取对应基点导数，误差 $o_l(w)$。可先沿 $v(t)/w$ 的任一收敛子列应用这一论证。两端的指数尾可按共同较小的 $\nu$ 取到 $o(w)$。最后用 E89 的完整三次层导数得 (2)。不对实际长度的取整求导。

## 将能量三和两枚的乘积分开

在固定实时间 $t$ 读取 [C118](nested.md) 的有限矩阵，略去下标 $t$，记
$$
       A=\bigoplus_{h\le D} A_h,\quad
       A_h=K^{3-h}T_h(t,b),\qquad
       B=\bigoplus_{\Delta<h\le D}B_h,\quad
       D_2=T_3(t,b)^{\otimes2}.
$$
$B_h=K^{\Delta-h} T_h(t,b)T_\Delta(t,b)^{-1}$，$B$ 只保留首磁层以上。再记 $N=N_t$，$U,V$ 为 C118 (7) 的 $D_{1,t},D_{2,t}$ 在输出层 $\Delta$ 以上的行。$N_3$ 只取实对称三次层。所测各列 $z_s$ 依有限群不变，壳源按同一约定取对称部分。置
$$
         \mathcal A(z,p,g)=
            (Az+Ng,\ Bp+Uz+Vg,\ D_2g).
$$
$A,B,D_2,N,U$ 有统一界，$\|V\|\le d^{-\kappa/10}$，最后这个略大的上盖只在三角矩阵的一项出现。以 $u_i=(z_{s_i},p^>_{s_i},g_{s_i})$。对任意固定整数 $n\ge0$，有
$$
                u_{i+n}=\mathcal A^n u_i+O_n(d^{2\gamma+c'})
                                 \qquad(0\le i<J),                  \tag{3}
$$
其中 $c'>0$ 可小于 C119 的 $c$。这里 $i+n\ge J$ 仍按同一原层的时间公式定义。由 C118 的 (2)、(7)，$O_*$ 只加在前两个分量，故迭代时不乘 $\|V\|$。将固定步内的各个递推系数改在共同 $t$ 读取，差最多 $C_F (1+J)d^{\gamma+\eta/3}$，只须逐步比较相邻时刻。乘 $|z_{s_i}|+|p^>_{s_i}|\le C d^{\gamma-20\alpha}$ 误差够小，$g$ 的递推若有误差再乘 $\|V\|$，仍因 $|g_{s_i}|\le C d^{2\gamma-\kappa/5}$ 有充分余量。$i$ 可在组内长到 $J$，但 (3) 的迭代次数只有固定 $n$。

记 $L_i,M_i,H$ 为 [C119 (1)](readout.md#结论) 在 $t$ 的行。上述同一误差计算允许将 $t+nb$ 的这些行全换成在 $t$ 的行。因而采样序列 $r_n=r_O^+(t+nb)$ 满足
$$
      r_n=\sum_{i<J}(L_i,M_i,0)\mathcal A^n u_i
                           +H D_2^n g_t+o_n(a^2).                  \tag{4}
$$
这里及下文在固定有限个 $n$ 上取样。如同 [C116](sample.md#有限维分开各个频率)，令 $\mathcal P$ 是包住一附近谱的投影。它是 $\mathcal A$ 的有界系数多项式。即使 $\|V\|$ 增长也如此，因特征多项式只看三个对角块，固定圆上的系数上盖用伴随矩阵的**多项式表达**，由 Cayley–Hamilton 可取为 $\sum_{k=0}^{m-1}p_k(z)\mathcal A^k$，$p_k$ 仅用特征多项式的系数。故 $\mathcal P=P(\mathcal A)$，$\deg P<m$，$P$ 的系数有界，$m$ 为固定总维数。$P(D_2)=1$ 且 $P(1)=1+o(1)$，因为 $D_2\to1$。

投影不改变 $(z_3,g)$。在其像上有
$$
          z_{h\ne3}=J_h g,\qquad p=J_*z_3+J_{**}g.
$$
确实相应矩阵满足
$$
 \begin{aligned}
         J_h D_2-A_h J_h&=N_h,\\
               J_* A_3-B J_*&=U_3,\\
          J_{**}D_2-BJ_{**}&=\sum_{h\ne3}U_h J_h+V-J_*N_3 .
 \end{aligned}
$$
各式由固定谱隙有唯一解，前两式解范数有界，最后一式至多 $C d^{-\kappa/10}$。这也由代入验证了像空间及其维数。$B$ 在基点的所有块严格小于一。另有
$$
              \|P_{\rm x} J_* P_{{\rm m},3}\|
                                \le C d^{\gamma-4\sigma}.
                                                                    \tag{5}
$$
因为 $A_3,B$ 的跨磁块由[整带实际分块](../activation/block.md#对真实列和换算的结论)给出，$U_3$ 的相应块来自 $\lambda_{s+b}$ 读一枚磁首层与一枚三次磁点的固定分离积分。按 [C119 对 $\mathcal F_s$ 的估计](readout.md#首磁层及其它磁块) 有同一上盖；在 Sylvester 方程中取该块，解的逆仍有共同界。

## 归一行在基点的极限

令
$$
                  D_i^*=L_i|_3+M_i J_* .
$$
由 (2) 所用的 [C119 行上盖](readout.md#结论) 和 (5)，
$$
      \|D_i^*\|\le C K^{-5i},\qquad
               \|D_i^*P_{{\rm m},3}\|\le C d^{\gamma/2} .           \tag{6}
$$
在所有非磁三次标签上，有
$$
        \boxed{\qquad
           \lim\sum_{i<J}D_i^*P_{\rm x}
                              =c_{+,O}\,e_O^{\mathsf T}P_{\rm x}.
                      \qquad}                                      \tag{7}
$$
详证这份归一。先固定 $i$，只看 $z_3=u$、$g=0$ 的物理线性图。各个真实链可以先截到固定长度，由 [C117](cost.md#长行与普通高带) 的普通链几何界和正向行的 [共同末端截断 (5)](../extended/ray.md#一维主项的两向乘积) 再放长。全体有限图在极限只含 $u$ 一枚标号和磁点，外行只配本荷，故轨道以外全为零。位于本轨道的对称输入只须考察 $u=e_O$。

在这一输入上，[C119 (3)](readout.md#先把第一点归环) 分到 $\chi$ 外的部分直接给体积积分。其余一枚磁腿处的贡献分成低层 $J_* u$ 和 [C118 (8)](nested.md#所得的有限递推) 的 $\mathcal V u$。基点上 $A_3=1$，所以 $J_* u=\sum_{j\ge1}B^{j-1}U_3u$。对其中每个 $j$，它恰为 C118 (8) 展开中第 $j$ 项在 $Q^\lambda$ 扣除以前的低层投影，即 $K^{\Delta j}\mathcal F_{s-jb}u$ 的低层投影。因为两枚点的总荷非磁，$\Delta$ 以下和 $\Delta$ 本身的分量全为零。加回 $\mathcal V$ 中的高带部分便准确还原每一壳。换至磁腿所在单位，磁点倍率消去 $K^{\Delta j}$，三次点倍率由体积消去，留下权
$$
                  \chi(K^{j-1}z)-\chi(K^j z).
$$
求和为 $\chi(z)$。在原点附近这份积分绝对收敛，由 [Ga11 的磁碰撞估计](../gas/probe.md#每次只缩一张小壁) 或本荷的融合幂 $|z|^{-\Delta}$ 即得。这样在每只小球都已还原完整位置积分。

于是 $D_i^* e_O$ 的基点极限为 [Ga11 (1)](../gas/probe.md#结论) 的 $P_1$ 在首壁单位的第 $i$ 段上的积分。确实该段在 $R_i$ 单位，换到首壁时三次点多乘 $K^{3i}$，体积反换恰好相消，且外行除以同一分母。在每个固定 $i$，最外的 $\varphi$ 已等于一。用 (6) 及 [Ga12 (2)](../gas/derivative.md#结论) 得 (7)。这一步固定了两次读法中出现的同一常数，不能把一份积分仅按有界正数代入。

## 最后只差一格

记 $\mathsf E$ 为采样指标向前一格。对 (4) 在 $n=0$ 用 $(\mathsf E-1)P(\mathsf E)$。左端由 (2) 和 $P(1)=1+o(1)$ 成为
$$
                    b c_{+,O}\langle e_O,v(t)\rangle+o(w).
$$
右侧用投影的图表示，成为
$$
    \sum_{i<J}D_i^*\big((A_3-1)z_{s_i,3}+N_3 g_{s_i}\big)
                                      +o(\mathcal D).               \tag{8}
$$
$\mathcal D$ 定义见下。先说明丢掉的所有 $g$ 差。由 [C115 (2)](shell.md#单枚的整份系数)，$x_3(s_i)$ 精确按 $T_3(t,ib)$ 换算。其一步差为
$$
       O\!\left(K^{\epsilon i}
                    (|M x_3(t)|+C(1+i)d^{\gamma+\eta} a)\right)
$$
任意小固定 $\epsilon>0$，用 $[M,T_3(t,ib)]$ 的逐步望远镜。每个因子与 $e^{-b M}$ 的差至多 $C(1+i)d^{\gamma+\eta}$，$M$ 有界，几何增益可再放宽 $\epsilon$。置
$$
             m_0=P_{\rm x}M e(t),\qquad
             \mathcal D=a^2+w+|m_0|.
$$
由 [C115 (2)、(4)](shell.md#成对的壳) 及磁、非磁交叉上盖，
$$
                    |M x_3(t)|\le |m_0|+C d^{2\gamma-12\alpha}.
$$
所以 $(D_2-1)g_{s_i}$ 至多 $C K^{3\epsilon i}a(|m_0|+d^{2\gamma-13\alpha})$。投影图上读 $g$ 的行至多 $C d^{-\kappa/10}$，包括 $H$。对 $i$ 求和，即使另付 $C J K^{3\epsilon J}$ 也只给 $o(\mathcal D)$。这就说明 (8) 的误差。

对 $z_{s_i,3}$ 的磁部分，读 $(A_3-1)$ 以后，按 (6) 及跨磁块上盖有总费用
$$
                  C J d^{2\gamma-10\alpha}
                          (d^{\gamma/2}+d^{\gamma-\sigma})=o(a^2).
$$
对非磁部分写 $e_i=P_{\rm x}z_{s_i,3}$。$(A_3-1)$ 的磁输出也同样可舍，因 $|e_i|\le C K^{\epsilon i}a+C d^{2\gamma-10\alpha}$。令 $M_{\rm x}=P_{\rm x}M P_{\rm x}$。有
$$
 \begin{aligned}
    e_{i+1}&=e^{-b M_{\rm x}} e_i+O\big(K^{2\epsilon i}a^2\big),\\
    \big|M_{\rm x} e_i\big|&\le C(1+i)K^{3\epsilon i}\mathcal D,\qquad
       M_{\rm x}e_i=m_0+o_i(\mathcal D)\quad(i\text{ 固定}).
 \end{aligned}                                                       \tag{9}
$$
第一式直接用 [C118 (2)](nested.md#不碰磁点的一对)，$N_{s_i}$ 有界，$|g_{s_i}|\le C K^{2\epsilon i}a^2$。$A_3(s_i)$ 的非磁块与 $e^{-bM_{\rm x}}$ 的差仅有 $C(1+i)d^{\gamma+\eta}$ 加两枚跨块因子，乘 $e_i$ 足够。第二行由固定矩阵递推并用 $\|M\|=o(1)$ 即得。取 $\epsilon$ 充分小，(6) 吸收所有这些因子。于是
$$
  \sum_{i<J} D_i^*(A_3-1)z_{s_i,3}
                  =-b\left(\sum_{i<J}D_i^*\right)m_0+o(\mathcal D).
$$
这里对二次及更高矩阵幂按 $C\|M_{\rm x}\||M_{\rm x}e_i|$ 估计。对 $N_3g_{s_i}$ 项，(3) 及 $T_3(t,ib)\to1$ 给每个固定 $i$ 的极限，几何上盖允许求和。结合 (7) 得
$$
     c_{+,O}\langle e_O,v(t)\rangle
          =-c_{+,O}
             \left\langle e_O,m_0+2\pi a^2\mathcal C(v_*,v_*)\right\rangle
                           +o(\mathcal D).
$$
有限多轨道同时取，$c_{+,O}>0$。几何可各自选，$e(t)$ 的 $\theta$ 统一取得充分小，或由 [C116](sample.md) 只改 $m_0$ 一个 $o(a^2)$。从而 $|P_{\rm bot}m_0|\le C(w+a^2)+o(\mathcal D)$，再用 C116 (1) 消去激发，得到 $|m_0|\le C(w+a^2)$。故 $\mathcal D=O(w+a^2)$，证得 (1) 的首行。第二行再次使用 (2)，反向不必另对整张未知真壁做变换。
