# 用真实梯度消元得到三次速度方程

**条件推导，待复核。** 三维临界自由 XY，取[闭矢量消元](filter.md#同一组模板的两种消元)的基点 $P$。只要求非磁的完整物理能谱严格高于三。保留该页的 $\delta,B,F,g_i,G,C_r$。以 $\mathcal E$ 表内部及全立方不变的实磁三次层。允许 $\mathcal E$ 有任意有限重数。

## 结论

用[实际访问段的截断](../copy/actual.md#一段访问上的光滑截断)。即在一列 $I=[l,r]$ 上 $l\to\infty$、原格磁律一致趋于 $P$，距端点 $h_I(t)\to\infty$，置
$$
   b=\log B,\qquad a(t)=H_\nu(t)+\sigma(t),\qquad
   \sigma(t)=e^{-t^{\xi/2}}+e^{-\nu h_I(t)},\qquad
   N(t)=\min(\delta_0 t^\xi,h_I(t)/(4b)).
$$
$\delta_0,\nu>0$ 可依次充分取小。则[真实速度方程 (5)–(6)](../copy/history.md#局部连续速度)成立。具体地，存在 $\mathcal E$ 中的局部绝对连续速度 $v$ 和以普通磁矩计算的实矩阵 $D_*$，满足
$$
 \boxed{\begin{aligned}
   a(t)&\asymp\|v(t)\|+\sigma(t),\qquad D_*(t)=o(1),\\
   v'&=-D_*v+O(a^2),\qquad
   D_*'=-4\pi\mathcal C(v)+o(a),\\
   \partial_t G_{e^t}(\mathbf x)&=\mathcal V_P(v(t))(\mathbf x)+o(a).
 \end{aligned}}                                                      \tag{1}
$$
最后一式按任一固定互离位置紧集读取，$G_{e^t}(\mathbf x)$ 在此为[实际磁坐标](../copy/speed.md#实际磁坐标)。$\mathcal C$ 为三次层自三点矩阵。以上导数几乎处处使用。

## 真实格点散度的闭性尾

记 $R=e^t$，$R_j=B^jR$，$t_j=t+jb$。以 $M=\lfloor N(t)/32\rfloor$。对 $-M\le j\le0$，用[整份自由壁无散式 (1)](curl.md#结论)有
$$
 \begin{aligned}
   m_{R_j}(\mathcal V_R)&\le C B^{-4j} a(t_j),\\
   d_{R_j}(\mathcal V_R)&\le C B^{-4j}\zeta_R^\eta
                                       \qquad(\eta>0).
 \end{aligned}                                                       \tag{2}
$$
这里 $d_r$ 是[离散闭性误差 (3)](filter.md#同一组模板的两种消元)。确实[不同网距 (3)](../copy/stress.md#逐尺度的自由壁界)在 $R_j$ 单位中给
$$
  m_{R_j}(B^{4j}\mathcal V_R-\mathcal V_{R_j})\le C\zeta_R^\eta ,
$$
因为 $|j|b=O(t^\xi)=o(\log(1/\zeta_R))$ 且网距比例仍在所许范围。$d_{R_j}$ 受 $C m_{R_j}$ 上盖。对 $\mathcal V_{R_j}$ 用整壁式时，将光滑旋度换成一格旋度仅付 $C R_j^{-1}\zeta_{R_j}^{-C}$，由粗矩和中心差商即可。$a(t_j)$ 总能吸收该项及任意固定幂的 $\zeta_R$。

以 $\mathcal V_R$ 为初值，按 $j=-M,\ldots,-1$ 依次作 $R^\nabla_{R_j}$，**不将实际读数换成它在该壁的预测**。每次减去的梯度支在该半径内部，故残量 $Y$ 到下一层仍是支撑合格的原格读数。原值及所减的每个分量全格均值为零，每一项对任何较大壁的 $d$ 均严格不作贡献。于是由[矢量一步 (4)](filter.md#同一组模板的两种消元)，末端残量有
$$
       m_R(Y)\le
        C B^{-6\delta M}a(t_{-M})
                  +C_B\sum_{k=1}^M B^{-6\delta k}\zeta_R^\eta
                =O(a(t)^2).                                        \tag{3}
$$
这里已吸收漏出的一步固定倍率。$a(t_{-M})\le B^{\nu M}a(t)$，$B^{-\delta N(t)/1000}=O(\sigma^4)$ 可通过缩小 $\nu$ 保证。下文凡涉及固定正比例的 $N$ 尾和额外的 $B^{C\nu n}$ 也同样选取。$a(t)=o(1)$ 由[完整峰 (1)–(2)](peak.md#结论)取 $c_n=1$，和[原格截断](../copy/actual.md#一段访问上的光滑截断)相同。

## 不升高能带的精确恒等式

对实际标量读数 $X$，$k,j$ 为任意当前格长的层号，由平移不变性有
$$
  \sum_i E[g_{i,R_j}\partial_i^{[R_k]}X]
        = B^{k-j}E[G_{R_j}^+X],\qquad
 R^\nabla_{R_j}\big((\partial_i^{[R_k]}X)_i\big)
        =(\partial_i^{[R_k]} R_{R_j}X)_i .                         \tag{4}
$$
第二式按[三角矩阵 (2)](filter.md#同一组模板的两种消元)展开，常值行的贡献被位置差分严格杀掉。只在两边各分离算子有意义的位置使用。

置
$$
       u(t)=-3L_0^3 \sum_i E[g_{i,R}\mathcal V_{R;i}] .
$$
它是去真空的列，因两份矢量的对称性，属于固定有限群不动部。记 $C(t)=C_R$，$M_n(t)$ 为全标量模板的[消元系数 (1)](../copy/marked.md#有限矩阵与结论)，上标 $+$ 同时删去真空行列。则
$$
   \boxed{\qquad
     u(t)=\sum_{n=1}^M B^{3n} M_n^+(t_{-n})
                    C^+(t_{-n})^{-1}u(t_{-n})+O(a(t)^2).
             \qquad}                                              \tag{5}
$$
说明分解的次序。从外向内依次在 $-1,-2,\ldots,-M$ 展开
$1=R^\nabla+(1-R^\nabla)$，首次选到第二项即停。完全不切的项是 (3) 配外行。首次在 $-n$ 截出的源为该层的真梯度制备乘原始外行读数及 $C^+(t_{-n})^{-1}$。用 (2) 下方的不同网距比较，把这处的 $\mathcal V_R$ 换为 $B^{4n}\mathcal V_{R_{-n}}$。格长误差有 $\zeta_R$ 的固定正幂，即使全付 $e^{C N(t)}$ 仍可忽略。用 (4) 将剩余各层改成标量转移，最后外测变为 $B^{-n}G_R^+$。所以 $B^{4n}$ 恰改成 $B^{3n}$，未变化的标量式恰为 $M_n^+$，这就得到 (5)。

末端的 $g_i$ 允许改为其它固定外表 $q_i$。此时只在 $M_n$ 的最终外端改用 $Q=-\sum\partial_i^{[R]}q_i$，仍按 (5) 读取。尤其取 $q_i=e^{4s} g_{i,e^s R}$，$0\le s\le b$，左边为 $u(t+s)+O(a^2)$，最终外行恰为 $e^{3s}G_{e^s R}^+$。所有误差在该紧段一致。这里和 (4) 都未将离散差分换成连续微分。

## 标量谱坐标与时间平均

下面说明如何只用三附近的窄带。对全标量模板，用 $\widehat M_n=\chi(n/N(t))M_n(t)$，截断函数同[原格光滑截断](../copy/actual.md#一段访问上的光滑截断)。由[相消后系数界 (4)](contact.md#无穷远及截断)，取 $d=3+6\delta,d'=3+5\delta$，$M(t,z)=\sum_{n\ge1} z^n\widehat M_n$ 在 $|z|\le B^{3+3\delta}$ 上有
$$
       M(t,z)=M(P,z)+o(1),\qquad \partial_t M(t,z)=O(a(t)).
$$
反演外表及所需紧族也一样。由[完整峰](peak.md#结论)每一固定时刻列可取子列，使所有固定磁矩的微分除以 $a$ 后，在有界时间偏移处均趋同一 $\mathcal V_P(Z)$，$Z\in\mathcal E$。据共同上盖可逐项微分。此时[基点圆周证明](../copy/renew.md#把一次轨道响应传到圆周上)只需一条半径略大于 $B^3$ 的外圆，完全可放在上述盘内。按该文 (7) 取全标量模板的反演围道 $H_1,H_{\lambda-3}$，在 $\mathcal E$ 指标上读
$$
            D_*=H_1^{-1/2}H_{\lambda-3} H_1^{-1/2},
$$
不另取对称部分。该文[长隙二阶极点 (8)](../copy/renew.md#由真实磁矩的长半径隙确定二阶极点)只使用基点磁谱、模板的精确低投影及 $Z$ 的标量响应。故 $D_*=o(1)$，且沿所取列 $D_*'/a\to-4\pi\mathcal C(Z)$。若比较邻近不动场，按[完整带连续](../copy/physical.md#结论)及 (1) 的谱前提，该三簇上的物理总秩已等于基点磁秩。基点模板的近场 Gram 可逆，故这份簇仍全在磁空间。

用去真空的序列空间
$$
      \|Y\|=\sup_{k\ge0} B^{-\delta k}\|Y_k\|,\qquad
      \mathscr A_t Y=\left(\sum_{n\ge1}B^{3n}\widehat M_n^+
                                 (C^+)^{-1}Y_{n-1},\ Y_0,Y_1,\ldots\right) .
$$
只取有限群不动部。令 $Y_t=(u(t),u(t-b),\ldots)$，在段以前可取零。由 (5) 和时间导数上盖，
$$
 \begin{aligned}
    \|Y_t\|&\le C a(t),&\|\mathscr A'_t\|&\le C a(t),\\
    Y_{t+b}&=\mathscr A_t Y_t+O(a(t)^2),&
       \|\mathscr A_t-\mathscr A_P\|&=o(1).
 \end{aligned}
$$
确实用 (5) 于 $t+b$ 时，保留段的系数可按时差至多 $nb$ 逐项积分，付
$C n B^{-(5\delta-3\nu)n}a(t)^2$。截断外尾按 (3) 同一选择控制。序列右移项不需近似。

$M_n,C$ 均为分块上三角，$n\ge1$ 的 $M_n$ 左下角为零，真空对角块恰为 $\mathbf1_{n=1}$。故去真空后的预解是全预解的同一商块。在 $|\lambda|>B^{-\delta}$，由[首项预解 (5)](../copy/memory.md#基点的离散谱)及基点真谱，单位圆只有一可能为谱点，投影像为 $\mathbf G_P\mathcal E$ 的常数列，$\mathbf G_P$ 是非真空行的球面读数。真空块的唯一外谱是 $B^3$，所以全序列的一附近谱空间映到商空间的一附近谱空间是同构。具体地，关于真空和其余指标的分块投影仍为上三角，左上为零，去掉首块后在投影像中单射且满。

按[中心同构 (3)–(4)](../copy/center.md#中间空间的矩阵恰由低能围道给出)将全序列上的 $V_t$ 投到商空间，记为 $V_t^+$，有
$$
            \mathscr A_t V_t^+=V_t^+e^{-bD_*},\qquad
                      (V_P^+)_k=\mathbf G_P|_{\mathcal E}.
$$
其导数及相应谱投影和左逆的导数为 $O(a)$。在固定 $t$ 处冻结算子，对 $|k|\le h_I(t)/(2b)$ 用两边预解的严格幂界，完全照[稳定和不稳定部分 (2)](../copy/center.md#稳定和不稳定部分都只有二阶大小)求和，端点余项由 $\sigma^2$ 吸收。这里 $\nu$ 可在固定围道后再缩小。得到
$$
     Y_t=V_t^+ u_*(t)+O(a^2),\qquad
     u_*(t+b)=e^{-bD_*}u_*(t)+O(a^2).
$$
在刚才的任意时刻列上，$u(t+s)/a(t)\to\mathbf G_P Z$，因为 $w_i=P_i z$、$Z=-3z$、$\mathbf G_P=\sum_i\mathbf g_{i,P}L_0^{-1}P_i$，四次态到球面带 $L_0^{-4}$ 而 $u$ 乘 $-3L_0^3$。故 $u_*(t+s)/a(t)\to Z$ 在每个固定紧段一致。置
$$
                   v(t)=b^{-1}\int_t^{t+b}
                      e^{(x-t)D_*(t)}u_*(x)\,dx .
$$
按[补偿平均及包络下控](../copy/history.md#局部连续速度)微分并用峰的非零性，即得 (1)。具体地若 $\|v(t)\|+\sigma(t)=o(a(t))$，选实现 $H_\nu(t)$ 一半的平移时刻。该处 (1) 的谱前提和完整峰分类给非零磁速度。若距 $t$ 无界，朝 $t$ 移固定大长度便违反 $\|v\|\le Ca$，若有界则直接矛盾。由此整个证明只用三附近的标量预解，未求解四次层的普通矢量谱问题。
