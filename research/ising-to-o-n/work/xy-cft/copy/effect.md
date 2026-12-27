# 磁局域正效果在径向低能上的一致绝对连续

**研究推导，待复核。** 下文各场都是三维临界自由 XY 的[伸缩不动聚点](../surplus/rigid.md)，故磁场全阶共形。结论不要求 W、相同场律或相同标度维数。用 $D$ 表径向能量，$H$ 表物理时间能量，$M$ 为[磁窗局域网](../fixed/entire.md)。本页只在磁空间上工作。两空间的识别取[半空间到球的图](../coboundary/radial.md#球内升降与块正性)。

## 结论

固定任一有界双锥 $O$ 和 $L<\infty$。令 $E_L=\mathbf1_{[0,L]}(D)$。则
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}
   \sup_{P,\ 0\le A\le1,\ A\in M_P(O),\ \omega_P(A)\le\epsilon}
            \|E_L A E_L\|=0 .
       \quad}                                                       \tag{1}
$$
允许把 $A$ 取为任一固定有界等时片上的[磁场芽](../fixed/sheet.md)事件指示乘子。由此 $O$ 中的有界磁局域算子只要在真空上趋零，就在每个径向有限带上一致强趋零。此处用 (1) 检验 $A^*A$。

## 小片输入

取时间零小方片半边长 $r$，内接开双锥 $O_r=\{|t|+|x|<r\}$。使用[原格小窗与低能态](../twoleg/positive.md)的推论
$$
 \sup_{0\le B\le 1,\ B\in M_P(O_r)}
     \big(\langle v,Bv\rangle-4\omega_P(B)\big)
             \le \eta_L(r),\qquad
         \|v\|=1,\quad v\in E_L,\quad \eta_L(r)\longrightarrow0.     \tag{2}
