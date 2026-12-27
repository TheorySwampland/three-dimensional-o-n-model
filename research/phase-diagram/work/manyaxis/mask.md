# 原始平面长度表的小阈值记录有一致单点谱隙

**研究推导，待复核。** 用[任意单点凹权](concave.md#任意单点形状)、[隐圆周的首尾一步](reflect.md#首尾一步)和[生成树代价](../tree/charge.md)。以下小阈值用总量和最大值作限制，允许标记概率随点相差任意多，也没有给单点判据加单调性假设。

## 结论

三维最近邻、固定 $N\ge3$、$m_*(\beta)=0$。从真实零场读一个平面投影平方长度 $t_i$，在 $n$ 点集 $S$ 上只给出
$$
             \sigma_i=\mathbf1_{\{t_i\le u_i\}},\qquad 0<u_i\le1/2 .
$$
存在 $\gamma>0,C<\infty$ 只读 $N,\beta$，使当
$M=1/\max_i u_i$、$U=\sum_{i\in S}u_i\le M^\gamma$ 时，在所有充分大偶周期及原无限体积态上，任意实函数 $f$ 均有
$$
 \boxed{\quad
   \operatorname{Var} f(\sigma)
        \le C\sum_{i\in S}u_i E|\Delta_i f|^2
        \le C'\sum_{i\in S} E\operatorname{Var}
                                      (f\mid \sigma_{S\setminus i}).
       \quad}                                                       \tag{1}
$$
$\Delta_i f$ 为设第 $i$ 位为一与为零之差。特别，各 $u_i$ 均取 $n^{-1+\epsilon}$、$\epsilon>0$ 充分小时，平均有 $n^\epsilon$ 阶个标记。右侧每项可同时保留 $S$ 外的所有真实自旋，只需不读第 $i$ 个自旋。任意小概率标签和任意实测试在 (1) 中都没有加性例外。

## 先在任一有限图作径向截断

隐空间取指定平面。可见投影为 $z_i$，故 $t_i=1-|z_i|^2$。记 $G_{kl}$ 为给定长度后完整圆周图的单位点积，约定
$$
     B_{ij}=\mathbf1_{\{i\sim j\}}
                       +\sum_{k\sim i,l\sim j}G_{kl}\qquad(i\ne j).
$$
在有界边强及度数的有限图上，任意确定 $c_i>0$ 有
$$
 \boxed{\quad
       \operatorname{Var} f\le
            C E\sum_{i\in S} u_i |\Delta_i f|^2
                  \left[1+\sum_{j\in S\setminus i}
                                  (c_j/c_i) u_j B_{ij}\right].
       \quad}                                                      \tag{2}
$$
从 $[0,1]$ 中取集中在 $u_i$ 的 $\epsilon$ 邻域的光滑概率密度 $h_i$。在[凹权式 (1)](concave.md#任意单点形状)中取
$$
 b_i(z_i)=c_i\int \min(t_i,s)h_i(s)\,ds+\epsilon t_i,\qquad
       \sigma_i^\epsilon=\int_{t_i}^1 h_i(s)\,ds .
$$
未读位置只取 $\epsilon t_i$。将 $f$ 作多重仿射延拓。负 Hessian 在径向上至少为 $4c_i |z_i|^2 h_i(t_i)$，相应的梯度为 $2z_i h_i(t_i)\Delta_i f(\sigma^\epsilon)$。故第 $i$ 处的梯度二次式至多为
$h_i(t_i)|\Delta_i f(\sigma^\epsilon)|^2/c_i$。送 $\epsilon$ 到零，得
$$
   \operatorname{Var} f
       \le\sum_{i,j\in S}(c_j/c_i)\,p_i(u_i)\,
          E[L_{ij}\min(t_j,u_j)|\Delta_i f|^2\mid t_i=u_i],
                                                                    \tag{3}
$$
其中 $p_i$ 是 $t_i$ 的密度，$L_{ij}=2K_{ij}/t_j$ 如前。各点球面先验的平方长度密度在 $0\le t\le3/4$ 光滑，极限可按有限图相对先验的有界连续密度取得。

给出其余点的所有真实自旋，$t_i$ 的条件密度在 $[0,3/4]$ 与一一致可比，因为入射边总强度有界。同点项 $L_{ii}=1$，异点项由[圆周首尾一步](reflect.md#首尾一步)有
$$
                  L_{ij}\le C t_i B_{ij}.
$$
$B_{ij}$ 随 $t_i$ 非降。故将 (3) 先按其余真实自旋积分，指定 $t_i=u_i$ 的上盖可换为给定其余点后在 $t_i\in[1/2,3/4]$ 上的积分乘常数。$\Delta_i f$ 不读 $i$，得到 (2)。这些密度界也给
$$
      c u_i\le \Pr(\sigma_i=1\mid \sigma_{S\setminus i})\le C u_i,
            \qquad \Pr(\sigma_i=0\mid \sigma_{S\setminus i})\ge c.
                                                                    \tag{4}
$$
可改为给出所有其它位置自旋。

## 不对所有行取并的稀有上界

置
$$
             H_i=\sum_{j\in S\setminus i}u_j B_{ij}.
$$
存在固定 $\eta>0$，使只要 $\gamma$ 充分小，所有充分大的 $M$ 和充分大周期，逐行均有
$$
           \Pr\{H_i>C_0\}\le e^{-M^\eta},\qquad H_i\le C U .        \tag{5}
$$
$S$ 的大小不受 $M$ 的任何上界限制。为证第一式，只需对每个 $k\sim i$ 估计
$\sum_j u_j\sum_{l\sim j} G_{kl}>2$ 的概率。令 $d=M^{1/16}$，$m=\lfloor M^\eta\rfloor$。若此不等式成立，则
$$
        \sum_{j_1,\ldots,j_m}^{*}
                    \prod_{\alpha=1}^m
                  \left(u_{j_\alpha}\sum_{l\sim j_\alpha}G_{kl}\right)
                                                                    \ge1.
$$
星号要求各 $j_\alpha$ 相互并与 $k$ 相距至少 $d$。事实上逐次选择时每次排除的权至多 $C m d^3/M<1$。对每组 $l_\alpha\sim j_\alpha$，点集 $\{k,l_1,\ldots,l_m\}$ 中不同点至少相距 $d/2$。由[生成树 (1)](../tree/charge.md#冻结圆周多对二点的生成树代价)取荷一，左侧的期望至多
$$
                    2(C U)^m (C m)^{C m} (d/2)^{-m/4}.
$$
因位置集已固定，周期充分大时只需给有限批真实矩上界多付因子二，如[单根星的周期步骤](star.md#以一根星控制每一行的大项数)。先取 $\eta$ 再取 $\gamma$ 充分小，得到 (5)。不对 $i$ 取并，因各行只在自身的期望中使用。

## 给出整张标记表后

记 $k(\sigma)=\sum_i\sigma_i$。任意只读长度的非负递增读数 $D$ 均满足
$$
           E[D\mid\sigma]\le
                    \exp\{C k(\sigma)+C U\}\, E D.                \tag{6}
$$
先在分子舍去全部非标记限制。每个剩下的 $t_j\le u_j$，按给出其余真实自旋后的单点密度上界和 $D$ 对 $t_j$ 的非降性，换成不作限制且乘 $C u_j$。逐个消去。分母由 (4) 的同一单点界逐个下估，至少为
$e^{-C U}\prod_{\sigma_j=1} c u_j$，即证。这个比较利用的是**低长度**标记，数量少的标记不会有 $\sum_{\sigma_j=1}\log(1/u_j)$ 的额外损失。

取 $K=\lfloor M^{\eta/2}\rfloor$，以后 $\gamma<\eta/5$。在 $k(\sigma)\le K+1$ 的标记表上，对 (5) 中的坏事件用 (6)，得到
$$
                        E[H_i\mid\sigma]\le C
                          \qquad\text{对每个 }i .                  \tag{7}
$$
因为 $H_i$ 逐点递增。这个结论对每一张符合数量限制的表成立，无须其概率有下界。

## 用单点漂移补齐数量尾

把 $f$ 中心化，记 $V=E f^2$、$\mathcal D=\sum_i u_i E|\Delta_i f|^2$。由 (4)，
$$
           E[k(\sigma) f^2]\le C(\mathcal D+U V).
$$
确实在第 $i$ 位为一时把 $f$ 写成其置零值加 $\Delta_i f$，用平方三角式，再给定其余位即可。因此
$$
                 T=E[f^2\mathbf1_{\{k\ge K\}}]
                         \le C K^{-1}(\mathcal D+U V).
$$
取 $g=f\mathbf1_{\{k\le K\}}$。$\Delta_i g$ 可能非零只在整表 $k\le K+1$ 时，故令 (2) 的 $c_i=1$，用 (7) 得
$$
 \operatorname{Var}g\le C\sum_i u_i E|\Delta_i g|^2
                                      \le C\mathcal D+C U T .
$$
最后一步只有在去掉第 $i$ 位后恰有 $K$ 枚标记时才需另付置零值的平方，用 (4) 中置零的概率下界。又 $(Eg)^2\le T$，故
$$
             V\le C\mathcal D+C(1+U)K^{-1}(\mathcal D+UV).
$$
由于 $U^2/K\to0$，充分大 $M$ 时可吸收。其余 $M$ 有界时 $U$ 也有界，直接用 (2)。这给 (1) 的首步，后步用 (4)。无限体积结论由有限位置集的标记律收敛给出，阈值处没有原子。

本页只读每个位置**一次预定的小阈值**。它没有推出原始整张连续表的单点谱隙，也不能直接同时读稠密的一族大阈值。
