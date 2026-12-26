# 压缩中性大荷表的绝对配分

**研究推导，待复核。** 使用[带权正历史](../failure/lower.md)、[整环面真实积分](../failure/upper.md)及[任意正方偶周期](../failure/odd.md)的比较。针对总荷为零且直径小于 $L$ 的表，把整份确定背景支撑压到比 $a_h L$ 还小。停止层上只剩少量站，不必求每个点的球内自由能。格点单极的 Maxwell 能保留全部交叉项。

## 结论

取原齐次 GG 的固定参数和有界实物理质量平方增量，$\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，$c_N=g_N^2/(4\pi^2)$。每层先取任一无偏正方偶周期热力学聚点。$G$ 为无限格单位格步 Green 核，$z_N(q)$ 为裸配分比，令
$$
       H_N(q)=\exp\!\left(\frac{(q,Gq)}{2c_N}\right)z_N(q).
$$
令 $\mathcal D(q)$ 为[无限格无质量行列式](../lattice/determinant.md#结论)，使用该表的精确格 Coulomb 面。$q$ 含固定有界个数的点，整数荷模至多 $C_0 L^2$，逐表中性。允许合并、抵消，直径用物理距离。对充分小的 $\delta>0$，
$$
 \boxed{\qquad
   \limsup_{N,L\to\infty}\
    \sup_{\operatorname{diam}q\le\delta L}
        L^{-3}\left|\log H_N(q)+\mathcal D(q)\right|
                    \le C\delta^{1/60}.
       \qquad}                                                     \tag{1}
$$
常数与格距、$L,\delta$ 及点表无关。$N,L$ 相对速度任意，特别允许每个 $L$ 先去格距。因而当直径为 $o(L)$ 时误差为 $o(L^3)$，即使物理直径趋于无穷。对短点表，这一误差尺度区别于[极紧簇的常数界](../lattice/cluster.md#结论)。

## 确定场和两种长度

取整数高度 $h$ 使 $a=d5^{-h}$ 满足
$$
      \delta^{1/10}\le a<5\delta^{1/10},\qquad
      \lambda=a^2,\qquad r=a^{10}.
$$
于是 $\operatorname{diam}q\le rL$。固定上述数再送 $N,L\to\infty$，可用 $\epsilon\ll r$ 及 $\lambda L\gg a(1+|\log a|)$。包含整个确定表并供真空守卫及反射用的盒始终取边长可比于 $L$，支撑离壁至少 $cL$，$c$ 固定。只将盒内的确定表压小。

取[无限格弦势](../convex/pole.md#紧支的确定场) $A_C$，用盒内坐标折线连接，带重数总格长至多 $C L^3 r/\epsilon$。记 $U=2\pi*^{-1}(-DGq)$，$\mathfrak s$ 为整数弦，$DA_C=U-2\pi*^{-1}\mathfrak s$。以离表上一指定点的物理距离为准，取光滑截断 $\chi$，在 $\lambda L$ 内为一，$2\lambda L$ 外为零，取
$$
       A=\chi A_C,\qquad F=DA+2\pi*^{-1}\mathfrak s,\qquad f=D^*F .
$$
在过渡带，$A_C$ 的零至二阶格差分依次至多
$$
       C L\epsilon r/\lambda^2,\qquad C\epsilon^2 r/\lambda^3,\qquad
                         C\epsilon^3 r/(L\lambda^4).
$$
这是逐段按格 Green 核的相应差分求和，过渡带距各段至少 $c\lambda L$。同一组界对 $A$ 成立。故
$$
 \begin{aligned}
     |F|&\le C\epsilon^2+C L^2\sum_i(1+d_{\rm lat}(\cdot,p_i))^{-2},\\
     \|f\|_\infty&\le C\frac{\epsilon^3}L\,\frac r{\lambda^4}
                                  =C\frac{\epsilon^3}L a^2,\\
     \|F-U\|_2^2&\le C\epsilon L^3\,r^2/\lambda^3 .
 \end{aligned}                                                       \tag{2}
$$
内圈 $D^*U=0$，最后一式在过渡带直接计数，外侧对势的一阶差分用 $C (L^3r/\epsilon)d_{\rm lat}^{-3}$ 求平方尾。$F-U$ 闭且与 $U$ 正交，故
$$
            \frac{\|F\|_2^2}{2g_N^2}
                 =\frac{(q,Gq)}{2c_N}+O(L^3r^2/\lambda^3).          \tag{3}
$$
(2) 满足[逐层局部作用的数据](../step/field.md#数据)，所有上界对 $h$ 一致。这里没有要求各点之间有某个统一正距离，也没有同时对每个点截断一条长弦。

## 短回路已经包含全部主项

记 $s=a/\epsilon$，$\omega$ 为任一分块原点，$d_{>h}(F;\omega)$ 为[软钉行列式](local.md#结论)的无限体积和。这里不用逐点分离。令 $p=6/(6+s^{-2})$，$w_s(l)=(1+(1-p)l)p^l$，$B_l$ 是含回返概率的格回路根点和。按[末层软钉的迹分解](point.md#以两枚相同分块位置的荷计算)，
$$
       d_{>h}(F;\omega)
           =\sum_{l\ge1}\frac{w_s(l)}l B_l(A)
                          +O\!\left((1+\lambda L/a)^3\right).        \tag{4}
$$
确实，块相位做到 $h$ 以后，非平坦支撑和所需扩大只占 $C(1+\lambda L/a)^3$ 块。投影一阶迹和二阶迹余项的误差各按每块常数及块外指数尾支付，常数只用[任意联络的隙](../lattice/adaptive.md#磁核的统一常数)。不把格上软钉本身展开成有正权的回路。

有两个与 $h$ 无关的根点界，
$$
       B_l(A_C)\le C L^3\min(1,r/(\epsilon\sqrt l)),\qquad
       B_l(A-A_C)\le C L^3\epsilon\sqrt l\,r^2/\lambda^3 .
$$
第一式的常数部分由[单荷根点界](bridge.md#单荷回路)和相位三角不等式。长回路用[无质量行列式的长时估计 (4)](field.md#两端的时间界)，将那里的物理格距取为 $\epsilon/r$，此时所有点在直径 $L$ 内。长时证明只用中性、弦的总格长上界和支撑半径，不用点距下界。第二式在调整站规范前用相同整数弦，势差平方可和，按[桥的面积估计](../gauge/coulomb.md#闭游走的充分条件)和 (2) 即得。

因此在 (4) 换回 $A_C$，用两种相位减一的二阶范数三角不等式及 $w_s(l)\le C e^{-cl/s^2}$，代价至多
$$
     C L^3 \left(\sqrt a\,r/\lambda^{3/2}+a r^2/\lambda^3\right).
$$
再去掉 $w_s$，由 $|1-w_s(l)|\le C\min(1,l/s^2)$，
$$
      \sum_l\frac{|1-w_s(l)|}l B_l(A_C)
           \le C L^3(r/\epsilon)\sum_l l^{-3/2}\min(1,l/s^2)
           \le C' L^3 r/a .
$$
合并得到
$$
       |d_{>h}(F;\omega)-\mathcal D(q)|
                       \le C L^3 a^3+O(1).                         \tag{5}
$$
特别无须估计各单荷项中可能很大的 $\log(1/\epsilon)$。

若用棋盘反射复制 $P$ 胞，按[整环面分离 (7)](local.md#整环面的多胞版本)的证明，有限周期行列式差之和除以 $P$ 后仍有 (5)，另加 $C(L/a)^3e^{-cL/a}$。这里使用的只是该页[局部相同表的对角元界 (5)](local.md#对角元的两个估计)和胞间的 $cL$ 空隙，完全不需要单荷内球。各单胞的 $\mathcal D$ 相同，因真实格 Coulomb 面随反射作相应二形式变换，路径反射保持游走概率。$P$ 的大小及各胞相对于分块的位置不受限制。

## 停止层不需积分

取 $g=e\sqrt a,\ \ell=-\log g$。对[紧支终点作用差 (7)](../step/field.md#实际采用的行)，在拉回真空数据 $|Z|+|X|\le C\ell^6$ 上有
$$
       |\widehat D_h^A|\le
          C\ell^C\left[
             (1+\ell+\lambda L/a)^3+
              (L/a)^3\,\frac{a^2}g\,\frac r{\lambda^4}\right]
                      +C L^3 g^{10}.                              \tag{6}
$$
[整环面版本](../step/period.md#线性项和一步中心)也有 (6)，右边乘 $P$。此式是停在 $h$ 的逐配置估计，未限制后续各更细层。

* 标量行差只需在确定支撑及其 $O(1+\ell)$ 个粗格步的扩大中计算。外面是常规块，确定键可取一，局部小势为零，两份作用用同一延零表。若保留折叠截尾误差，可按每站任意固定高幂预留，合计并入末项。扩大区中的每个标量行只花 $C\ell^C$，包括内核行，直接用[局部行的绝对界](../step/field.md#实际采用的行)。该处不读 $Y$ 的上确界。
* 线性项使用 (2) 中 $f$ 的增强界。由[面系数 (5)](../step/field.md#有界面系数)的线性构造，系数上界可以乘 $r/\lambda^4$。确实 $l_h=s\mathcal B_h^* f$ 的上界为 $C(a^3/L)r/\lambda^4$，在边长 $O(L/a)$ 的盒内截断、修正及扫面，只多 $O(L/a)$ 及 $1/g$ 的系数。周期版同样由逐胞取 $D^*W=f$ 给 $\|W\|_\infty\le C\epsilon^2 r/\lambda^4$，用[保留任意周期的面系数](../step/period.md#线性项和一步中心)求和。这里即使按整个大盒的站数也够。

因 $\lambda/a=a$ 且 $a^{-3}(a^2/g)r/\lambda^4=O(a^{1/2})$，固定 $h$ 送 $N,L\to\infty$ 后，(6) 除以 $L^3$ 至多 $C a^{1/6}$。这一步用的是确定表在**整个**停止区域极小的支撑或系数。即使两端很近，裸平方项也不能这样逐站忽略，它已经放在 (3) 中精确计算。

## 真实配分的两面界

在每个 $N,L$ 先送体积。对上界，把表放在边长可比于 $L$ 的单胞中央，按[任意偶周期的棋盘式 (3)](../failure/tail.md#先解决周期整除)以零源将 $\log z_N(q)$ 从上方控制为辅助共同大环面上反射复制实验的每胞对数上极限。每胞用反射后的紧支表，故平方常数为 $P$ 倍同一数。由[复制表真实积分 (1)–(2)](../failure/upper.md#结论)，提出该常数和整环面的细层行列式后，所余对数按每胞至多
$$
        C L^3 g^{1/3}
              +P^{-1}\sup_{\mathcal T_h(1,6)}
                                   |\widehat D_h^{A,\mathrm{per}}|.
$$
确实该页的分子分母使用同一正真空积分和同一窗，直接用 (6) 即可。配合 (3)、(5)，得到
$$
       \limsup_{N,L\to\infty}\ \sup_q
               L^{-3}(\log H_N(q)+\mathcal D(q))\le C a^{1/6}.
$$

下界直接在原始偶周期上使用[任意周期的真实历史 (4)–(5)](../failure/odd.md#原壳保留在深区)，取零源、终点权一。辅助环面只用来保留原壳权和计算确定核。取 $p=6$，其[源端集](../wallfield/wall.md#选择可用的源端) $\mathcal B$ 具有全部内盒的标量和归一真空面 $O(\ell^2)$ 界，包含在 $G_h$ 中。于是该正边缘上的积分从下方至少为
$$
       \tfrac12\exp\!\left(-C_J e^{-c_J\ell^3}L^3
                               -\sup_{G_h}|\widehat D_h^A|\right).
$$
这里用的是原真空增广成功后投影到终点及保留数据的质量，没有从复制表反推单表下界。正历史比较再付 $C L^3g^{1/3}$。每一层先送周期，辅助行列式此时给 (5)，确定平方项在原、辅助盒内相同。故 (3)、(5) 和 (6) 给
$$
       \liminf_{N,L\to\infty}\ \inf_q
               L^{-3}(\log H_N(q)+\mathcal D(q))\ge -C a^{1/6}.
$$
上述上下界中 $h$ 的门槛只用固定大盒及固定参数。取 $a<5\delta^{1/10}$ 即得 (1)。所有辅助高度都在相应的内极限以前固定。
