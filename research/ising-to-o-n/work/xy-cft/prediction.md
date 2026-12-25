# 一个外小球的预测与伸缩导数

**条件定理，研究推导待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$ 取一份伸缩协变磁场极限，分量协方差 $\delta_{ij}|x-y|^{-2\Delta}$，无接触项，$1/2<\Delta<1$。下面用一项有限磁窗的二次型估计推出全部磁矩共形。无需真球壳分隔、条件核的紧性、柱曲率界或任意精度的局域屏蔽。**所需估计尚未从模型取得。**

关键是把[有界交换差商的证明](virial/blowup.md)放到对球外的预测所张成的空间。径向转移在此自动满足半群律，球面磁迹仍可作乘法。反向词无须是真接缝上给出的条件期望。

## 格点读数

令 $\mathcal A,\mathcal B$ 分别是单位开球及 $\{|x|>1\}$ 内的真磁记录。选一个闭包在球外的非空小开球 $D$，大小和位置固定。$u,v$ 取支在 $D$ 内的实磁窗多项式，包括有限线性组合。以 $U_t$ 记场的对数伸缩，磁窗按
$$
              f_t(x)=e^{(\Delta-3)t} f(e^{-t}x)
$$
变化，令 $\dot v=\partial_t U_t v|_0$。即对每一条腿依次以 $(\Delta-3)f-x\cdot\nabla f$ 替换并求和。磁矩上盖给出二阶范数可微性。

取实二次型
$$
 \begin{aligned}
   Q(u,u)&=\sup_F \{2 E[uF]-E[F^2]\},\\
   Q(u,v)&=\tfrac14(Q(u+v,u+v)-Q(u-v,u-v)),
 \end{aligned}                                                       \tag{1}
$$
$F$ 取支在单位开球的任意实磁窗多项式。每一项都是正欧氏距离下或平滑窗上的格点磁矩极限。先固定窗和次数取格距极限，再扩大有限表。对一张表只需普通最小二乘，Gram 矩阵奇异时可先加 $\epsilon I$ 再撤去。用[磁窗次高斯矩](../os/field.md)及有限维多项式稠密性，
$$
         Q(u,v)=\langle Ku,Kv\rangle,\qquad
             K v=E[v\mid\mathcal A],\quad v\in L^2(\mathcal B).
$$

充分条件为存在有限 $C$ 使
$$
 \boxed{\qquad
    |Q(u,\dot v)-Q(\dot u,v)|
               \le C\sqrt{Q(u,u)Q(v,v)}\qquad (u,v\text{ 支在 }D).
       \qquad}                                                      \tag{2}
$$
常数不随窗、次数和线性组合变化。只测这一阶反对称部分，未假定它为零。若结合[全格距定标](normalization.md)，可用原格二点比值的极限给 $\Delta$。

## 预测空间上的转移

作复化，取
$$
      \mathcal H=\overline{K L^2(\mathcal B)}
                           \ \subset L^2(\mathcal A),\qquad
      T_t=P_{\mathcal A}U_t\big|_{\mathcal H},\quad t\ge0 .
$$
$P_{\mathcal A}$ 表条件期望。因为 $U_t P_{\mathcal A}U_{-t}$ 是至半径 $e^t$ 球内记录的投影，有
$$
          P_{\mathcal A} U_t P_{\mathcal A}=P_{\mathcal A}U_t,\qquad
                           T_t Kv=K U_t v .                          \tag{3}
$$
第二式中 $U_t v$ 仍在外部。故 $\mathcal H$ 不变，$T$ 是强连续收缩半群。真空 $1$ 在其中且被 $T_t,T_t^*$ 固定。球面迹由两侧同时读取，因为平滑面测试可以从任一侧按二阶范数逼近，所需切向可积性正是 $2\Delta<2$。故任一有界球面迹读数 $Y$ 给
$$
                      Y Kv=K(Yv) .
$$
乘法 $M_Y$ 保持 $\mathcal H$，其伴随为 $M_{\overline Y}$。没有把 $\mathcal H$ 当成某个事件域的全部平方可积函数。

