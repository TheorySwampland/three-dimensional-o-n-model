# 同一对壁中位数夹住真实平面振幅及正转移的两向系数

**原格研究推导，待复核。** 接[同一时刻的两个中位数](quantile.md)，固定选出的单位及真实样本。$F=F_1,G=G_1$，$\mu=F G\,dP$，$M,N$ 分别为中心端、远点端的中位数尺度，$\gamma=\rho/2$。本文的 $G$ 是一枚荷的远点探针，不是物理群。

## 壁上的概率及实际正坐标

有固定的 $C,K_0$，使
$$
       A=\{M/K_0\le F\le K_0 M,\ N/K_0\le G\le K_0 N\},
       \qquad
       \liminf\mu(A)>1/2,\qquad P(A)\asymp (MN)^{-1}.
                                                                    \tag{1}
$$
对任意固定的 $K\ge K_0$ 以 $K$ 换 $K_0$，最后的比较常数可依赖 $K$，且舍去的 $\mu$ 质量上极限至多 $C K^{-\alpha}$。这是[两个尾界 (1)](quantile.md#结论)及乘积密度的直接结论。

对相应轨道 $O$，可在[真实两向参数](ray.md#两个实际坐标)的单步精度及有限外行精度取到充分小以后，有
$$
        \boxed{\qquad
           \liminf M\,r_O^+(t)>0,\qquad
           \liminf N\,r_O^-(t)>0 .
               \qquad}                                           \tag{2}
$$
允许在该要求外同时取[正向近半阶](../activation/forward.md#要取的坐标)、[反向近半阶](reverse.md#结论)及[正斜率](slope.md#结论)。$t$ 为本次选中的真实对数格长。下界是对真实坐标，不用全纯读数加一次速度误差来替代。

说明反向。以 $\mathcal N$ 表在真实坐标中的截断长度，$B$ 为截至当前壁的 $\mathcal N$ 步正乘积。将初壁正底和列代入并除以正底分母，得 $V$。有
$$
       P(V)=r_O^-(t),\qquad m(V-w_t)\le\delta,\qquad
                 P(V_-)\le C\kappa^{\mathcal N}.
$$
第一、二项用[单步及一维乘积](ray.md#一维主项的两向乘积)。末项用[反向的正锥下界](ray.md#几乎处处的正性)作用在 $G'=\mathbf1_{\{V<0\}}$，此处的归一化转置行正是 $P(V\,\cdot\,)$。$w_t$ 在 $m$ 意义可用轨道各份正点的等权和逼近，故
$$
       \liminf P[V G\mathbf1_A]\ge
          |O|^{-1/2}\liminf\mu(A)-C\delta>0
$$
对充分小的 $\delta$ 成立。$G\mathbf1_A\le K_0N$，$N\kappa^{\mathcal N}\to0$ 因 $\mathcal N/L\to\infty$，这给 (2) 第二式。

正向以 $\Lambda$ 表从当前壁至很远的归一行，满足
$$
        \Lambda1=r_O^+(t),\qquad
          \|\Lambda-l_t^e\|\le\delta,\qquad
         \Lambda U\ge-C\kappa^{\mathcal N}m(U)
                           \quad(U\ge0\ \text{且不变}).
$$
将 $F\mathbf1_A$ 作群平均 $U$，$m(U)\le C,\ 0\le U\le K_0M$。当前有限外行在 $m$ 单位球上以任意小的固定误差读出轨道正底和。这一行在迭代极限可按[单荷底层配对](../pairball/mix.md#在任一子事件上只留同一物理荷)读取。准确地，对 $F\mathbf1_A$ 本身所留底系数为 $\lim\mu(A)$，其余轨道分量为零，作群平均后在轨道和上的系数即 $|O|^{-1/2}\lim\mu(A)$。因此 $\liminf\Lambda U>0$。把正锥式用在 $K_0 M-U$ 得 (2) 第一式。

## 在整面真正使用两个边界

对 $\chi$ 对应的平面物理荷及其共轭，任意 $h$ 和任意整面真实二阶强代表 $[h']=h$ 都有
$$
 \boxed{\qquad
    \lim_{K\to\infty}\limsup
          P_\Pi\!\left[|h'|^2
            \mathbf1_{\{|h'|<N/K\ {\rm 或}\ |h'|>K M\}}\right]=0 .
           \qquad}                                                 \tag{3}
$$
特别 $N\le C M$，但尚未由此推出 $M\le C N$。与[整面半阶 (1)](level.md#结论)相比，这里保留中位数本身，即使两者之比仅为次幂亦有意义。

先在负侧固定大热距 $H$，在半宽一壁放 $F$，取相应热向量 $h_0=(2H)^{-3}L_H v_{\bar\chi}$。写 $A_K$ 为 (1) 中使用阈值 $K$ 的事件，$U_K=F\mathbf1_{A_K}$。则
$$
 \begin{gathered}
       0\le U_K\le K M,\qquad P(U_K)\le K/N,\\
   \lim_{K\to\infty}\limsup
         \big\|E_P[F-U_K\mid\Pi]\big\|_2=0 .
 \end{gathered}                                                     \tag{4}
$$
第一行第二式严格地可乘 $\mu(1)=1+o(1)$。余项的热向量只在同一物理荷，底系数为 $\lim\mu(A_K^c)$。若第二行不成立，以 $K\to\infty$ 再取一份超滤极限。此时仍是同一磁场，中心输入的 $m$ 有共同上界，且 $0\le F-U_K\le F$。它在[完整物理空间](../pairball/purify.md#结论)中的球面向量非负，只在同一荷内且正底系数为零，由正底严格正即为零。因此整面热向量为零，矛盾。这里任一固定的充分大 $H$ 即可。

在 $\Pi$ 上用 $E_P[U_K\mid\Pi]$，高度至多 $K M$、一阶至多 $2K/N$。由 (4)，$h_0$ 属于[整面截幅空间](../pulse/packet.md#同一荷上的同一份尾) $\mathcal B_{\le M}$。对任一 $[h_0']=h_0$ 及 $c>0$，又有
$$
 \limsup P_\Pi\!\left[|h_0'|^2\mathbf1_{\{|h_0'|\le cN\}}\right]
         \le 2K c+\|h_0\|\,\limsup\|h_0'-E_P[U_K\mid\Pi]\|_2 .
$$
先令 $c\downarrow0$，再令 $K\to\infty$。所以 $h_0$ 在 $\mathcal B_{\le M}$ 中，且正交于由高度 $o(N)$ 的二阶有界代表张成的闭包。这个后者与截幅空间相同地被原面转移及有界角乘子约化，因各自对上确界的作用有界。用[压缩后的逐荷标量性](level.md#送到整个物理荷)，两条结论在整荷成立。低尾若违反 (3)，可逐列选择 $c\downarrow0$ 的截断反例，矛盾。共轭端按反射及取伴随，或以实际对称变换给等价的代表及中位数分布。至于 $N\le C M$，若反向比无界，可在 $N/M\to\infty$ 处使用 (3)，任何固定 $K$ 的所留区间最终为空，与 $h_0\ne0$ 矛盾。

同一固定 $K_0$ 下，(1) 还给
$$
       P[(F\mathbf1_A)^2]\asymp M/N,\qquad
       P[(G\mathbf1_A)^2]\asymp N/M .
$$
内侧平方和外侧平方互为倒数的量级。当 $M/N$ 无界时，即使两端都有严格正的底系数，后者在未传播的真壁上仍可趋零。本文没有把任一方向的 $\mathcal B_{\le M}$ 结论当成真实壁的二阶上盖。
