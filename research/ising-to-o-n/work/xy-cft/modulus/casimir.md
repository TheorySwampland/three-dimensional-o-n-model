# 物理根总差的共形 Casimir 方程

**固定共形聚点上的局部推导，待复核。** 用[同外场的根总差](../weakform/path.md#同外磁场上的总改字费)。不要求根方向本身有势。先取光滑的单格核，对重块所得的极限核没有直接使用这一光滑性。

## 记号和结论

在三维共形磁场 $P$ 上取严格正的概率核 $T$，给定磁场后逐格独立。$T$ 是本格若干光滑紧支磁窗的光滑函数，单项概率有共同正下界，各固定阶导数至多多项式增长。整格字母律为 $q_T$，给定场取字母平均记为 $\mathcal U$。设根改写费 $h_c$ 不读根，参考字母 $a_0$ 的费用为零，平移复制后的有限改写闭路和为零。取 $h\in\mathcal S_p(q_T)$，某个 $p>1$，即具[全部多项式层权](../relative/graded.md#按阶的空间)。

对两份在固定有界盒外相同的场 $\Phi,\Phi'$，各边缘由 $C_0 P$ 上盖，记
$$
    f(\Phi,\Phi')=\mathcal H_T h(\Phi,\Phi'),\qquad
    \mathcal I H(\Phi,\Phi')=\int_{\mathbb R^3}
                      [H(\tau_x\Phi)-H(\tau_x\Phi')]\,dx .
$$
前者是总改字费关于私有数及单位格相位的平均，后者为[普通物理势的总差](../weakform/phase.md#物理测试与相位)，$\tau_x\Phi$ 在 $y$ 处读 $\Phi(y+x)$。两者对同时平移不变。

给定共形变换 $g$，按磁窗推前置 $\Phi^g(x)=\lambda_g(x)^\Delta\Phi(gx)$，$\lambda_g$ 为局部长度比例。对 $V(\Phi^g)$ 沿
$$
            e_i,\qquad x,\qquad x_i e_j-x_j e_i,\qquad 2x_i x-|x|^2 e_i
$$
微分，所得算子依次为 $P_i,D,M_{ij},K_i$。对两场同时作用也用该记号。则有普通物理势 $H$ 使
$$
 \boxed{\quad
    (D^2+3D-\sum_{i<j}M_{ij}^2) f = C f = \mathcal I H,\qquad
     C=D^2-\sum_{i<j}M_{ij}^2
                     -\tfrac12\sum_i(P_i K_i+K_i P_i).
       \quad}                                                       \tag{1}
$$
$H$ 可分解为支在物理盒 $Q_r$ 的局部层，各固定阶旋转及伸缩导数的全部多项式层权在任意 $1<s<p$ 的 $L^s(P)$ 中有限。每个固定的输出界只需 $h$ 的一个有限层权，且为线性费用。对 $f$ 的各固定阶微分也在每个给定配对的 $L^s$ 中成立。这里不预设整个旋转群保持 $h,T$。

## 有限改写与光滑性

对恒等变换附近的 $g$，共同改动域在原像下仍在一只固定盒内。故可选有限格集 $\Lambda$ 使对每个单位相位 $x$，凡 $j\notin\Lambda$，两场的第 $j$ 个字母概率及其导数相同。特殊共形变换的极点不影响这一点。可先对避开极点的磁窗使用共同外部，再用二阶逼近去掉单点。记 $B_\Lambda(A)$ 为从 $\Lambda$ 内全参考字母写到 $A_\Lambda$ 的总费，盒外取 $A_{\Lambda^c}$。有限改写的测度代价由单点下界控制，故按固定路径求和有 $B_\Lambda\in\mathcal S_p(q_T)$，费用暂可依赖 $\Lambda$。由闭路条件，
$$
 f(\Phi^g,(\Phi')^g)=
 \int_{[-1/2,1/2]^3}
         [(\mathcal U B_\Lambda)(\tau_x\Phi^g)
               -(\mathcal U B_\Lambda)(\tau_x(\Phi')^g)]\,dx .      \tag{2}
$$
确实两份表在盒外共用私有数，插入共同的参考内部再分别取平均即可。

对支在 $B_r$ 的字母柱 $V$，$\mathcal U V$ 的每个固定生成元词的 $s$ 阶范数至多为 $C(1+r)^m\|V\|_p$，$s<p$。逐位微分概率乘积，公共下界允许除回原概率，各固定阶的导数比只需本格内有限组磁窗，系数按格坐标至多多项式增长。由 Wick 矩界、Hölder 及位置计数得估计，平移一格以内不改变上界。对 $V\in\mathcal S_p$ 按层求和，在每个固定微分阶均有柱逼近极限。每一单参数群在普通 $L^s$ 强连续，先用光滑磁窗的二阶连续性及有界连续柱稠密性，再用场律保测。故可先对柱沿流积分，再换极限，逐阶认同强导数。无需所有柱支撑在特殊共形运动下有共同的避极点参数半径。按两边缘的上盖，在 (2) 中也可如此微分。

## 系数只用相对位置

按上述作用约定，$[P_i,K_j]=-2\delta_{ij}D+2M_{ij}$，$[D,P_i]=P_i$，$M_{ji}=-M_{ij}$。直接代入得 $[P_i,C]=0$。也可把所有生成元在 $x\mapsto x+y$ 下展开，二次项、一次项分别消去。$C$ 还与旋转、伸缩交换。故 (2) 的 $C$ 微分可以穿过 $\tau_x$。对乘积定义
$$
         [V,W]_C=(DV)(DW)-\sum_{i<j}(M_{ij}V)(M_{ij}W)
              -\tfrac12\sum_i\big((P_iV)(K_iW)+(K_iV)(P_iW)\big).
$$
于是 $C(VW)=(CV)W+V(CW)+2[V,W]_C$，双线性项也与共同平移交换。记 $T_{j,c}=\tau_j T_c$，字母 $j$ 改为 $c$ 减去改为 $a_0$ 记作 $\nabla_{j,c}$。有
$$
 \begin{split}
        C\mathcal U V
          ={}&\sum_{j,c}(CT_{j,c})\,\mathcal U(\nabla_{j,c}V)\\
             &+\sum_{j\ne k,\ c,d}
                [T_{j,c},T_{k,d}]_C\,
                             \mathcal U(\nabla_{j,c}\nabla_{k,d} V).
 \end{split}                                                        \tag{3}
$$
这是对有限乘积的公式。一次或二次的微分在字母方向的和为零，故可以用参考字母差。双和按有序对计。对 $\mathcal S_p$ 中的 $V$ 按上述柱逼近和绝对可和上界传递。特别
$[T_{j,c},T_{k,d}]_C=\tau_j [T_{0,c},T_{k-j,d}]_C$，其任意固定矩至多按 $1+|k-j|$ 多项式增长，不含 $j$ 的单独增长。

## 得到真正的势

在 (3) 取 $V=B_\Lambda$，记 $A^\circ$ 为 $\Lambda$ 内补参考字母的表。闭路相容性给
$$
 \begin{aligned}
     \nabla_{j,c} B_\Lambda(A)
       &=(\tau_j h_c)(A)
                  -\mathbf1_{j\notin\Lambda}(\tau_j h_c)(A^\circ),\\
     \nabla_{k,d}\nabla_{j,c} B_\Lambda(A)
       &=\nabla_{k,d}\tau_j h_c(A)-
          \mathbf1_{j,k\notin\Lambda}(\nabla_{k,d}\tau_j h_c)(A^\circ)
                                                   \quad(j\ne k).
 \end{aligned}
$$
两式中含 $A^\circ$ 的项必须先在 (2) 的两场之差中消去。它们只读两份相同的盒外核及其导数。第一项留下单点和，第二项留下含一次远处差的和。按 $j$ 的位置合并并积分相位，恰得 $\mathcal I H$，其中
$$
   \boxed{\quad
     H=\sum_c (CT_c)\,\mathcal U h_c
       +\sum_{l\ne0,c,d}
                   [T_c,T_{l,d}]_C\,\mathcal U(\nabla_{l,d}h_c).
          \quad}                                                    \tag{4}
$$
对 $h_c$ 的第 $r$ 层，只需 $|l|_\infty\le r$。每项的物理支撑在 $Q_{r+C}$，多项式个数、系数和导数均可由层权吸收。取总差又只在支撑碰到改动盒时有贡献，多付 $C_\Lambda(1+r)^3$。故上面重排对每个配对均绝对收敛，且 (4) 自身与所选盒和配对无关。这里用到的是 $C$ 消去了单个中心的权，故得到普通平移势。

最后 $P_i f=0$ 由相位平均的平移不变性。于是 $P_i K_i f=-2Df$、$K_iP_i f=0$，给 (1)。对 $g(x)=e^t R x$，将两场换成 $\Phi^g,(\Phi')^g$ 后，右边可写为 $\mathcal I(e^{-3t} H(\,\cdot\,^g))$。
