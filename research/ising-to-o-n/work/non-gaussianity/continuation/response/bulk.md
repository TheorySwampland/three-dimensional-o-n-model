# 把二荷与三荷的终点律相减

**研究推导，待复核。** [真实横坐标的平方分解](../../elliptic/space.md)同时给出两条旋转公式。第二条使用三次球谐。两条相减以后，每行都可以在原律下消去磁窗方向的全部质量，四阶下界中仍有非零信号。以下说明新的差值检验，包括在高斯反设下它必须发散的条件。未证明所需的上界。

## 有限图

零场铁磁单位球面，有限连通图，任意有限整数 $N\ge3$。记 $X,Z,Y$ 为三个不同实轴乘 $\sqrt2$，$z=(X+\mathrm iZ)/\sqrt2$。给定非零非负磁窗 $f$，置
$$
 M=X_f,\qquad P=Z_f,\qquad F=z_f,\qquad
 V_0=\mathbb EM^2,\qquad \delta=V_0^2-\mathbb EM^4/3.
$$
帽号表示给定全部真实 $Y$。取
$$
 \begin{aligned}
 r_i&=\widehat{X_i M},&
 Q_{ij}&=\widehat{X_i M Z_j P}=\tfrac12\widehat{z_i z_j\bar F^2},
 &C&=rr^\top-Q,\\
 H_{ij}&=\widehat{z_i^2\bar z_j\bar F},&
 T_{ij}&=\widehat{z_i^3\bar z_j\bar F^2},\\
 I_i&=\mathbb E z_i^2\bar F^2,&
 L_i&=\mathbb E z_i^3\bar F^3 .
 \end{aligned}