写 $L$ 为 $T$ 的生成元。$D$ 内多项式的预测落在 $\operatorname{Dom}L$，且 $L Kv=K\dot v$。这些预测构成生成元的核，即在图范数中稠密。先对任意 $D'\Subset D$ 小开球，$D'$ 内多项式的预测在 $\mathcal H$ 稠密。因为与之正交的内球二阶变量由[凸集外部延拓](locality/exterior.md#二阶输入)与整个外部正交。取 $\eta>0$ 小到 $0\le t\le\eta$ 时 $e^tD'\subset D$。平均算子
$$
            J_\eta x=\eta^{-1}\int_0^\eta T_t x\,dt,\qquad
            L J_\eta x=(T_\eta x-x)/\eta
$$
从 $\mathcal H$ 连续映到图范数空间。若 $x\in\operatorname{Dom}L$，则 $J_\eta x\to x$ 于该范数。固定 $\eta$ 后先以 $D'$ 内预测逼近 $x$，再对各个预测的平均取 Riemann 和。由于该预测本身在生成元定义域，半群轨道在图范数连续，所以可按同一范数取和。由 (3) 每一项都来自 $D$ 内。得证。

由 (2) 在整个生成元定义域有
$$
          |\langle x,L y\rangle-\langle L x,y\rangle|
                                      \le C\|x\|\|y\|.
$$
实双线性型的算子界在复化下保持。对 $\langle T_{h-t}x,T_t y\rangle$ 在 $0\le t\le h$ 积分导数，再取稠密极限，得
$$
                            \|T_h-T_h^*\|\le Ch .                    \tag{4}
$$

## 不用条件独立的切口

用[角点放大中的球面词](virial/blowup.md#平面词和球面词)。把若干球面依对数半径排序，相邻间隙为 $t_1,\ldots,t_{m-1}\ge0$，各层乘子在单位球上的代表为 $Y_1,\ldots,Y_m$。由 (3) 和同层乘法，
$$
 E\prod_j U_{t_1+\dots+t_{j-1}}Y_j
       =\langle 1,M_{Y_1}T_{t_1}M_{Y_2}\cdots T_{t_{m-1}}M_{Y_m}1\rangle . \tag{5}
$$
先将最左层移至零，投影全部右层到单位球内，再逐层迭代。每个右端预测都属于 $\mathcal H$。这只是嵌套投影的恒等式。

非负时间词 $F$ 在角尺度 $s$ 的正向向量 $v_s^+(F)$ 是整个正向词对 $\mathcal A$ 的条件期望，即 (5) 从右至左作用在 $1$ 上，并从最早一层走到时间零。**定义** $v_s^-(F)$ 为同一表达中每个 $T_t$ 换成 $T_t^*$，乘子不改。由 (5) 移动伴随立即有
$$
               \langle v_s^-(F),v_s^+(G)\rangle
                              = E[\overline{F_s^-}G_s^+] .          \tag{6}
$$
对有界层乘子，(4) 和有限次望远镜给 $\|v_s^+-v_s^-\|_2\le C_F s$。所以 (6) 在放大极限给正向向量间的平面反射内积，允许任意固定份数的相互远离角点。这正是[取平面插入](virial/blowup.md#正反向投影变成同一个平面向量)所用的两个结论。

再把每个时间间隙分成等小步，按从左到右次序把正向转移换为伴随。由 (5)，切口两侧向量在把左侧移出内积后**都是正向预测**。它们的二阶范数和连续性直接受原球面词控制。由 (4) 提取每个张量幂上范数同受 $C$ 控制的插入，余下 [Riemann 和与张量加法公式](virial/blowup.md#一阶响应作为插入)逐字适用。若复化指数参数，先将各层乘子截断，切口两侧正向预测的二阶范数均由原词的二阶范数控制，按统一指数矩撤截断。因此正规族步骤不需要 $T_t^*$ 在其它阶范数收缩。

[张量幂消去](virial/tensor.md)或[实时间酉词消去](coboundary/unitary.md)使一阶几何响应为零，由[特殊共形缺损的有限层检测](virial/step.md#有限层的非零信号)即得全部磁矩共形。(2) 只是充分条件。即便磁矩已经反演协变，普通条件期望定义的预测内积也未必就是反射内积。
