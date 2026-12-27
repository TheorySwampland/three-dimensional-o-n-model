# 先给定一根弱腿就能选出反向比较成立的区域

**研究推导，待复核。** 取[局部时间高矩](subset.md#结论)的三维最近邻零场四分量模型、偶周期磁化率端点的原温度周期热力学极限、W、共同纪录、严格向外幂和有效图。取有效区内固定格盒 $D$。仍记 $L_E=T_E/(s^3 b_s)$，$F=\mathbf1_D/(s^3\sqrt{g_s})$，$d\ell=s^{-3}d\#$。

## 结论

任取 $\epsilon>0$。在充分晚的有效图上，给定任意非负外端 $U$，存在集合 $G\subset D$，$\ell(D\setminus G)\le\epsilon$，使对**全部**非负外端 $P$、任意 $E\subset G$，
$$
 \boxed{\qquad
      A_E:=\int L_E\,d\mu^q_{U,P}
           \le C_\epsilon\,\ell(E)^{1/k}\,M,\qquad
          M=\tfrac12\langle z_U z_P\bar z_F^2\rangle_q .
         \qquad}                                                     \tag{1}
$$
$k$ 可取[局部高矩 (1)](subset.md#结论)中的任一充分大奇数。于是若 $M=o(A_D)$，则直连桥一访的质量几乎都在只依赖 $U$ 的小集。反读同一条桥，另一根外腿也有这样的集合，质量几乎都在两集合的交集内。这里允许 $M$ 比两份单臂磁质量的积小任意倍。

以下记双臂测度为 $\Pi$，质量即 $M$。若 $M=0$，每一处同点的二荷也为零，故可假定 $M>0$。调到 $V_q(U,F)=1$。

## 与另一根弱腿无关的误差

取 $D$ 内任一固定光滑非负非零磁窗 $f\le C_f F$，带有相同格点单位。写 $b=b_s$，给定时间权 $0\le v\le\mathbf1_D$，用[集中判据](concentration.md#在直连桥的切口分配两个平面)的三个函数，改变第二次外腿的单位，
$$
 \begin{aligned}
   D_-(v)&=\int v_i\bar z_i^2\,d\ell(i)/b,\qquad
                             H=D_-(v)+t z_f,\\
   Z_0&=\langle e^H\rangle_q,\quad
   Z_1=\langle z_U e^H\rangle_q,\quad
   Z_2=\tfrac12\langle z_U z_P e^H\rangle_q,\\
   Q(v)&=[t^2]Z_0,\qquad B(v)=[t]Z_1,\qquad
                              A(v)=Z_2(0).
 \end{aligned}
$$
$A(v)$ 是按 $v$ 读取的直连一访，与 $f$ 无关。下标 $i$ 为沿 $s^3\delta_i$ 的导数，因而 $A_i=\langle z_U z_P\bar z_i^2\rangle_q/(2b)$，$A_E=\int_E A_i\,d\ell$。

令
$$
       e(v)= B(v)Q(v)-[t^3]Z_1,\qquad
       W(v)=2\int L^1(v)L^2(v)\,d\Pi_f ,
$$
其中 $\Pi_f$ 是把两根 $F$ 均换为 $f$ 的双臂。作为 $v$ 的二次式有逐系数不等式
$$
           e(v)\ge0,\qquad
             [t^2]Z_2\le A(v)Q(v)+W(v).                             \tag{2}
$$
第二式是所引集中判据中切开直连以后用两块反向关联。第一式将 $[t^3]Z_1$ 写成含 $U,3f$ 和两枚负双荷的矩，系数 $1/(3!\,2!)$。$U$ 接第一枚双荷时，另选三根 $f$ 之一接它，固定这两组伙伴以后，给两组各自一张角平面，用[振幅的反向关联](../../os/vector/cluster.md#振幅单调差与正链权)分开。$U$ 接第二枚的三种同理。两组的积除以 $b^2$ 即 $B_i\cdot 2Q_j$ 或交换 $i,j$ 的式子，合并得到第一式。

另一方面，沿有效列有
$$
       e(\mathbf1_D)=o(1),\qquad
       \int_D e_i(\mathbf1_D)d\ell=2e(\mathbf1_D)=o(1).
$$
确实[前两次交错](concentration.md#双臂的额外根消失)中 $Z_0,Z_1$ 的结论不需要双臂的任何假设。由 (2)，在一次误差小的点上，**所有**子窗 $v$ 的 $e_i(v)$ 同时小。在共同子列上有
$$
    Q_i=\alpha p_f(i/s)^2+o(1),\qquad
    B_i=2\alpha h(i/s)p_f(i/s)+o_{L^1}(1),
$$
其中 $p_f$ 为分离磁核的普通行，$h>0$ 几乎处处是 $U$ 行的强一次极限，$\alpha=1/\sqrt2$。取 $p_f$ 时窗用未带格点单位的连续函数。第一式一致，$Q_i$ 有统一正底。

## 两枚磁窗

若 (1) 失败，沿一列反例图和第一根腿，使任一允许的 $G$ 所需常数趋无穷。取上述共同子列。先取两座相隔的内球，其上 $h$ 有正积分。可取固定两窗 $f_1,f_2$，使 $p_{f_1}/p_{f_2}$ 在两座较小内球上的值域互不相交。取 $f_2$ 为任一固定光滑正窗，$f_1$ 为第一座球中心附近充分小的固定概率窗即可，利用正 Yukawa 混合在零点发散。以下用两份 $B,Q,e,W$，$U$ 与 $A$ 相同。

在 $G$ 上要求两份 $B_i$ 均不超过充分大的固定 $L$，且两份 $e_i(\mathbf1_D)$ 均不超过趋零充分慢的门槛。由一次界及误差估计，体积损失可小于 $\epsilon$ 及两座小球体积的一半。取 $\mathbf1_G$ 的弱星极限 $u$，$\int u h p_{f_l}>0$，而两份 $p_{f_l}$ 在 $\{u>0\}$ 上不成比例。这个选取只用 $U$，也可以在任一此类反例列的子列上使用。

固定 $v=\mathbf1_G$，省略 $v$。由[单格二次微分后的正实部](concentration.md#在有界的那部分取等)，对 $Z_j^+=Z_j+\partial_i Z_j$ 有
$$
       [t^2]Z_2^+\,[t]Z_1^+\ \ge\ Z_2^+(0)[t^3]Z_1^+ .
$$
代入 (2)，消去 $Q(A+A_i)(B+B_i)$，精确得到
$$
    Q_i(B A_i-A B_i)\le
           (A+A_i)(e+e_i)+(B+B_i)(W+W_i).                            \tag{3}
$$
这里 $A=A_G$。由于 $e+e_i=o(1)$ 在 $G$ 上一致，右边第一项对 $G$ 的积分为 $o(A)$，无需 $A_i$ 有上界。第二项的积分为 $O(W)$，因为 $\int_G W_i\,d\ell=2W$。于是
$$
          \int_G (B A_i-A B_i)_+\,d\ell\le o(A)+C_L W .
$$

若对这样的 $G$ 还有一列 $P$ 使 $A/M\to\infty$，则由[只用本集合的高矩 (2)](subset.md#结论)及 $f_l\le C F$，两份 $W$ 均为 $o(A)$。上式中的两项积分相同，且 $B$ 有正底，所以两窗都满足
$$
              \int_G |A_i/A-B_i/B|\,d\ell\to0 .
$$
这与 $B_i$ 的一次强极限以及两球上的不成比例矛盾。故在所取子列上对所有 $P$ 一致有 $A\lesssim M$。

### 带小集的版本

再读 (3)，$B Q_i$ 有正底，吸收 $A_i(e+e_i)$ 得 $A_i\lesssim M+W_i$ 于 $G$ 上，此处 $W=O(M)$。写 $H_E=L_E^1+L_E^2$，有
$$
      \int_E W_i\,d\ell
              \lesssim\int H_E H_G\,d\Pi
              \le \left(\int H_E^2\,d\Pi\int H_G^2\,d\Pi\right)^{1/2}
              \lesssim M\ell(E)^{1/k}
$$
对 $E\subset G$ 成立，末步用 $A_E\le A_G\lesssim M$ 及同一局部高矩。得到 (1)，排除反例列。若两臂质量为零，集合选法如前，毋须除以 $M$。

这里的集合在看到 $P$ 以前确定。若把几乎全部体积直接换成全部格点，上述吸收便没有根据。尤其 $e_i$ 的小量目前只在一次平均下成立。
