# 弱外腿的一访与有序二访

**研究推导，待复核。** 取[弱桥平面荷](passive.md)及[额外普通桥](extra.md)的条件，$N=3,4$。定标区域 $D\Subset\{f>0\}$，可稍放大仍留正间隙。写 $p_l=G*l$，$h_R(l)=V(w,l)/W$，$l$ 是 $0\le l\le C f$ 的光滑磁窗。可沿共同子列保留每个所用 $h_R(l)$ 的极限 $h(l)$。在 $D$ 内将 $h$ 看作端点测度，允许不先知道其密度。写 $L(dx)$ 为普通桥实际时间除以 $m_R$ 的位置测度，$L_{<}(dx\,dy)$ 为从 $w$ 出发的有序两次时间测度。两次时间同属一份停留时仍按先后取单纯形。

则沿进一步子列有局部有限非负测度 $\lambda$，同时对每个 $l$ 成立
$$
 \boxed{\begin{aligned}
      W^{-1}\int L(dx)\,d\mu_{wl}
           &\ \longrightarrow\ p_l(x)\,\lambda(dx),\\
      W^{-1}\int L_{<}(dx\,dy)\,d\mu_{wl}
           &\ \longrightarrow\ \alpha G(x-y)p_l(y)\,\lambda(dx)\,dy .
 \end{aligned}}                                                      \tag{1}
$$
只在 $D$ 内测时间位置。且
$$
                        \lambda\ge \tfrac\alpha2 h
                              \quad\text{于 }D .                    \tag{2}
$$
此处只在原图从 $w$ 出发，不预先选取路径事件。弱端没有任何相对下界。本页先不把 $\lambda$ 认作 $\alpha h$。

## 第一枚标记