$$
常数统一于 $P$，可把 $r$ 换成固定倍数。说明传递。球反演 $\mathcal I$ 共轭 $H$ 给 $C=\mathcal I H\mathcal I$，在有限带上 $H+C=2D$，故 $\langle v,Hv\rangle\le2L$。按[整面的嵌入](../fixed/sheet.md#整面与局部记录)及[原格时间演化](../cofinal/family.md#一个共同的嵌入)可用格面单位向量列实现 $v$，格距 $1/N$ 下具有
$\langle v_N,N(1-T_N)v_N\rangle\le 2L+1$，$T_N$ 为首值一的真层转移。具体先用物理能量连续紧截断，再放开截点对角选取，截断下 $N(1-T_N)$ 的矩收敛。对于 $B$ 可先强实现酉 $2B-1+2i\sqrt{B(1-B)}$，再取实部加一除二。[实时间磁酉](../fixed/entire.md#估计与结论)保证原格支撑可放在半边长 $2r$ 的方片。先取格距极限，再送 $r$ 小，正是 (2)。实际只需第一项有 $\eta_L(r)$ 及真空项乘任一固定常数。

## 图内的两个正时间

在靠近原点的固定实时间图中，令 $S_a$ 为物理伸缩 $x\mapsto ax$ 的酉。以下只用
$$
        e^{itH},\qquad e^{isC},\qquad S_a,\qquad
        e^{i\tau D}.
$$
这四种酉统一地将径向有限带送到径向能量尾紧的向量，参数在紧段可统一，$a$ 在正半轴紧段。给出所需的群律和定义域依据。

在[截能生成元](../stress/radial.md#截能生成元)上，沿图的极轴取升降算子 $P_+,P_-$，按[球内坐标](../coboundary/radial.md#球内升降与块正性)有
$$
      H=D+(P_++P_-)/2,\qquad C=D-(P_++P_-)/2,\qquad
                A_0=(P_--P_+)/2 ,
$$
其中 $S_a=e^{(\log a) A_0}$。取升降算子的共同符号使三式成立。由 $[P_-,P_+]=2D$ 得
$$
        [iH,iC]=-2 A_0,\qquad [A_0,iH]=iH,\qquad [A_0,iC]=-iC .
$$
有限带上各词有 $c^k\prod_{j=1}^k(L+j+1)$ 的范数上盖，且每次至多升一。故在恒等元附近，真实酉乘积的 Taylor 展开在每个有限带向量上收敛，收敛小邻域可统一选取。每个局部群律可逐次数检查，正是上三式对应的矩阵
$$
        iH\leftrightarrow
            \begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
        iC\leftrightarrow
            \begin{pmatrix}0&0\\-1&0\end{pmatrix},\qquad
        A_0\leftrightarrow
            \tfrac12\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

具体地，局部乘积恒等式可将一路径的右对数导数展开为各生成元在前面各因子的伴随作用之和，按交换子逐项比较，再由零点值及 Taylor 递推识别原式。这给
$$
 e^{i\tau D}=e^{i\tan(\tau/4)H}
             e^{i\sin(\tau/2) C}e^{i\tan(\tau/4)H}                \tag{3}
$$
在零附近成立。$S_a$ 也由两种正时间的实参数有限乘积得到。事实上上、下三角剪切的交换子方向给对角方向，可取短的三段乘积 $e^{itH}e^{isC}e^{iuH}$，在 $s\ne0$ 充分小时三个偏导独立。右乘该点的逆得到恒等元邻域坐标，用分段伸缩即可。统一尾紧及强连续先由小参数 Taylor 逼近，再分成固定有限段依次逼近。

只需局部协变。若 $O$ 的闭包与反演极锥严格类空，则 $e^{isC}$ 对支撑在其中的磁窗，充分小的 $s$ 下按反演、时间平移、反演搬动。见[实时间换图](../coboundary/radial.md#所用实时间换图)，其管域证明对紧含于这份图的点表同样适用，实时间按比例缩至零仍严格类空。向量式给算子式时，在同一开图内用有序词作用真空。这些 Gevrey 词给各磁窗的整向量核心，实解析换图保留 Gevrey 阶，逆变换给反向包含。故也可对任意磁局域收缩应用。由 (3) 同样得到小径向实时间的支撑控制。

对有界面芽乘子，先选一只严格包住支撑的圆盘。以其边界一点为极点的[双锥到楔](../coboundary/radial.md#单位双锥到楔)把乘子送到时零半面内的有界芽乘子。因为是保持反射面的欧氏换图，在 $L^2$ 面芽上按坐标推前。该半面内的局部芽乘子属于相应磁楔代数，见[面芽的真角实现](../fixed/sheet.md#一只矩形内的面芽与真角)和[半面压缩 (2)](../pulserow/convex.md#每个方向的同一提升)，必要时可在原变换中令所得半面为坐标半面。逆图将开楔的全部紧内磁窗送回开双锥，故乘子属于该磁双锥代数。

## 小片稀有输出的闭线性包

取任意 $P_j$ 及任一自由超滤，取磁空间的整个 Hilbert 超积 $\mathcal T$。令
$$
        \mathcal K=\overline{\bigcup_{L<\infty}
                               \prod_{\mathscr U} E_{L,j}\mathcal H_j},
                 \qquad P_{\rm f}=\operatorname{proj}_{\mathcal K}.
$$
上节保证四类酉约化 $\mathcal K$，在此空间上均强连续，两种正时间在此仍有非负谱。后一点可将任一光滑频率截止先在有限带向量上用紧时段 Riemann 和传过超积，再用时间积分尾及稠密性。径向有限带截断不要求事先在场间连续。

对一片小双锥 $O_r$，取所有 $0\le B_j\le1$、$B_j\in M_{P_j}(O_r)$、$\omega_j(B_j)\to_{\mathscr U}0$ 的超积算子，在**整个** $\mathcal T$ 上将它们的像合取闭线性包 $\mathcal L_r$。则 (2) 给
$$
         \|\operatorname{proj}_{\mathcal L_r} v\|^2\le\eta_L(r)
           \quad(v\in\prod_{\mathscr U} E_{L,j}\mathcal H_j,\,
                  \|v\|=1).                                       \tag{4}
$$
事实上，取任意有限多个这样的 $B_j$，令其和为 $F_j$。对固定 $\delta>0$，$\mathbf1_{[\delta,\infty)}(F_j)$ 仍为真空稀有局域投影，故可用 (2)。也可用 $F_j(F_j+\delta)^{-1}$ 并令 $\delta\downarrow0$，即得和的支撑投影的上界。其像恰是有限多个像之和的闭包。对有限表取上确界即可。这里若先把 $B_j$ 压到 $\mathcal K$ 再取支撑，就不能直接使用 (2)。

## 从缩小后的开段返回原位

固定 $A_j$ 如 (1)，$\omega_j(A_j)\to_{\mathscr U}0$，取 $w=[A_j v_j]$，$\|v_j\|\le1$。先作固定空间平移，将 $O$ 移至与原点极锥严格类空的有界双锥。空间平移也约化 $\mathcal K$，可用同一有限带估计，或以球内其它方向的生成元计算。以下只需对移后的 $w$ 证明 $P_{\rm f}w=0$。

将 $O$ 用 $S_a$ 缩入 $O_r$ 并留严格余量，仍离极锥有正距。对任意给定长度的词
$$
       V(t)=e^{it_1H}e^{it_2 C}\cdots
$$
可在实参数零点附近取开盒，使 $e^{i\tau D}V(t)S_a$ 在 $|\tau|$ 足够小时仍把整个局域代数搬入 $M(O_r)$。参数范围只依赖几何及词长。声称对这开盒内的 $t$，
$$
                         V(t)S_a P_{\rm f} w\in\mathcal L_r .       \tag{5}
$$
确实，在 $j$ 层先对 $\tau$ 作积分，取支在所给区间内的光滑概率核 $f$，得到
$$
             w_{f,j}=\int f(\tau)e^{i\tau D_j} V_j(t) S_{a,j} w_j\,
                                d\tau .
$$
它的超积属于 $\mathcal L_r$。对每个 $j$ 可用 $m$ 枚独立样本的平均使二阶误差至多 $1/m$，选一份实际表即可。参数允许随 $j$ 改变，每项仍为一枚小片真空稀有正效果作用在相同搬动下的某个单位球向量上。另一方面 $f$ 的 Fourier 尾使该超积属于 $\mathcal K$。与任意径向有限带向量配对，时间作用可移到该向量并统一用 Riemann 和逼近，所以它在 $\mathcal K$ 中等于
$$
            \int f(\tau)e^{i\tau D} V(t) S_a P_{\rm f} w\,d\tau .
$$
将核缩到零即得 (5)。没有把任意高能列上的逐点实时间作用当成强连续群。

用 $\mathcal L_r^\perp$ 中任意向量配对 (5)，因为被配的向量在 $\mathcal K$ 中，可将测试投到 $\mathcal K$。按第一个实参数取非负谱的半平面解析延拓，零边值的开区间迫使整轴为零。依次对剩余各实参数作同样处理，得 (5) 对这条词的一切实参数成立。取表示 $S_a^{-1}$ 的有限词，得 $P_{\rm f}w\in\mathcal L_r$。对任意小 $r$ 使用 (4) 即得 $P_{\rm f}w=0$。把平移移回。取 $v_j$ 为 (1) 中的低能见证，得到所求结论。
