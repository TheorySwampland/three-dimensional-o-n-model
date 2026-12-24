# 有限截断时，最高荷位置的弱腿多项式

**研究推导，待复核。** 三维最近邻铁磁球面模型，固定 $3\le N<\infty$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 假设 W，取[先把反号腿送到无穷](mean.md)的可积二荷纪录、牛顿平台及 $a_2>0$。沿该文已取齐固定位置极限的同一列，假设存在固定整数
$$
                        M\ge2,\qquad a_M>0=a_{M+1}.
$$
下文只推导这一假设的必要条件。

## 多项式

用实际色 $z=s^1+\mathrm i s^2$，$V(i,j)=\langle z_i\bar z_j\rangle$。取内尺度 $L$ 和外尺度 $R$。始终先送热力学极限，**再固定 $L$ 送 $R$，最后送 $L$**。外窗 $w_R$ 为前引文规范的平滑远环带窗，$V(0,w_R)=1$。记
$$
    g=g_L,\qquad W=\sqrt g\,w_R,\qquad
    I_j=\delta_{i_j}/\sqrt g,\qquad  i_j/L\to x_j ,
    \qquad [U]_L(i)=U(i/L)/(L^3\sqrt g).
$$
点 $x_1,\ldots,x_n$ 互离。用 $G$ 表内尺度的连续普通核，$u_j=(G U)(x_j)$，$U$ 为光滑紧支实窗，可带号。取 $1\le k_j\le M$，$K=\sum k_j$。可以沿进一步子列取到
$$
    \frac1{K!}\left\langle
           \prod_j z_{I_j}^{k_j}\,
                 \bar z_{[U]_L+\lambda W}^{\,K}
               \right\rangle
           \ \longrightarrow\
         \prod_j (a_{k_j}u_j^{k_j})\,
                   R(\lambda/u_1,\ldots,\lambda/u_n).               \tag{1}
$$
右端在位势为零时按多项式延拓。这里用 $R$ 作多项式符号仅限 $R(\cdot)$，与外尺度的整数记号区分。多项式系数可依赖位置与进一步子列，满足
$$
     R(0)=1,\qquad \deg R\le M,\qquad \deg_j R\le k_j,\qquad
                   R(t e_j)=(1+t)^{k_j}.
                                                                    \tag{2}
$$
所有系数非负。对每个带号实向量 $v$，一元多项式 $R(t v)$ 的根全实。

记 $S=\{i:k_i=M\}$。则
$$
  \boxed{\quad R(v)=(1+\textstyle\sum_{i\in S}v_i)^M
       R\left(\frac{\mathbf1_{S^c}v}
                    {1+\sum_{i\in S}v_i}\right).\quad}               \tag{3}
$$
若所有 $k_i=M$，便得到 $R(v)=(1+\sum_i v_i)^M$。若只有一处 $j$ 不在 $S$，则
$$
             R(v)= (1+\textstyle\sum_{i\in S}v_i)^{M-k_j}
                    (1+\textstyle\sum_i v_i)^{k_j}.
                                                                    \tag{4}
$$
后一种情形允许 $S$ 为空。特别取两处重复数 $M$ 和 $1$，按 $u,v$ 顺序记两份位势，(1) 右端恰为
$$
                     a_M(u+\lambda)^{M-1}
                               \big[uv+\lambda(u+v)\big].
                                                                    \tag{5}
$$
即使两处的位势不等，所有因子也已确定。以下三步分别处理总次数、轴上的值及最高荷的作用。

## 总次数及位势