$$
注意这里的 $I_i$ 为 $2\mathbb E Q_{ii}$。$Q,H,T$ 逐项非负，由进一步给定 $X,Z$ 平面外全部坐标后展开角作用可见。$C\succeq0$ 见[同号两腿](../../spur/mixed.md#同号两腿的双线性型)。

取 $D\subseteq\{i:f_i>0\}$。设 $u,v$ 为支在 $D$ 的任意确定实向量，$\rho=2/(N+2)$，$h_i=u_i(Y_i^2-\rho)$。则
$$
 \boxed{\quad
 \left(\sum_{i\in D}\frac{v_i I_i}N-\sum_{i\in D}\frac{u_i L_i}{N+2}\right)^2
 \le\delta\left[
       9\mathbb E h^\top C h+
       \mathbb E\sum_{i,j\in D}
       \frac{(u_i T_{ij}-v_i H_{ij})^2}{Q_{ij}}\right].
 \quad}                                                       \tag{1}
$$
分子中还可先对称化 $i,j$ 再平方。只在 $Q>0$ 处取商，零处取零。记 $G_{ij}=\mathbb E z_i\bar z_j$，$a_i=\mathbb E X_i M$。第一项有无条件估计
$$
 \mathbb E h^\top C h\le C_N\sum_{i,k\in D}|u_i u_k|
                  (V_0 G_{ik}^3+a_i a_k G_{ik}^2).                 \tag{2}
$$

特别地，取 $v_i=u_i L_i/I_i$。对每个 $i$，$H_{ij}/I_i$ 与 $T_{ij}/L_i$ 是相对于 $f_j$ 乘原律的两份概率密度，此处 $j$ 遍及磁窗。两份总质量相同，而 (1) 左边是
$$
                \frac4{N^2(N+2)^2}\left(\sum_{i\in D} u_i L_i\right)^2 .
                                                                   \tag{3}
$$
若 $D$ 小于整个支撑，则 (1) 实际只对终点在 $D$ 的部分收费，尽管归一化用整个磁窗。保留 $v$ 独立也允许在每个根上做二元二次型优化。

## 先对一组点解方程

先作 $f>0$ 的情形，取[空间平方分解](../../elliptic/space.md#恒等式)中的 $\ell,B,m,c$。要让 $m=V_0$ 且 $i\in D$ 的 $c_i$ 只使用 $Y_D$，在 $D$ 内有对称导数。先在 $D$ 内取 $c_i=\partial_i\phi$，使 $\mathbb E[m\mid Y_D]=V_0$。在该文式 (5) 的球面提升中，$f>0$ 使每根散度系数除去球面投影因子后在闭立方体上一致正，保留 $X_iM$ 内的自配项即可。右端 $V_0-\mathbb E[M^2\mid Y_D]$ 光滑且加权均值零。用闭连通流形上的一致椭圆方程和光滑正则性，取解并绕各自的 $Y$ 轴平均，便有上述光滑 $\phi$。再对剩余点按任意固定次序逐点用[三角方程 (3)](../../elliptic/forecast/triangle.md#确定次序)，初始前缀就是 $D$。每步保持已读条件下 $m$ 的均值为 $V_0$，故最终处处 $m=V_0$。两个不同位置的导数乘积在至少一处属于 $D$ 外时为零。于是
$$
   \mathbb E\left[\ell^\top C\ell+
        \sum_{i,j\in D}Q_{ij}(\partial_j c_i)^2\right]\le\delta .
                                                                   \tag{4}
$$

## 两条旋转式

[空间一次式 (4)](../../elliptic/space.md#两个独立的旋转参数)取测试 $Y_i^2$。球面约束及正交对称性给
$\operatorname{Cov}(M^2,Y_i^2)=-I_i/N$，故对 $i\in D$
$$
       -I_i/N=2\mathbb E Y_i r_i c_i
                =\mathbb E\sum_{j\in D} H_{ij}\partial_j c_i .     \tag{5}
$$
第二步使用复线性组合的全局旋转导子
$\mathcal R Y=\bar z,\ \mathcal R z=-Y,\ \mathcal R\bar z=0$，
其余轴不动。它是 $XY,ZY$ 两平面旋转的线性组合，作用于 $z_i^2\bar F c_i$ 再积分即得。

给任意光滑向量 $h(Y)$，在[双参数积分 (2)](../../elliptic/space.md#两个独立的旋转参数)中只保留第一参数的坐标平移，第二个源改为 $Z_{h(y)}$。直接求混合项得
$\mathbb E[f^\top Qh-\sum_{ij}Q_{ij}c_i\partial_i h_j]$，
因 $A_i=f_i+\partial_i c_i$。旋转第一参数的 $XY$ 平面时 $Z$ 不动，故同一混合项为
$\mathbb E[\ell^\top Qh-B r^\top h]$。代入 $m=V_0$，
$$
       \mathbb E h^\top C\ell
       =V_0\mathbb E r^\top h-\mathbb E f^\top Qh
                        +\mathbb E\sum_{ij} Q_{ij} c_i\partial_i h_j .
                                                                    \tag{6}
$$
现在取 (1) 的 $h$。$X_i(Y_i^2-\rho)$ 为三次球谐，齐次延拓为
$x(y^2-|\sigma|^2/(N+2))$，$\sigma=\sqrt2 s$。故 $\mathbb E r^\top h=0$，且
$$
       \mathbb E[(Y_i^2-\rho) Z_i P M^2]
                       =-\frac{L_i}{3(N+2)} .
$$
具体地，条件于 $s_i$，磁向量的三阶矩由 $s_i^{\otimes3}$ 和对称化的 $s_i\otimes\mathrm{Id}$ 张成，系数不依赖方向。上式两边均消去后一项，比例用 $f=\mathbf1_i$ 计算即可。这时左边为
$[2/(N+4)-2/(N+2)]4/[N(N+2)]$，$L_i=48/[N(N+2)(N+4)]$。线性磁腿同理只能给一次球谐。

最后一项为 $2\sum_i u_i\mathbb E Q_{ii}Y_i c_i$。将 $\mathcal R$ 用于 $z_i^3\bar F^2 c_i$，得
$$
        3\mathbb E h^\top C\ell
          =\sum_i\frac{u_iL_i}{N+2}
                  +\mathbb E\sum_{i,j\in D}u_iT_{ij}\partial_j c_i .
                                                                   \tag{7}
$$
与 (5) 相减，在 (4) 的两个直和分量一起用 Cauchy 即得 (1)。由于 $D$ 上的导数矩阵对称，可以先对称化。

## 两项费用的可积性

对 (2)，条件 Jensen 及 Cauchy 给
$$
   \mathbb E h^\top C h\le 2\mathbb E X_h^2 M^2.
$$
先按两个 $h$ 标签 $i,k$ 展开。把相应的两个实三次球谐写成三阶对称无迹张量。展开所有边作用，在每点用球面积分的坐标配对公式。每个内部圈收 $N$，外标签配对在收缩张量以前有非负系数。对任一三次张量在内部自配的项全为零。余下只有两个磁腿相配、三根 $i,k$ 相连，或两个磁腿各去一个中心、另外两根 $i,k$ 相连。每一固定收缩均有仅依 $N$ 的上界。这些配对系数之和至多为常数乘
$\mathbb E z_i^3\bar z_k^3 |F|^2$，因为把两根带标签磁腿分别赋予正负号或负正号，则上述每种配对至少适合一种赋号。复向量与其共轭的收缩为一，两个赋号所得磁窗和相同。按[同平面多荷 (1)](../../discovery/charge.md#带重数的两端)估计这个八腿量即为 (2)。重合的点仍按标签处理。

对 (1) 中的商，进一步给定平面外全部坐标，在半径 $\lambda_i=|z_i|$ 的条件圆周上加星号。则
$$
                         T_{ij}^*\le 2\lambda_i^2 Q_{ij}^* .         \tag{8}
$$
固定 $F$ 的两个标签 $x,y$ 后，在单位角图比较电荷 $3i-j-x-y$ 与 $i+j-x-y$。把同一重边图的半边在 $i$ 以外各点作方向相容的局部配对，附上 $j,x,y$ 三个标签，位置重合仍有区别。未定向的圈与两端在 $i$ 的段都可取两个方向。前者要求 $j,x,y$ 三根都到达 $i$，后者中这批配对也可用，只须反向 $j$ 来的那根，另允许 $j$ 先连到 $x$ 或 $y$。各点相容配对数为带外标签的半度数阶乘，与方向选择无关。故后一计数至少为前者，见[拆点](../../../switch/identity.md#拆点与一次访问)。补回半径得到 (8)。

另有 $2Q_{ij}\ge f_i f_j\widehat{|z_i|^2 |z_j|^2}$，只在展开 $\bar F^2$ 时留指定的两枚标签。在 $D$ 上这给 $H_{ij}^2/Q_{ij}\le2\|f\|_1^2/(f_i f_j)$，$T$ 也有同一界。因此固定有限图上给 $f$ 补正底后可以令底趋零，证明 (1) 的全部情形。若要用条件角图，只须在 (1) 中将 $Q,T,H$ 都加星号并保留原期望，条件 Cauchy 保证费用只会增大。

## 三维下的精确损失

回到[临界态及归一化](../crossing/README.md#模型与目标)。取固定非负光滑紧支窗或实心盒指标，在二荷满足[向内纪录](../crossing/tail.md#结论)的半径上以 $V_0=1$ 归一。记 $n=R^3$，$g=g_R$。取 $D$ 为窗有正底的内盒，$|D|\asymp n$。由该文的普通增长估计，$a_i\lesssim\sqrt g$，$f_i\asymp 1/(n\sqrt g)$ 于 $D$。令
$$
 \mathcal D=\limsup_{\rm vol}\mathbb E\sum_{i,j\in D}
     \frac{(T_{ij}-L_i H_{ij}/I_i)^2}{Q_{ij}},\qquad
 \mathcal A=\limsup_{\rm vol}\mathbb E
           \left(\sum_{i\in D}r_i(Y_i^2-\rho)\right)^2 .
$$
两个上极限均沿固定 $R$ 的偶周期体积，条件量和 $L_i,I_i$ 在该体积计算。令 $L_i^0$ 为 $L_i$ 的全格值。则
$$
 \boxed{\quad
   \left(\sum_{i\in D} L_i^0\right)^2
       \lesssim_N \delta\left[
        \mathcal D+\min\left\{C n\log(2R),\;
                \mathcal A\right\}\right] .
 \quad}                                                          \tag{9}
$$
常数 $C$ 还可依赖窗和纪录参数。事实上，(2) 中的 $G^3$ 在盒内每行至多付 $C\log(2R)$，$G^2$ 每行至多付 $CR$，用普通核的红外上界 $G_{ik}\lesssim(1+|i-k|)^{-1}$，见[逐点比较](../../../continuity/prediction.md#逐点的尺度比较)。若保留 $\mathcal A$，还有 $\mathbb E h^\top Qh=\mathbb E X_h M Z_h P\ge0$，此处 $u=\mathbf1_D$。为证此事，在 (2) 的实张量配对中两个磁腿相配给零，只能各自接到一个三次张量。用 $e_X,e_Y,e_Z$ 表示三个实轴的单位向量，$c=1/(N+2)$，$E_a=e_a e_a^\top$。将 $X$ 磁腿接到 $X$ 球谐上，余二阶张量为
$(E_Y-c(\mathrm{Id}+2E_X))/3$，$Z$ 对应式同理。两份的 Frobenius 内积为 $[1-2c+(N+4)c^2]/9>0$。交叉接法则两份都为
$-c(e_Xe_Z^\top+e_Ze_X^\top)/3$，内积也非负。因而不需要对特定配对应用积和式，得到 (9)。所有普通矩先取体积极限才用红外界。

例如，假定一列上 $g\asymp R^{-1}$ 且 $\sum_D L_i^0\gtrsim n g^{3/2}$。若 $\mathcal A+\mathcal D=O(n)$，则 (9) 已给固定四阶亏损。若只知 $\mathcal D=O(n\log(2R))$，也可得 $\delta\gtrsim1/\log(2R)$。两种费用要求和三荷下界均为附加条件。用逐项上界 (8) 只得 $\mathbb E\sum T_{ij}^2/Q_{ij}\le 2\sum_i L_i/\inf_D f$，在 $L_i\asymp g^{3/2}$ 的算例仍是 $O(nR)$。因而不能依靠把 (1) 的平方差直接放大为平方和来宣称改进。

还有一种读出 (9) 的方式。在保持上述 $g\asymp R^{-1}$ 和三荷下界时，若 $\delta\log R\to0$，则 $\mathcal D/n\to\infty$。这一项不计两份概率密度相同的部分。事实上定义 $W_i=\mathbb E\sum_j f_j Q_{ij}$，第三份概率密度为 $Q_{ij}/W_i$，则第 $i$ 行费用与
$$
    n\sqrt g\,\frac{L_i^2}{W_i}
      \sum_{j\in D} f_j\mathbb E
        \frac{(T_{ij}/L_i-H_{ij}/I_i)^2}{Q_{ij}/W_i}
$$
可比。这里 $W_i\lesssim a_i$ 由[普通积和式](../../discovery/charge.md#带重数的两端)得出，未使用反向比较。仅有两份概率律对有界测试接近也不足以控制对小 $Q$ 的除法。未排除这个差值发散，亦未证 $\mathcal A=O(n)$。

## 只用一份二荷终点律来支付差值

给定 $Y$ 后置 $B_i=2Q_{ii}$，$A_{ij}=\widehat{z_i\bar z_j}$，则
$$
   0\le T_{ij}\le \frac{3B_i}{2r_i}H_{ij},
   \qquad H_{ij}\le 2r_iA_{ij},\qquad
   Q_{ij}\ge\frac{B_i r_j}{4r_i}.                                  \tag{10}
$$
前两项直接用条件 $O(N-1)$ 图上的[单侧稳定性](../../discovery/charge.md#带重数的两端)。令
$$
     Z(t,s)=\widehat{\exp(z_i+t\bar F+s\bar z_j)} .
$$
这是非负系数实稳定多项式的紧一致极限，实半径的变化只影响非负耦合和测试权。原点处 $Z_t=r_i$，$Z_s=A_{ij}$，$Z_{tt}=B_i/2$，$Z_{ts}=H_{ij}/2$，$Z_{tts}=T_{ij}/6$。对 $Z_t$ 和 $Z$ 分别用混合二阶对数偏导非正即得。末式用 $C$ 的二阶子式及 $1-\sqrt{1-x}\ge x/2$。

特别地，将所有量加星号，取全平面外报告。记
$$
        p_{ij}=\frac{r_i^* A_{ij}^*}{r_j^*},
        \qquad d_{ij}=\frac{r_i^* T_{ij}^*}{B_i^* H_{ij}^*},
        \qquad b_i=\frac{r_i^* L_i}{B_i^* I_i}.
$$
则 $0\le d_{ij}\le3/2$，$0\le p_{ij}\le1$，后一项恰为[双角开迹访问概率](../../replica/visit.md#两种单访)乘 $|z_i|^2$。逐项使用 (10) 得
$$
   \mathbb E\sum_{j\in D}
    \frac{(T_{ij}-L_i H_{ij}/I_i)^2}{Q_{ij}}
     \le 8\mathbb E\frac{B_i^*}{r_i^*}
             \sum_{j\in D} H_{ij}^* p_{ij}(d_{ij}-b_i)^2 .           \tag{11}
$$
这里左边从单轴条件到星号先作一次条件 Cauchy。右边的差由终点变化和条件图本身变化两部分组成。确切地，给定条件图，令 $j$ 服从 $f_j H_{ij}^*/B_i^*$，则 $d_{ij}$ 的均值为
$r_i^*\widehat{z_i^3\bar F^3}^{\,*}/(B_i^*)^2$。这未必等于无条件归一得到的 $b_i$。因此单控条件图内的方差会漏掉一项，即便把 $p_{ij}$ 用一放大也是这样。

## 在原来的二荷界上加一项

有限图中不必预先指定减法系数。写
$$
      S_i=\mathbb E\sum_{j\in D} H_{ij}^2/Q_{ij},\qquad
      t_i=S_i^{-1}\mathbb E\sum_{j\in D} H_{ij}T_{ij}/Q_{ij},
      \qquad
      U_i=\mathbb E\sum_{j\in D}(T_{ij}-t_i H_{ij})^2/Q_{ij}.
$$
因 $i\in D$ 且有接触项，$S_i>0$。对任意 $u$，有
$$
  \boxed{\quad
      \delta\ge\sum_{i\in D}\frac{I_i^2}{N^2 S_i}
          +\frac{\left[\sum_{i\in D}u_i
                (t_i I_i/N-L_i/(N+2))\right]^2}
           {9\mathbb E h^\top C h+\sum_{i\in D}u_i^2 U_i} .
  \quad}                                                         \tag{12}
$$
若第二项分母为零，其分子也为零，取该项为零。确实在 (1) 中令 $v_i=t_i u_i+w_i$，右方方括号分成第二项分母及 $\sum_i S_i w_i^2$。对 $u$ 的整体倍数和各 $w_i$ 取最优，即为平方范数的对偶式。首项就是只用 (5) 逐行优化得到的界。因此用本页的新检验并不损失用同一报告和同一 $D$ 取得的二荷下界。若 $t_i$ 接近 $N L_i/((N+2)I_i)$，第二项信号会相应变小。没有证明它总给出量级改进。
