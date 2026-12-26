# 在大荷表之间搬动低总长度的整数弦

**研究推导，待复核。** 为[宏观碰撞后的点荷律](collision.md)比较两张表。允许搬动的整数荷很大，只控制搬动距离乘荷量之和。沿用[面积阶确定背景](../step/field.md#数据)的格距、荷量与方向，$G$ 是无限格正 Laplace Green 核。

## 数据与比较

记 $N,L\to\infty$，$\epsilon=d5^{-N}$，先在每个 $N,L$ 送物理体积。$q^\circ,q$ 为两份中性整数表，各有固定有界个点，荷模至多 $C L^2$，都支在边长 $C L$ 的物理盒内。设 $q-q^\circ$ 可写成有界个整数反荷对之和。每对的荷模为 $m_j\ge1$，位置间的格步曼哈顿距离为 $d_j\ge1$，允许各对相交，
$$
          \varepsilon_*=\frac{\epsilon}{L^3}\sum_j m_j d_j
                            \longrightarrow0 .
                                                                    \tag{1}
$$
路径在每坐标上只需一段，选在大盒内部，距边壁有固定宏观余量。中间点亦可列入三个表的共同位置名单。取 $a=d5^{-h}$，$g=e\sqrt a$，$s=a/\epsilon$。下文先固定充分大的 $h$ 再送 $N,L$。

写 $U(q)=2\pi\ast^{-1}(-D Gq)$ 为实际弧度的无限格 Coulomb 面。设 $F^\circ$ 是 $q^\circ$ 满足[场界 (1)](../step/field.md#数据)的紧支确定背景，且 $\|F^\circ-U(q^\circ)\|_2^2\le C\epsilon L^3$。可用[在点附近纯单荷的背景](../determinant/local.md#可用的紧支背景)，或取空表及零背景。$\mathcal D(q)$ 记[零质量复标量的完整格点行列式差](../lattice/determinant.md#结论)，$d_{>h}(F)$ 为[各层确定软钉行列式差](../determinant/local.md#结论)的和。给定共同五进网格原点，定义
$$
      \mathcal B_h(q,F)=
         \frac{\|F\|_2^2-\|U(q)\|_2^2}{2g_N^2}
                                    +d_{>h}(F)-\mathcal D(q).
$$
则 $q$ 有同一大盒内、满足相同场界的确定背景 $F$，使
$$
 \begin{aligned}
        L^{-3}|\mathcal B_h(q,F)-\mathcal B_h(q^\circ,F^\circ)|
                  &\le C\sqrt a+o_{N,L;h}(1),\\
        L^{-3}|\widehat D_h^{A}-\widehat D_h^{A^\circ}|
                  &=o_{N,L;h}(1),\\
        L^{-3}|(\lambda_N,(F-F^\circ)/g_N)|&=o_{N,L;h}(1).
 \end{aligned}                                                     \tag{2}
$$
第二行是[同一真空表下的终点作用差 (7)](../step/field.md#实际采用的行)，窗口 $|X_h|+|Z_h|\le C_0\ell_h^6$。第三行允许 $\|\lambda_N\|_\infty\le C_0\epsilon^{3/2}$。常数统一于网格原点。对于棋盘反射出的整环面，按胞数再除一次，以上各式仍成立，这时 $d_{>h}$ 取实际整环面行列式，$U$ 的能量和 $\mathcal D$ 逐个用无限格单胞原值。

## 承载搬动的窄管

设 $\gamma$ 是按 $m_j$ 重数沿各条坐标路径的整数流，散度为 $q-q^\circ$。用[无限格弦势](../convex/pole.md#紧支的确定场) $A_C$，有
$$
      DA_C+2\pi\ast^{-1}\gamma=U(q-q^\circ)=U_\Delta .
$$
取 $\delta=\max(\varepsilon_*^{1/8},L^{-1/2})$。用各路径在物理距离 $\delta L$ 内为一、距离 $2\delta L$ 外为零的光滑切口，组合为覆盖全体路径的切口 $\chi$。可将线段端点盒的固定比例扩大后卷积，或对所有补切口取积。格差分至二阶受 $C_j(\epsilon/(\delta L))^j$ 控制。令
$$
 A_\Delta=\chi A_C,\qquad F_\Delta=DA_\Delta+2\pi\ast^{-1}\gamma,
      \qquad F=F^\circ+F_\Delta,\quad A=A^\circ+A_\Delta.
$$
在过渡带，至各条路径距离至少 $c\delta L$。由一阶格 Green 差分及再作零至二次差分的[逆平方尾](../determinant/compact.md#确定场和两种长度)，$A_C$ 及其一、二阶格差分至多
$$
       C L\epsilon\,\varepsilon_*/\delta^2,\qquad
       C\epsilon^2\varepsilon_*/\delta^3,\qquad
       C\epsilon^3\varepsilon_*/(L\delta^4) .
$$
故截断后仍有这些界，且
$$
 \begin{aligned}
 \|D^*F_\Delta\|_\infty
         &\le C\epsilon^3\varepsilon_*/(L\delta^4)
                                             =o(\epsilon^3/L),\\
 \|F_\Delta-U_\Delta\|_2^2
         &\le C\epsilon L^3\varepsilon_*^2/\delta^6
                                              =o(\epsilon L^3).
 \end{aligned}                                                     \tag{3}
$$
第二式在大盒内直接用过渡带及管外的一阶差分界，管内为零。大盒再扩大固定倍以外，按距路径的三次反比平方求和即可。第一式在管内使用 $D^*U_\Delta=0$。因此加到 $F^\circ$ 后保留所需场界。若有虚设位置用作路径端，可在有限名单中给零荷，所有逐点计数只读名单大小。在管内合并后的奇点还直接是实际各荷的 Coulomb 面加有界场。

差 $F-U(q)$ 是平方可和闭面，与 $U(q)$ 正交。由 (3) 和给定背景的界，$\mathcal B_h$ 中的平方项在两张表间相差 $o(L^3)$，无须用 $\|U(q)\|_2$ 的小量。管内最细站数至多 $C\delta^2(L/\epsilon)^3$。在任意 $m$ 枚面上，$(1+\text{格距离})^{-2}$ 的和至多 $C m^{1/3}$。故
$$
            \|F_\Delta\|_1\le C\delta^{2/3} L^3/\epsilon .
$$
这就给 (2) 第三行。


## 全部长度和短回路的差

取 $p=6/(6+s^{-2})$，$w_s(l)=(1+(1-p)l)p^l$。对联络 $B$ 用 $B_l(B)$ 表[长度 $l$ 的回返相位损失根点和](../determinant/point.md#比较每长度的损失)，取 $U(q)$ 作参数时指任一有此面相位的联络。取两张表各自的弦作势，$F-U(q)$ 为两实势之差的外差分。该差平方可和，故[面积估计](../gauge/coulomb.md#闭游走的充分条件)给其单独损失至多 $C\sqrt l\,\epsilon L^3$。$B_l(U(q))\le C L^3$ 由[单荷界](../determinant/bridge.md#单荷回路)及复相位相乘的三角不等式。因而
$$
    \left|\sum_l\frac{w_s(l)}l[B_l(A)-B_l(U(q))]\right|
          \le C L^3(\sqrt a+a).                                   \tag{4}
$$
这里用 $1-\cos\phi=|1-e^{i\phi}|^2/2$，每个长度交叉项至多 $C L^3(\epsilon\sqrt l)^{1/2}$，再用 $w_s(l)\le C e^{-cl/s^2}$。对 $F^\circ$ 亦然。

剩余长度的差只需 (1)。对格距 $d$、荷为 $\pm m$ 的一对，有
$$
       B_l(U_{\rm pair})
                  \le C\min\{m^{3/2},\,m d/\sqrt l\}.              \tag{5}
$$
第一项如上。为见第二项，$l\le d^2/m$ 时已足。其余沿[长时回路的碰球估计](../determinant/field.md#两端的时间界)，在格半径 $R\ge C_0d$ 以内的补切口将弦势截到零。碰到 $2R$ 球的根点质量至多 $C(R^3/l^{3/2}+R/\sqrt l)$。外势的两种界给损失至多
$$
           C (m d)^2\min(\sqrt l/R^3,\ 1/(R\sqrt l)).
$$
取 $d^2/m\le l\le(md)^2$ 时 $R=C_0(md l)^{1/3}$，$l\ge(md)^2$ 时 $R=C_0md$，即得 (5)。此式允许距离大而荷小，不要求将全部端点放入同一小球内。

逐对用 (5)，对有界个相位差取二阶范数三角不等式。由 $1-w_s(l)\in[0,C\min(1,l/s^2)]$，
$$
   \sum_l\frac{1-w_s(l)}l B_l(U_\Delta)
            \le C s^{-1}\sum_j m_j d_j
            = C L^3\varepsilon_*/a .
$$
$U(q^\circ)$ 可分解成有界个间隔 $O(L/\epsilon)$、荷 $O(L^2)$ 的反荷对，同一上界以常数代替 $\varepsilon_*$。再在所有这些长度一起取二阶范数，得
$$
 \left|\sum_l\frac{1-w_s(l)}l
            [B_l(U(q))-B_l(U(q^\circ))]\right|
                 \le C L^3(\sqrt{\varepsilon_*}+\varepsilon_*)/a .
                                                                    \tag{6}
$$
在每个固定 $h$，右端为 $o(L^3)$。即使各荷单独的格点对数常数远大于 $L^3$，这里也只控制两份尾的差。

## 软钉余量与实际终点行

按[行列式的局部修正 (8)](../determinant/pin.md#软钉修正的局部极限)，$d_{>h}(F)$ 减去 $\sum_l w_s(l)B_l(A)/l$ 正是一份 $s$ 块修正之和。两背景使用相同的[局部选相位](../determinant/local.md#局部选相位)或其[强磁树版](../determinant/pin.md#允许较强磁场的树规范)。携带标签只在实际变化的位置标记。资料在管外相同，块相位在距管超过 $Ca$ 处可取完全一致。每份块修正绝对值有统一上界，若距管为 $r$ 个 $s$ 块，差至多 $C e^{-cr}$。确实所引页 (9) 允许截到中心半径 $r/2$ 的 Dirichlet 盒，盒内两份矩阵经对角相位共轭相同，比较迹时第一项用单块秩一，第二项用两份块列的 Hilbert–Schmidt 范数。这里的截断只用任意磁场下的块隙。按管扩大层数求和，总代价至多
$$
           C(1+L/a)(1+\delta L/a)^2=o_{N,L;h}(L^3).
$$
联合 (3)、(4)、(6) 即为 (2) 第一行。对整环面复制，按[任意紧支表的局部对角比较](../determinant/local.md#整环面的多胞版本)，每胞另付 $C(L/a)^3e^{-cL/a}$。该步只需每胞支撑与外壁的共用空隙，见[压缩表中的应用](../determinant/compact.md#短回路已经包含全部主项)。

最后处理[终点行](../step/field.md#实际采用的行)。非线性项只在距管 $O(\ell_h)$ 个粗格步以内的行可能有直接变化，单行绝对值 $O_h(1)$。正常行只读局部实势及相位，固定同一选择规则即可。在内核行，若核用全域逆，则另有到管的指数尾，直接用[局部逆的截断交换子](../convex/magnetic.md#远离核心时的局部核)。这些项按上一段同样求和为 $o_{N,L;h}(L^3)$。所需粗站相位可在管外固定相同，或按[确定角的站变换不变性](../step/terminal.md#仅用球内数据的权重)同步旋转标量。后者在积分时只是固定的参考体积平移。

对于线性项，按[有限支面系数](../step/field.md#有界面系数)在同一大盒中作同一线性构造。由 (3)，面系数之差上确界至多 $C(a^2/g)\varepsilon_*/\delta^4$。按整环面版本用[逐胞的面系数 (2)](../step/period.md#线性项和一步中心)，同样用 $D^*F_\Delta$ 的强化界。乘全胞站数和面窗上界，除 $L^3$ 后对固定 $h$ 仍趋零。这证明 (2) 第二行，所有误差在单胞大小和固定余量给定时对复制数、反射和五进网格原点一致。