在固定 $L$ 下，若负端有 $r>M$ 枚远腿，其余是普通内腿，相应系数在 $R\to\infty$ 时为零。事实上先展开有限多个内窗位置，固定每个内负标签同真空作[荷交换 (4)](../../large-charge/labelexchange.md#多标签交换)，每次移去一根普通正负对，留下 $r$ 个固定正标签及全部远腿。此时用[固定表零性 (3)](mean.md#固定有限位置)。各步交换也可直接用非负窗作标签，由[两荷稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)在窗方向作非负线性代换即可。带号窗拆开。因此所取极限在 $\lambda$ 上次数至多 $M$。固定 $L$ 时若有需要，内层取限可同时保留所有有限位置的带附加平衡词读数，方法同[局部整函数](../reconnect/null.md#有限个反号位置给出的整函数阶)。以下只需其进一步子列。

先核对在每个 $I_j$ 的三项，写 $A=[U]_L$。有
$$
 \begin{split}
      V(I_j,A)&\to u_j,\quad V(I_j,W)\to1,\\
      \tfrac12\langle z_{I_j}^2
                      \bar z_{A+\lambda W}^{\,2}\rangle
                       &\to a_2(u_j+\lambda)^2 .
 \end{split}                                                        \tag{6}
$$
两枚内窗用[磁链和点槽](../paint/shift.md#消去一个实磁方向)，两枚外窗是 $H_2(i_j,i_j)$。混合项按[跨倍率距离](../saturation/dust/metric.md#把平均的单弱腿结论传回一个确定位置)和[弱腿一访上界](../arrival/transfer.md#宽纪录上的结论)。具体地，对非负内窗，给根归一两份响应后，该处的混合比上极限至多为内窗自身的极限 $a_2$。这里只用弱端 $\lambda_{\rm hit}\le\alpha h$，该处在宽纪录上已给出。把内窗与根一起平移再在小盒平均时，外窗平移误差为 $O(L/R)$ 乘正大窗，按同号 Rayleigh 即可舍去，因为 $b_L/g_L$ 有正下界。内尺度可把向内指数放宽至 $3/2<\rho'<2$，故不要求时间纪录严格取到历史最大值。下界由[同号二次型](../traceaxis/active.md#一访的矩阵)应用于两份归一窗之差得到。最后线性延拓。

记 $p=\sum_j s_j I_j$，$s_j\ge0$，并取[固定正源界 (2)](../reconnect/trace.md#只用非负的固定正荷源)的
$$
     q_p(D)^2=2 V(p,D)^2-\tfrac12\langle z_p^2\bar z_D^2\rangle .
$$
当 $D$ 是一份在各点位势均为零的普通内窗，$q_p(D)\to0$。一处正点的平方用 (6)，两处互离正点的项用普通 Wick 和[点槽与窗](../paint/shift.md#消去一个实磁方向)。对 $D=W$ 或普通窗，$q_p(D)$ 有界，可对普通窗拆正负部分并用半正定型的三角不等式。于是对任何一枚负腿放入上述零位势窗，其余用任意内窗及 $W$，由
$$
      \left|\left\langle z_p^K\prod_{a=1}^K\bar z_{D_a}
                                  \right\rangle\right|
                     \le C_K\prod_a q_p(D_a)                       \tag{7}
$$
再在 $s_j$ 上插值，结果为零极限。因此只须保留一组位势基的系数。这些系数一致有界，拆开带号项后按同号 Rayleigh 逐根抽正端即可。基可由各点附近的正窗作线性组合，每点取光滑小窗在中心位势一，总质量趋零，故位势矩阵趋于单位阵。对 (1) 中任意给定的一组窗都可以在取过这些系数极限后使用上述零位势消去。

极限关于 $\mathbf u,\lambda$ 的系数逐项非负，因为可以将基窗替换为上述正小窗，在取限后再缩小，误差由有限维多项式的连续性给出。对每个给定 $\mathbf u\ge0,\lambda\ge0$，极限至多为
$$
                        \prod_j a_{k_j}(u_j+\lambda)^{k_j}.
$$
确实先用上述正小窗，按[逐组同号比较](../traceaxis/direction.md#一条可用的多标签比较)把正端按位置分组，再对单点使用 (6) 和 (7)，把 $W$ 换成该处位势一的内窗。故每个 $u_j$ 的次数至多为 $k_j$。$\lambda=0$ 时由[最高磁项](../paint/product.md)取等。总次数恰为 $K$，因此极限可写为 (1)，$R$ 有非负系数及所述次数界。

有限图上在正源求给定位置的偏导，再置正源为零，所得关于负源的齐次式实稳定。把负源取带号实内窗加 $\lambda W$，沿非负方向 $W$ 只有实根或恒零，见[同号方向的实根式](../traceaxis/direction.md#任意固定正号表)。因而在各 $u_i\ne0$ 时，(1) 右端作为 $\lambda$ 的多项式也只有实根，零点处的常数项不为零。取 $u_j=1/v_j$，再用多项式连续性补上 $v_j=0$，得 $R(\lambda v)$ 的实根性。

## 保留不接远腿的其它位置

证明 (2) 的单轴值。用普通窗 $B_j=[U_j]_L$，所选 $\mathbf u$ 基精确满足 $(G U_j)(x_i)=\mathbf1_{\{i=j\}}$，允许带号。固定一个指标 $i$。在 (7) 中令
$$
       p=I_i+\epsilon\sum_{j\ne i} t_j I_j,\qquad
             D=W-B_i,\qquad \epsilon>0,\quad t_j\ge0 .
$$
在先取内外两步极限、再送 $\epsilon\downarrow0$ 时，$q_p(D)\to0$。确实 $q_{I_i}(D)\to0$ 由 (6)，有其它正点时只需一致有界。且 $q_p(W),q_p(B_i)$ 有界。还须有
$$
                  \limsup q_p(B_j/\epsilon)\lesssim_{\mathbf t}1
                                       \qquad(j\ne i),              \tag{8}
$$
左端先固定 $\epsilon$。不能对 $B_j$ 随意取绝对值后使用其位势零。直接展开该二次型即可，因为 (6) 和普通 Wick 给
$$
     \lim q_p(B_j)^2
       =(\epsilon t_j)^2+(1-a_2)(\epsilon t_j)^2,\qquad j\ne i .
$$

在 (7) 的负腿中，放每个 $j\ne i$ 的 $k_j$ 枚 $B_j/\epsilon$，另外的 $k_i$ 枚均取 $W$ 或 $B_i$。逐根把其中的 $W$ 换成 $B_i$，每项误差含一枚 $D$，由 (8) 在上述次序趋零。按 $t_j$ 插值取 $\prod_{j\ne i}t_j^{k_j}$ 的系数，正端的 $\epsilon$ 次幂和负端的分母恰好相消。因此在 (1) 右端取其它 $u_j$ 各自的最高次幂 $k_j$ 时，剩下 $k_i$ 枚腿可全部按 $B_i$ 计算。用 $\lambda=0$ 的已知乘积，所得正是 $R(t e_i)=(1+t)^{k_i}$。

## 用根的方差消去最高荷位置

令 $P(b,v)=b^M R(v/b)$。关于 $b$，它是首一 $M$ 次实根多项式，由 (2) 后的实根性即可，包括补上的零根。写
$$
      P(b,v)=b^M+p_1(v)b^{M-1}+p_2(v)b^{M-2}+\cdots .
$$
根的中心平方和为
$$
         Q(v)=(1-1/M)p_1(v)^2-2p_2(v)\ge0 .
$$
这是非负二次型。若 $i\in S$，则 $P(b,e_i)=(b+1)^M$，所以 $Q(e_i)=0$，$Q(v+t e_i)=Q(v)$。又 $p_1(v+t e_i)=p_1(v)+M t$。于是 $P(b-t,v+t e_i)$ 的全部根有固定的均值和中心平方和，在 $t$ 的整个实轴上一致有界。其系数均为 $t$ 的多项式，只能是常数。依次消去 $S$ 中的位置，取 $b=1$ 得 (3)，再用 (2) 得 (4) 和 (5)。
