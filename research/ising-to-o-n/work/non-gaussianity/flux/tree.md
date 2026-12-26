# 在二叉树上逐层扣去报告的真实边缘

**研究推导，待复核。** 采用[有限阶外圈判据](appell.md)的二叉树和全部记号。用[低阶算子合并](../plateau/appell.md#子盒合并)证明该页 (5) 推出 (6)，这里固定二分，每层保留的噪声方差按几何级数递减。只用给定两子圈后的独立性，不需对任何有报告的后验假定估计。总次数不超过 $K$ 的项由 Appell 恒等式全部消去。处理误差时需要对密度求导，所以在每层预留少量独立噪声。

## 低次核

置 $s=\tau/Y$，$0<\tau\le1$。在第 $j$ 层盒 $C$ 的选中位置上取报告，噪声方差为 $v\in[1/2,1]$。记密度和真实边缘为
$$
          T_C(v;q,y)=\phi_v(y-\sqrt s\,q_C),\qquad P_C(v)=\mathbb E T_C(v).
$$
$\phi_v$ 为相应维数、协方差 $vI$ 的中心高斯密度。令 $\mathcal D=-\nabla_y$，考虑可能带号的核
$$
    L_C(v;q,y)=\sum_{k=0}^K\frac{s^{k/2}}{k!}
                      \langle A_k(q_C),\mathcal D^k P_C(v;y)\rangle .
                                                                    \tag{1}
$$
它在 $y$ 上的总质量为一，且 $\mathbb E L_C=P_C$。对任意固定 $k$、确定张量 $a$、可积带号测度 $\mu$，
$$
        \big\|\langle a,\mathcal D^k(\phi_v*\mu)\rangle\big\|_1
                 \le \sqrt{k!}\,v^{-k/2}|a|\,\|\mu\|_1 .            \tag{2}
$$
右端用全变差质量。平移后只需 $\mu$ 为零点质量，除以高斯密度后由 Hermite 等距和 Cauchy 即得。对独立变量上的多个高斯密度同时取导亦适用，合用一个大张量即可。

令帽表示在本盒外圈 $\mathcal S_C$ 上条件化，记
$$
   e_C(v)=\|\widehat T_C(v)-\widehat L_C(v)\|_1,\quad
     a_C(v)=\mathbb E e_C(v),\quad
   \epsilon_j=\sqrt s\, W_j=\sqrt\tau\,2^{-j\delta}.
$$
则按 (2) 和[外圈条件 (5)](appell.md#从预测一次矩升阶)，有
$$
 \begin{aligned}
      \|\widehat L_C(v)-P_C(v)\|_1
           &\le U_C=\sum_{k=1}^K U_{C,k},\quad
                    U_{C,k}=C_K s^{k/2}|H_{C,k}|,\\
      \|U_{C,k}\|_{p_k}&\lesssim\epsilon_j^k,\qquad
                    e_C(v)\le 2+U_C .
 \end{aligned}                                                       \tag{3}
$$
这里 $C_K$ 可统一选定。$U_C$ 大于一的概率至多 $C\epsilon_j^{K+1}$，逐项用 Markov 即可。

## 合并两子盒

令第 $j$ 层的 $B$ 有两个子盒 $C,D$。用同一份噪声方差，在不相交两表上取乘积 $G_B=L_C L_D$，$\bar P_B=\mathbb E G_B$。先有
$$
     d_B(v):=\mathbb E\|\widehat T_B(v)-\widehat G_B(v)\|_1
                 \le 2(a_C(v)+a_D(v))+C\epsilon_j^{K+1}.            \tag{4}
$$
事实上先给出两子圈及父圈。两项分别变成 $\widehat T_C\widehat T_D$ 与 $\widehat L_C\widehat L_D$，帽按各自子圈取。父圈上所需的左边只会更小。乘积逐因子相减，费用至多 $e_C+(1+U_C)e_D$。在 $U_C>1$ 时多出项至多 $U_C(2+U_D)$。对 $U_{C,k}U_{D,l}$，若 $k+l\ge K+1$，直接用二阶 Cauchy。若 $k+l<K+1$，按 $k/(K+1),l/(K+1)$ 和剩余的份额对两因子与事件指示作 Hölder。一次项同理，故尾部的期望为 $O(\epsilon_j^{K+1})$。不需要两圈独立。

## 只剩总次数较大的项

对父盒上的光滑密度 $P$，写
$$
           \mathcal P_B[P]
               =\sum_{k=0}^K\frac{s^{k/2}}{k!}
                     \langle H_{B,k},\mathcal D^k P\rangle .
$$
于是 $\widehat L_B=\mathcal P_B[P_B]$，且
$$
        \mathbb E\|\widehat G_B-\mathcal P_B[\bar P_B]\|_1
                                      \lesssim\epsilon_j^{K+1}.      \tag{5}
$$
证明中暂不计 $s$ 对 $P_C,P_D$ 的影响，只按各导数外的 $\sqrt s$ 计次数。在形式源 $t=(t_C,t_D)$ 上写 $A(C;t_C)$ 为生成函数，严格有
$$
       A(C;t_C)A(D;t_D)
          =A(B;t)\,\mathbb E[A(C;t_C)A(D;t_D)] .
$$
因为两边都是以 $q_B$ 的指数作分子、两子盒独立边缘矩母函数的乘积作分母。对父圈取条件均值，再以 $\sqrt s\,\mathcal D$ 代替 $t$ 作用于 $P_C P_D$。左边每个子盒截到 $K$ 就是 $\widehat G_B$，右边两个子盒同样截断且 $A(B;t)$ 截到 $K$ 就是 $\mathcal P_B[\bar P_B]$。所有总次数不超过 $K$ 的项相等。

左边余项有次数 $k+l>K$，在给定两子圈后张量为 $H_{C,k}\otimes H_{D,l}$。由 (2)、(3) 及 Cauchy，每项费用至多 $C\epsilon_j^{k+l}$。这里和下面零阶的条件张量取一。右边余项还可有父盒的次数 $h$，$h+k+l>K$。除去导数和次数系数，所用张量是
$$
                H_{B,h}\otimes
                 \mathbb E[H_{C,k}\otimes H_{D,l}]
$$
嵌入父盒张量空间的相应坐标，计算导数时只取对称部分。故同样以 (2) 及各自的一阶、二阶矩给 $C\epsilon_j^{h+k+l}$。所有次数固定，得到 (5)。

## 给边缘误差补足导数

取 $\eta_j=c\,2^{-j\delta}$，$c>0$ 使 $\sum_{j\ge0}\eta_j\le1/2$，设 $v_0=1,\ v_{j+1}=v_j-\eta_j$。若 $v\in[v_j,1]$，则
$$
         (P_B-\bar P_B)(v)
            =\phi_{\eta_j}*(P_B-\bar P_B)(v-\eta_j).
$$
因为两个子表对应不相交的噪声，且 (1) 中微分与加独立噪声可交换。差的右端在卷积以前的一阶范数至多 $d_B(v-\eta_j)$。于是
$$
 \begin{aligned}
   \mathbb E\|\mathcal P_B[P_B(v)-\bar P_B(v)]\|_1
      &\le d_B(v)+C_K\sum_{k=1}^K
                   (\epsilon_j/\sqrt{\eta_j})^k\,d_B(v-\eta_j) .
 \end{aligned}
$$
零次项不求导。这里正次项用 (2) 及 $H_{B,k}$ 的期望范数，$C_K$ 也含预测常数。因 $\epsilon_j/\sqrt{\eta_j}\le\sqrt{\tau/c}$，选固定 $\tau$ 足够小，正次项的系数和至多一。

## 总误差

令 $a_j$ 为本层各盒 $a_B(v)$ 在 $v_j\le v\le1$ 的上确界。由 (4)、(5) 与边缘误差，先付一次 $d_B(v)$ 以及零阶和正阶各至多一次，得
$$
                 a_j\le12a_{j+1}+C\epsilon_j^{K+1}.
$$
末盒只有一个点，$a_J\lesssim_K s^{(K+1)/2}\lesssim\epsilon_J^{K+1}$。具体把 $P_C(v;y)=\mathbb E'\phi_v(y-\sqrt s\,q'_C)$ 用独立副本表示，在 (1) 的每一项中对平移展开至总次数 $K$。因 Appell 生成函数乘回矩母函数恰是原指数，得到 $T_C$ 的前 $K$ 次平移项。余项由 $|q_C|\le1$ 和 (2) 估计，且 $W_J\gtrsim1$ 由 $b R^\rho\gtrsim1$。

由 $(K+1)\delta>5$，回传几何级数可和，得 $a_0\lesssim\tau^{(K+1)/2}$。根盒再用一次 (3)，有
$$
        \mathbb E\|\widehat T_I(1)-P_I(1)\|_1\lesssim\sqrt\tau .
$$
较大的 $\tau\le1$ 直接用二作上界并调大常数即可。这完成[外圈判据](appell.md#用分离报告排除四阶亏损趋零)需要的估计。