由[最大胞时间](extra.md#一致性与高矩)可取各阶聚点，二访无对角质量。对实际格点 $x$ 写
$$
         B_x(a,b)=\langle \zeta_x^2\bar\zeta_a\bar\zeta_b\rangle/2 .
$$
在 $D$ 上，$V(x,k)/\sqrt{g_R}\to p_k(x/R)$，
$B_x(k,l)/b_R\to\alpha p_k(x/R)p_l(x/R)$ 对固定非负内窗 $k,l$ 一致，见[磁链](../../tensor/apply.md)和[碰撞去除](../../offdiagonal/window.md#排除一枚磁腿碰到二次标记)。取 $k=f$，$p_f$ 有正下界。[只用二荷探针的比较 (7)](../../traceaxis/active.md#只需二荷探针的相对方向)给
$$
        |B_x(w,l)-(p_l/p_f)(x/R)B_x(w,f)|\le o(1) B_x(w,f)
$$
逐点一致。故 $\lambda$ 可由 $l=f$ 的极限除以 $p_f$ 取出。再由
$2 B_x(w,f)V(x,f)\ge V(x,w) B_x(f,f)$，见[弱腿下界 (5)](../../twoplane/weak.md#第二端放到固定倍数的大胞)，得 (2)。

## 一正多负的源比

在互离位置 $x,y_1,\ldots,y_n$ 放正二荷及 $n$ 枚负二荷，取普通源 $s\zeta_l+t\bar\zeta_f$，$\Re s,\Re t>0$，$l$ 非零。作为固定腿另放一枚 $\bar\zeta_w/W$。位置先用连续变量记号。置
$$
       P=t p_f(x),\qquad Q_i=p_l(y_i),\quad q_i=sQ_i,
          \qquad c_i=G(x-y_i),\quad K_i=K(x-y_i).
$$
无弱腿的生成式除以 $e^{stG(l,f)}\prod_i\alpha q_i^2$ 后有一致分离极限
$$
      \mathcal P=\alpha P^2+
          \sum_i\left(\frac{4\alpha c_i P}{q_i}
                                   +\frac{K_i}{\alpha q_i^2}\right)
           +8\alpha\sum_{i<j}\frac{c_ic_j}{q_i q_j}.
$$
这是[磁链](../../tensor/apply.md)算出的[一正多负词](../../radius/pair.md#只保留一对剩余真空的多项式)。加入弱腿的生成式同样相除，记 $B_l(dx\,dy)$ 为尚待识别的二访极限，则相应极限是位置测度
$$
 \begin{aligned}
      \mathcal Q={}&s h(l)\mathcal P\,dx\prod_i dy_i
             +2P\,\lambda(dx)\prod_i dy_i\\
             &+\sum_i\frac{4s}{\alpha q_i^2}
                       B_l(dx\,dy_i)\prod_{j\ne i}dy_j .
 \end{aligned}                                                       \tag{3}
$$
核对弱链的三种接法。取固定普通磁阶，从 $\bar\zeta_w$ 沿开链的行进次序，二荷必须正负交替。若一个标记都不经过，末端是正普通腿，留下的全部标签在读完弱桥的余图上，按[平均恢复](passive.md)给第一项。若只经过 $x$，末端是负普通腿，留下的全是负二荷。它们各自接两枚普通正腿，对应额外普通桥各有一次标记。若经过 $x,y_i$，末端又是正普通腿，剩下的也只有负二荷。后两类按[额外桥 (1)](extra.md)把它们和未标记普通对提出，分别给第二、三项。沿弱链每枚二荷的两种接合贡献因子二，普通源的指数分母已消去挑选编号的数目。同一位置可用连续矩形乘积测试先恢复，再用有界总质量逼近。普通磁阶可求和，因为[弱平面词上界](bound.md#分离位置估计)和其后的倍增估计适用于支配 $s,t$ 的同窗正实源。这里尤其不用对 $B_l(dx\,dy)$ 假设位置密度。

## 先排除二访的奇异部分

有限图上弱腿插入以后的生成式乘未插入式的共轭，实部非负，见[逐腿稳定性](../../tensor/flag.md#按固定标签逐次加一条腿)。取限可用未插入式的一致分离收敛及插入式的总变差上界。因此
$$
                   \Re(\mathcal Q/\mathcal P)\ge0
$$
按测度理解，可在 $\mathcal P\ne0$ 处使用。先选一份局部控制测度，包括 (3) 中的全部测度之和。在该测度几乎处处，对可数稠密参数取上式，再延至所需复参数。写 $\lambda_x$ 表 $\lambda(dx)\prod_i dy_i$ 的密度，$B_i$ 表 $B_l(dx\,dy_i)\prod_{j\ne i}dy_j$ 的密度。送 $s\to\mathrm i$ 后第一项实部为零。余下与[两极点计算](../../process/pair.md#取边界极点)相同，具体分母除以 $\alpha$ 为
$$
      (P-\mathrm i M)^2+D_0^2,\quad
      M=2\sum_i c_i/Q_i,\qquad
      D_0^2=\sum_i(4c_i^2-K_i/\alpha^2)/Q_i^2\ge0 .
$$
两极点处的实留数非负。若重合则二阶极点必须消去。于是
$$
     \left|\sum_i\left(\frac{B_i}{\alpha Q_i^2}
                       -\lambda_x\frac{c_i}{Q_i}\right)\right|
                      \le\lambda_x\sqrt{\sum_i c_i^2/Q_i^2}.
$$
先用 $n=1$，得到 $B_l(dx\,dy)\le2\alpha G(x-y)p_l(y)\lambda(dx)\,dy$。故分离区域内上述不等式可改为对 $\lambda(dx)\prod_i dy_i$ 几乎处处，用相应密度且令 $\lambda_x=1$。固定这样的 $x$，令其余位置在任一闭包不含 $x$ 的有理小球内按独立均匀分布取值。即使各 $y_i$ 距离很小，也可先在可数互离盒上取极限再覆盖它们几乎所有的取值。积分后左侧至少为单项均值绝对值乘 $n$，右侧至多为 $C\sqrt n$，常数仅依 $x,l$ 与该球。送 $n\to\infty$，再用球平均微分即得 (1) 第二行。因为两边无对角质量，结论可放回整个区域。

普通端的共同抽取可先在可数稠密族上做，按非负大窗上界及固定时间高矩延至全部所用测试。或单独固定任一 $l$ 取子极限，因右边只依赖于 $l=f$ 时已选定的一访极限而不变。
