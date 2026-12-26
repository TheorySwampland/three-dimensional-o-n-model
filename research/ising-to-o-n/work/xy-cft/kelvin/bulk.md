# 远离杀死区时的真点端和任意指定路径后验

**研究推导，待复核。** 采用[平滑端的偏置集中](lens.md)中三维临界自由 XY 的 $X_R,a_R,D_R$、速率 $V$、末态 $Q$、第一组读数 $A$ 及 (1) 的权重假设。这次初图取原强度的有限自由盒。利用[任意旧路下的触面比较 (4)](../axis/return.md#把旧图翻到另一侧)，可以消去[公共点 (6)](posterior.md#一枚公共端点)在远离杀死区时留下的中间尺度项。

## 结论

有只依赖模型的 $\eta>0$，使 $D_R\le R^\eta$ 时，下列各式一致成立。记 $h=\lceil R^{1-\eta}\rceil$。盒包含 $Q_{(L+10)R}$，读数
$$
            m(Q)=\int b(\gamma)\,d\Pi^Q_{fg}(\gamma),
                        \qquad |b|\le1
$$
在 $Q_{LR}$ 取两枚外端，每枚可为

* 逐点绝对值至多 $R^{-3}$ 的窗，或
* 与 $\operatorname{supp}V$ 相距至少 $4h$ 的格点。

两枚端点都取点时要求互距至少 $4h$。$m$ 允许保留步列、两端及实际时间上的任何有界筛选。则
$$
 \boxed{\quad
      \mathbb E[A(Q)|m(Q)-\mathbb E m(Q)|^2]
               \lesssim_{k,C_0,L} a_R^2 R^{-\eta}\mathbb E A(Q).
 \quad}                                                           \tag{1}
$$
$V$ 的大小不受限制。比如在[倾斜软墙](../axis/tilt.md)选取任一非零极限质量的峰读数作为偏置，第二条桥的端点可以落在墙内距墙 $R^{1-\eta}$ 的一张平行层上，另一枚是光滑体窗。此处的误差是 $a_R$ 单位的绝对误差，并没有除以贴墙二点可能还有的小量。

## 对一组确定的旧路作比较

以下可将固定常数并入 $\lesssim$。记 $\mathcal C=\{R,2R,4R,\ldots\}$，对非负旧时间表 $T\le1$，要求
$$
    |\operatorname{supp}T\cap Q_l|\le C_1 l^\eta X_l
                                  \qquad(l\in\mathcal C).            \tag{2}
$$
设 $q\le\mathbf1$，其缺损 $1-q$ 也满足 (2)，令 $T\le q$。从任一初值 $p$ 启动的末态写作 $Q^p$。将证
$$
 \left|\mathbb E_{q-T}m(Q^{q-T}+T)-\mathbb E_q m(Q^q)\right|
              \lesssim_{L,C_1} a_R R^{-10\eta}.                    \tag{3}
$$
对所有图有 $|m|\lesssim_L a_h\le C_L R^{3\eta}a_R$。确实两枚点端用分离以及全格轴值上界，含一个窗时用行和。

令 $N$ 是 $T$ 支撑中距任一指定点端不超过 $h$ 的部分，令 $T'=T\mathbf1_{N^c}$。先比较初值 $q-T$ 和 $q-T'$ 的全部删圈记录。如[记录耦合 (1)](../drift/edge.md#记录的单边比较)，在 $q-T'$ 下从未访问 $N$ 时可以使用相同的记录，加回各自的 $T,T'$ 后末态相同。对 $w\in N$，令 $r=q-T'$，可假设 $r_w>0$。则
$$
 \frac{\mathbb E_r[r_w-Q^r_w]}{r_w}
   = \int(1-e^{-V\cdot T(\sigma)})\frac{d\Pi^r_{ww}(\sigma)}{r_w}
      \lesssim h^{-\alpha/2} a_h+
                                h^{-\alpha} a_h^2 R^\eta X_R       \tag{4}
$$
于某个 $\alpha>0$。左端对 $r_w$ 的除法只去掉两枚外腿半径。闭迹要感受到 $V$ 必离开 $w+Q_h$。把此盒外的半径全部恢复到一，只会使出盒概率增大，因为同点总质量是一，留盒的每条路径在恢复后只减重。盒内旧缺损点数由 (2) 至多 $C_{L,C_1}R^\eta X_R$，无需知道无穷远处旧路的总长度。对六面分别用[任意历史的触面界](../axis/return.md#把旧图翻到另一侧)即得 (4)。在有限自由盒也可先扩到关于所用面反射对称的大盒，只要原来的 $w+Q_h$ 保持不动。

由 $|N|\lesssim R^\eta X_R$，(4) 所付的耦合失败概率至多
$$
        C(u+u^2),\qquad
        u=R^{4\eta-\alpha/2+\eta\alpha/2}D_R .
$$
相乘的读数至多 $C R^{3\eta} a_R$。因此 $T$ 换成 $T'$ 的费用可取 $O(a_R R^{-10\eta})$。

去掉 $T'$ 时用[远段和带筛选的比较](lens.md#指定一份删除量)，先去掉 $+T'$，再比较不同初值的带时间杀死均值。总费用至多 $4\sum_{w:T'_w>0} H_w$，$H_w$ 是原图 $|f|,|g|$ 的普通桥访问质量，不要求桥在 $w$ 终止。令 $\alpha$ 再小一些，则
$$
    H_w\lesssim_L
       \begin{cases}
        h^{-\alpha} a_h^2,& |w|_\infty\le4(L+1)R,\quad T'_w>0,\\
        l^{-\alpha}(R/l)^2 a_R^2,
               & l\le|w|_\infty<2l,\quad l\ge 2(L+1)R .
       \end{cases}
$$
这是[两个远腿](../drift/cone.md)和[窗的行和](tree.md#近一枚腿和远离全部腿)，因 $\operatorname{supp}T'$ 距每个点端至少 $h$。结合 (2) 及 $X_l/X_R\lesssim(l/R)^2$，总费用至多 $C a_R D_R R^{7\eta-\alpha+\eta\alpha}$。两个估计中先取共同的 $0<\alpha<1$，再取 $0<\eta<\alpha/100$ 即得 (3)。

## 两次偏置

先在缺损满足 (2) 的任意初值 $q$ 上求 $m(Q^q)$ 的方差。用[路径偏置恒等式 (1)](../drift/soft.md#先取路径或先取环境)，方差是
$$
 \int b(\gamma)e^{-V\cdot T}
   \left[\mathbb E_{q-T}m(Q^{q-T}+T)-\mathbb E_q m(Q^q)\right]
                              d\Pi^q_{fg}(\gamma).
$$
按[体积矩 (5)](lens.md#第一组路径的体积)，$T$ 不满足 (2) 的绝对质量为 $O_M(R^{-M})$，$M$ 可任意大。对剩余路径用 (3)，乘以 $C R^{3\eta}a_R$ 的总质量界。于是
$$
                    \operatorname{Var}_q m(Q^q)
                         \lesssim_{L,C_1} a_R^2 R^{-7\eta}.        \tag{5}
$$
这里若有符号，以绝对值上界做体积估计，初值 $q$ 吸入边强和两枚外腿。

再按 $A$ 偏置，用同一恒等式先抽第一组 $\Gamma$。由权重假设和体积矩，除任意负幂小的概率外，$T=T(\Gamma)$ 满足 (2)。按 (3) 的耦合把 $Q^{\mathbf1-T}+T$ 换成 $Q^{\mathbf1-T'}+T'$。这次平方代价至多 $C a_R^2 R^{6\eta}(u+u^2)$。在剩余项中去掉 $+T'$ 所付的是远段费用的平方，比较均值亦然。对初值 $\mathbf1-T'$ 应用 (5)，各项合并即得 (1)。
