# 在各层引入独立的小平移

**研究推导，待复核。** 在[嵌套矩形的原格带](nested.md#结论)上，各做一份局部平移。增加一些实坐标记录各层的位置与时间后，不同层的作用可以在固定小段上交换。其系数若合成零位移，整份作用可以同时放在内、外两个区域。

## 数据与记号

用同一真自由 XY 的物理单位，写 $\mathsf H=RH,\ \mathsf P=RP_{\rm lat},\ P_N=\mathbf1_{\mathsf H\le N}$，$p=\mathcal P_R$。取任意固定有限层 $1\le i\le m$ 严格嵌套在 $U\Subset W$ 之间，每层一份 $U_i\Subset W_i$，并有 $W_i\Subset U_{i+1}$。令
$$
  n_i=(1,v_i),\qquad
  G=(R h_*(H),\mathsf P_1,\mathsf P_2),\qquad G_i=n_i\cdot G ,
           \quad \alpha_q=\operatorname{Ad}e^{iq\cdot G}.
$$
$v_i$ 取[可用的任一方向](nested.md#先选一份方向)，允许重复。$h_*$ 是有界实函数，在原点附近恒等于原自变量，只将最高能量改成有界，$\|G\|=O(R)$。各分量与 $\mathsf H$ 强交换。取[比较算子 (1)](nested.md#结论)中的 $T_i,S_i$，在一个共同的固定原始带上
$$
        G_i-T_i=S_i-bp I+O(e^{-cR^\zeta})
$$
只限输入即成立。两侧正算子均有严格格点支撑的代表 $\widetilde T_i,\widetilde S_i$，全空间范数 $O(R)$，在同一带上有同样的输入误差。

以下 $D_1\doteq D_2$ 表 $\|(D_1-D_2)P_{\lambda R}\|\le C e^{-cR^\zeta}$，$\lambda,\zeta>0$ 可随固定有限组操作缩小。不预先截断输出。

## 两侧的短时代表

对 $|a|,|q|\le d$，$d>0$ 固定充分小，置
$$
     U_i(a,q)=e^{ia\alpha_q(T_i)},\qquad
     V_i(a,q)=U_i(a,q)e^{-iaG_i}.
$$
$U_i$ 有真实局部酉代表至 $\doteq$ 的精度，支在稍大的 $W_i$ 内；$V_i$ 同样有代表，支在稍小的 $U_i$ 外。伴随可用同一酉的伴随。所有扩大与缩小均可保留层间及与 $U,W$ 间的严格余量。

先说明 $\alpha_q(T_i),\alpha_q(S_i)$ 各自有本侧真实自伴代表，范数至多 $C R$，误差为 $\doteq$，可依 $q$ 连续选择。取较小的固定原格能带作为输入及一份大些的固定原格能带作为中间上限。由[分块尾 (1)](nested.md#结论)，从输入带到中间上限外范数至多 $C e^{-cR^\nu}$。两端主支动量在这些带上都可先取得任意小。

空间平移按[整步 Fourier 展开](tilt.md#动量的高端与整步平移)，用在所测动量差上恒一的实偶 Gevrey 窗，格点 $k$ 的系数为实，绝对值至多
$C e^{-c|k-R q_{\rm sp}|^\nu}$。取 $d$ 足够小，丢掉超出余量一半的位移只付伸缩指数小误差。故只须处理整步平移后的比较算子的时间作用。

对其中一份记为 $D$，其真实代表为 $\widetilde D$。取在零附近恒一的固定窄原格转移窗 $f$。在小原始带的输入上
$$
                \widetilde D_f\doteq D_f\doteq D .
$$
前者由真实代表误差且时间酉保持输入带，后者由分块尾。因两份的转移宽度或带外尾，同一输入端上实际时间与高端有界的时间作用相同至伸缩指数小。取[真实局部时间酉](../modular/flow.md#结论) $Z(u)$，时间参数足够小，则
$$
                \alpha_{(u,0)}(D)\doteq
                     Z(u)\widetilde D_f Z(u)^*
                          \doteq Z(u)\widetilde D Z(u)^* .
$$
第一步用引文低转移的输入估计，第二步用 $Z(u)^*$ 的[能带尾](../modular/flow.md#把生成元本身放进矩形)及 $\widetilde D_f-\widetilde D$ 的小带估计。

对外侧可以取[两份正能量](../modular/clip.md)的外侧时间酉。说明两侧交换的用法。按[平滑与能量转移](../modular/flow.md#平滑与能量转移)，要对外侧 $\widetilde D_f$ 建立作用方程，只需内侧生成元与 $\alpha_{(u,0)}(\widetilde D_f)$ 的小带交换。将时间移回零，正是带辅助的[矩形交换](../intersect/separate.md#低转移算子的局部代表)，因为 $\widetilde D_f$ 的原格转移紧支于低频，$u$ 在固定小段。对输出端撤去投影仍用各自的转移尾和两份能量之和。随后沿局部酉积分的论证不变。对同一侧所有留下的格步位移可共用一份稍扩大的区域及时间酉。这就给出所需的连续自伴代表。

对 $U_i$ 直接在指数中用该代表。由[能量尾 (6)](pressure.md#比较全谱与频带)，$e^{ia\alpha_q(T_i)}$ 在固定小时间内把足够小的固定原始带映入预定的稍大原始带，模去伸缩指数小的误差。$q$ 不影响分块尾。故 Duhamel 公式给 $\doteq$。对 $V_i$ 则用右乘方程
$$
          \partial_a V_i(a,q)
                =-iV_i(a,q)\alpha_{q+a n_i}(G_i-T_i).
$$
把右端生成元换成外侧 $\alpha_{q+a n_i}(S_i)-bpI$ 的本侧自伴代表，得到所求外侧酉。
确实，比较两个解时将真实解乘比较解的伴随再微分，生成元差的输入只用比较解的伴随，其带外尾由 $V_i$ 的显式乘积得到。乘回比较解时再缩一次输入带。各处对伴随同样处理。下文出现固定长度的这些乘积时，从左往右逐一替换即可，最右仍为比较解的乘积，只需按乘积长度预留中间带。

## 位置的补偿

若 $i<j$，$V_j(b,p)$ 的真实代表与 $U_i(a,q)$ 的真实代表支撑不交。因此
$$
        U_j(b,p)\,U_i(a,q-bn_j)\doteq U_i(a,q)\,U_j(b,p).           \tag{1}
$$
这由 $V_j(b,p)=U_j(b,p)e^{-ibG_j}$ 及总平移的群律直接得到。这里 $p$ 在 (1) 中只作三维位移参数。

在 $L^2(\mathbb R^{3m},dq)\otimes\mathcal H$ 上，以 $q=(q_1,\ldots,q_m)$ 作独立坐标，$D_j=i\nabla_{q_j}$。定义
$$
 \begin{aligned}
       (\mathcal U_i(a)\Psi)(q)
           &=U_i(a,q_i)\Psi(q-a c_i),\\
                  (c_i)_j&=\mathbf1_{j<i}\,n_i,\qquad
       \mathcal G=G+\sum_j D_j .
 \end{aligned}
$$
每个 $\mathcal U_i$ 是酉群，且与 $\mathcal G$ 的三个分量严格强交换。事实上 $\exp(i z\cdot\mathcal G)$ 同时把所有 $q_j$ 减去 $z$，还在值域乘全局平移酉，两份平移抵消。

令 $\mathcal U(u)=\mathcal U_1(u_1)\cdots\mathcal U_m(u_m)$。取 $d_*>0$ 充分小，使 $|q_i|,|u_i|\le d_*$ 时，以下重排的全部位移仍在前节的小段。对 $q$ 支在该小盒的输入，取 $|u_i|,|v_i'|\le 2d_*$，有
$$
      \mathcal U(u)\mathcal U(v')\doteq\mathcal U(u+v'),\qquad
      \mathcal U(u)^*\mathcal U(v')\doteq\mathcal U(v'-u).            \tag{2}
$$
此处 $\doteq$ 只限物理能量端，允许输入任意依赖 $q$。因为相邻换序正是 (1)，且每个词只含固定有限个因子，平移本身在 $L^2$ 上等距，所有误差对坐标一致。对任意排列与所需的单个逆元也可这样使用。

## 零总位移

若 $\sum_i u_i n_i=0$，则 $\mathcal U(u)$ 在小盒的输入上有内外两套代表。先写精确等式
$$
       (\mathcal U(u)\Psi)(q)
         = \left(\prod_{i=1}^m U_i(u_i,q_i)\right)
               \Psi\big(q-\sum_i u_i c_i\big).
$$
乘积按从左到右的递增次序书写，左侧因子不改变其右侧因子所读的坐标。再用 $U_i=V_i e^{iu_iG_i}$，将总平移都移至最右，正好抵消，得到
$$
       \prod_{i=1}^m U_i(u_i,q_i)
                =\prod_{i=1}^m V_i\left(u_i,
                                     q_i+\sum_{j<i}u_j n_j\right).
                                                                        \tag{3}
$$
在 (3) 左右分别取前述真实代表，给出对应的两套支撑。令 $J_g\psi=g\otimes\psi$，其中 $g$ 为固定小盒内的 $L^2$ 单位向量。因此 $J_g^*\mathcal U(u)J_g$ 及其伴随有范数至多一的真实算子代表，按 $\doteq$ 同时逼近，内侧用 $W$ 的一枚严格内矩形，外侧用严格含有 $U$ 的矩形的补部。坐标积分的系数一阶范数至多一，两套代表均可连续依赖于 $u$。伴随在小盒输入上只多一次平移，预留余量即可。
